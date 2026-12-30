"""Dịch vụ AI dùng chung cho toàn bộ LearnHub (REQ-AI-01 / DEC-004).

Hàm công khai chính:
    ask_ai(prompt, system=None, *, user=None, cache_key=None, fallback=None, timeout=None, use_cache=True)

Đảm bảo:
- Đọc khóa API từ biến môi trường / Django settings, không ghi log secret hay PII.
- Cache kết quả hợp lệ (Django cache + bảng AICacheEntry) để tránh gọi trùng.
- Giới hạn hạn mức lượt gọi theo người dùng mỗi ngày (AI_DAILY_QUOTA).
- Timeout rõ ràng và luôn trả về câu dự phòng an toàn khi provider lỗi hoặc hết hạn mức.
"""

from __future__ import annotations

import hashlib
import json
import logging
import urllib.error
import urllib.request

from django.conf import settings
from django.core.cache import cache
from django.db import transaction
from django.utils import timezone

from .models import AICacheEntry, AIUsageRecord

logger = logging.getLogger(__name__)

DEFAULT_FALLBACK_MESSAGE = (
    "Trợ lý AI hiện tạm bận hoặc chưa được cấu hình đầy đủ. "
    "Vui lòng thử lại sau ít phút."
)
QUOTA_EXCEEDED_MESSAGE = (
    "Bạn đã dùng hết hạn mức lượt hỏi AI trong ngày hôm nay. "
    "Vui lòng quay lại vào ngày mai."
)
INACTIVE_USER_MESSAGE = (
    "Tài khoản của bạn hiện đang bị khóa nên không thể sử dụng trợ lý AI."
)
INVALID_PROMPT_MESSAGE = "Vui lòng nhập nội dung câu hỏi hợp lệ."

CACHE_PREFIX = "learnhub:ai:v1:"
CACHE_TTL_SECONDS = 60 * 60 * 6  # 6 giờ trong Django cache


def _build_cache_key(prompt: str, system: str | None, explicit_key: str | None) -> str:
    raw = explicit_key.strip() if explicit_key and explicit_key.strip() else f"{system or ''}\n---\n{prompt}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _get_daily_quota() -> int:
    try:
        value = int(getattr(settings, "AI_DAILY_QUOTA", 20))
        return max(value, 0)
    except (TypeError, ValueError):
        return 20


def _get_timeout(timeout: int | None) -> int:
    if timeout is not None and timeout > 0:
        return int(timeout)
    try:
        value = int(getattr(settings, "AI_REQUEST_TIMEOUT", 15))
        return max(value, 1)
    except (TypeError, ValueError):
        return 15


def get_remaining_ai_quota(user, *, usage_date=None) -> int:
    """Trả về số lượt gọi AI còn lại trong ngày của người dùng."""
    daily_quota = _get_daily_quota()
    if user is None or not getattr(user, "is_authenticated", False):
        return daily_quota
    target_date = usage_date or timezone.localdate()
    record = AIUsageRecord.objects.filter(user=user, usage_date=target_date).first()
    used = record.request_count if record else 0
    return max(daily_quota - used, 0)


def _has_exceeded_quota(user, daily_quota: int, target_date) -> bool:
    if daily_quota <= 0:
        return True
    record = AIUsageRecord.objects.filter(user=user, usage_date=target_date).first()
    return bool(record and record.request_count >= daily_quota)


def _increment_user_quota(user, daily_quota: int, target_date) -> bool:
    """Tăng số lượt dùng AI trong transaction; trả False nếu đã chạm hạn mức."""
    with transaction.atomic():
        record, _ = AIUsageRecord.objects.select_for_update().get_or_create(
            user=user,
            usage_date=target_date,
            defaults={"request_count": 0},
        )
        if record.request_count >= daily_quota:
            return False
        record.request_count += 1
        record.save(update_fields=["request_count", "updated_at"])
        return True


def _read_cache(cache_digest: str) -> str | None:
    mem_key = f"{CACHE_PREFIX}{cache_digest}"
    cached_value = cache.get(mem_key)
    if isinstance(cached_value, str) and cached_value.strip():
        return cached_value

    entry = AICacheEntry.objects.filter(cache_key=cache_digest).first()
    if entry and entry.response_text.strip():
        cache.set(mem_key, entry.response_text, CACHE_TTL_SECONDS)
        return entry.response_text
    return None


def _write_cache(cache_digest: str, provider: str, response_text: str) -> None:
    AICacheEntry.objects.update_or_create(
        cache_key=cache_digest,
        defaults={
            "provider": provider,
            "response_text": response_text,
        },
    )
    cache.set(f"{CACHE_PREFIX}{cache_digest}", response_text, CACHE_TTL_SECONDS)


