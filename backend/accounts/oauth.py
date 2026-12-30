import json
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.conf import settings

GOOGLE_AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token"
GOOGLE_USERINFO_URL = "https://openidconnect.googleapis.com/v1/userinfo"


class GoogleOAuthError(Exception):
    """Raised when Google OAuth configuration or token exchange fails."""


def is_google_oauth_configured() -> bool:
    return bool(settings.GOOGLE_OAUTH_CLIENT_ID and settings.GOOGLE_OAUTH_CLIENT_SECRET)


def build_google_authorize_url(state: str) -> str:
    if not is_google_oauth_configured():
        raise GoogleOAuthError("Chức năng đăng nhập Google chưa được cấu hình trên máy chủ.")
    params = {
        "client_id": settings.GOOGLE_OAUTH_CLIENT_ID,
        "redirect_uri": settings.GOOGLE_OAUTH_REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile",
        "state": state,
        "access_type": "online",
        "prompt": "select_account",
    }
    return f"{GOOGLE_AUTH_URL}?{urlencode(params)}"


def exchange_code_for_userinfo(code: str, *, timeout: int = 10) -> dict:
    if not is_google_oauth_configured():
        raise GoogleOAuthError("Chức năng đăng nhập Google chưa được cấu hình trên máy chủ.")
    if not code:
        raise GoogleOAuthError("Thiếu mã xác thực từ Google.")

    token_payload = urlencode(
        {
            "code": code,
            "client_id": settings.GOOGLE_OAUTH_CLIENT_ID,
            "client_secret": settings.GOOGLE_OAUTH_CLIENT_SECRET,
            "redirect_uri": settings.GOOGLE_OAUTH_REDIRECT_URI,
            "grant_type": "authorization_code",
        }
    ).encode("utf-8")
    token_req = Request(
        GOOGLE_TOKEN_URL,
        data=token_payload,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urlopen(token_req, timeout=timeout) as resp:
            token_data = json.loads(resp.read().decode("utf-8"))
    except (URLError, TimeoutError, ValueError) as exc:
        raise GoogleOAuthError("Không thể kết nối máy chủ Google để xác thực.") from exc

    access_token = token_data.get("access_token")
    if not access_token:
        raise GoogleOAuthError("Phản hồi xác thực từ Google không hợp lệ.")

    userinfo_req = Request(
        GOOGLE_USERINFO_URL,
        headers={"Authorization": f"Bearer {access_token}"},
        method="GET",
    )
    try:
        with urlopen(userinfo_req, timeout=timeout) as resp:
            userinfo = json.loads(resp.read().decode("utf-8"))
    except (URLError, TimeoutError, ValueError) as exc:
        raise GoogleOAuthError("Không thể lấy thông tin tài khoản từ Google.") from exc

    if not userinfo.get("email") or not userinfo.get("sub"):
        raise GoogleOAuthError("Tài khoản Google không cung cấp đủ email xác thực.")
    return userinfo