def _call_gemini(prompt: str, system: str | None, timeout: int) -> str | None:
    api_key = getattr(settings, "GEMINI_API_KEY", "").strip()
    if not api_key:
        return None
    model = getattr(settings, "GEMINI_MODEL", "gemini-2.0-flash").strip() or "gemini-2.0-flash"
    endpoint = (
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    )
    payload: dict = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": prompt}],
            }
        ],
    }
    if system and system.strip():
        payload["systemInstruction"] = {
            "parts": [{"text": system.strip()}],
        }

    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as response:
        body = json.loads(response.read().decode("utf-8"))

    candidates = body.get("candidates") or []
    if not candidates:
        return None
    parts = (candidates[0].get("content") or {}).get("parts") or []
    texts = [part.get("text", "") for part in parts if isinstance(part, dict) and part.get("text")]
    result = "\n".join(texts).strip()
    return result or None


def _call_openai(prompt: str, system: str | None, timeout: int) -> str | None:
    api_key = getattr(settings, "OPENAI_API_KEY", "").strip()
    if not api_key:
        return None
    model = getattr(settings, "OPENAI_MODEL", "gpt-4o-mini").strip() or "gpt-4o-mini"
    endpoint = "https://api.openai.com/v1/chat/completions"

    messages = []
    if system and system.strip():
        messages.append({"role": "system", "content": system.strip()})
    messages.append({"role": "user", "content": prompt})

    payload = {
        "model": model,
        "messages": messages,
    }
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as response:
        body = json.loads(response.read().decode("utf-8"))

    choices = body.get("choices") or []
    if not choices:
        return None
    content = (choices[0].get("message") or {}).get("content", "")
    result = content.strip() if isinstance(content, str) else ""
    return result or None


def _invoke_provider(provider: str, prompt: str, system: str | None, timeout: int) -> str | None:
    normalized = (provider or "fallback").strip().lower()
    if normalized == "gemini":
        return _call_gemini(prompt, system, timeout)
    if normalized == "openai":
        return _call_openai(prompt, system, timeout)
    return None


def ask_ai(
    prompt: str,
    system: str | None = None,
    *,
    user=None,
    cache_key: str | None = None,
    fallback: str | None = None,
    timeout: int | None = None,
    use_cache: bool = True,
) -> str:
    """Cổng gọi AI thống nhất cho toàn bộ tính năng AI của LearnHub (REQ-AI-01)."""
    fallback_text = fallback if fallback is not None else DEFAULT_FALLBACK_MESSAGE

    if not isinstance(prompt, str) or not prompt.strip():
        return fallback if fallback is not None else INVALID_PROMPT_MESSAGE

    cleaned_prompt = prompt.strip()
    cleaned_system = system.strip() if isinstance(system, str) and system.strip() else None

    authenticated_user = (
        user if user is not None and getattr(user, "is_authenticated", False) else None
    )
    if authenticated_user is not None and not getattr(authenticated_user, "is_active", True):
        return INACTIVE_USER_MESSAGE

    cache_digest = _build_cache_key(cleaned_prompt, cleaned_system, cache_key)
    if use_cache:
        cached = _read_cache(cache_digest)
        if cached is not None:
            return cached

    daily_quota = _get_daily_quota()
    today = timezone.localdate()
    if authenticated_user is not None and _has_exceeded_quota(authenticated_user, daily_quota, today):
        return QUOTA_EXCEEDED_MESSAGE

    provider = getattr(settings, "AI_PROVIDER", "fallback").strip().lower() or "fallback"
    resolved_timeout = _get_timeout(timeout)

    try:
        response_text = _invoke_provider(provider, cleaned_prompt, cleaned_system, resolved_timeout)
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError, OSError) as exc:
        logger.warning(
            "AI provider '%s' failed with %s; returning fallback response.",
            provider,
            exc.__class__.__name__,
        )
        return fallback_text
    except Exception as exc:  # pragma: no cover - defensive fallback
        logger.warning(
            "Unexpected AI error on provider '%s' (%s); returning fallback response.",
            provider,
            exc.__class__.__name__,
        )
        return fallback_text

    if not response_text:
        return fallback_text

    if authenticated_user is not None:
        allowed = _increment_user_quota(authenticated_user, daily_quota, today)
        if not allowed:
            return QUOTA_EXCEEDED_MESSAGE

    if use_cache:
        _write_cache(cache_digest, provider, response_text)

    return response_text
