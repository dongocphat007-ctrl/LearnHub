"""Tiện ích chuẩn hóa URL và tự động chia video YouTube thành từng bài học theo mốc thời gian.

Cho phép truyền 1 đường dẫn YouTube (youtu.be hoặc youtube.com) kèm danh sách
mốc thời gian (timestamps như trong mô tả video YouTube) để tự động sinh cấu trúc
Chương -> Bài học với `start`/`end` tương ứng trên iframe YouTube.
"""

from __future__ import annotations

import math
import re
from urllib.parse import parse_qs, urlencode, urlparse

YOUTUBE_VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
YOUTUBE_ALLOWED_HOSTS = {
    "youtu.be",
    "www.youtu.be",
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "youtube-nocookie.com",
    "www.youtube-nocookie.com",
}
CHAPTER_LINE_RE = re.compile(
    r"^\s*(?:[-*•]\s*)?[\[\(]?(?P<ts>(?:\d{1,2}:)?\d{1,2}:\d{2})[\]\)]?\s*(?:[-–—:|]\s*|\s+)(?P<title>.+?)\s*$"
)


PYTHON_BASIC_YOUTUBE_URL = "https://youtu.be/cZQ6m3W4OU4"
PYTHON_BASIC_YOUTUBE_CHAPTERS = """
00:00:00 - Giới thiệu về Python
00:01:43 - Cài đặt Python và PyCharm
00:04:04 - Viết chương trình Python đầu tiên
00:06:59 - Biến và Kiểu dữ liệu
00:15:10 - Thao tác với string
00:23:38 - Dữ liệu dạng số và các hàm toán học
00:32:08 - Nhận dữ liệu người dùng nhập vào
00:36:07 - Build ứng dụng máy tính cơ bản
00:40:04 - Nối chuỗi với hàm format()
00:45:11 - Dữ liệu dạng danh sách
00:51:56 - Các hàm thao tác với List
01:00:32 - Cấu trúc dữ liệu tuple. Sự khác nhau giữa tuple và list
01:05:20 - Thao tác với hàm
01:14:06 - Lệnh return trong hàm
01:18:39 - Lệnh if, elif và else
01:23:18 - Các toán tử logic
01:28:59 - Cải tiến ứng dụng máy tính
01:32:52 - Cấu trúc dữ liệu Dictionary
01:37:44 - Vòng lặp while
01:43:49 - Trò chơi đoán từ
01:54:40 - Vòng lặp for
01:59:46 - Build hàm tính lũy thừa
02:04:35 - Mảng 2 chiều và các vòng lặp lồng nhau
02:10:20 - Xây dựng ứng dụng chuyển đổi ngôn ngữ
02:20:37 - Tác dụng của Comment trong code
02:24:20 - Xử lý ngoại lệ
02:31:42 - Đọc file
02:39:24 - Ghi dữ liệu vào file
02:44:43 - Sử dụng module, thư viện bên thứ ba
02:55:47 - Class và Object
03:07:16 - Ứng dụng thi trắc nghiệm
""".strip()

PYTHON_BASIC_SECTION_GROUPS: list[tuple[str, int]] = [
    ("Chương 1: Khởi đầu & Nền tảng Python", 9),
    ("Chương 2: Cấu trúc dữ liệu & Hàm", 5),
    ("Chương 3: Điều kiện, Dictionary & Vòng lặp", 10),
    ("Chương 4: Xử lý lỗi, File & Thư viện", 5),
    ("Chương 5: Lập trình hướng đối tượng (OOP) & Dự án cuối khóa", 2),
]


def extract_youtube_video_id(url: str) -> str:
    """Trích xuất mã video YouTube (11 ký tự) từ link youtu.be hoặc youtube.com."""
    if not url:
        return ""
    parsed = urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    if parsed.scheme not in {"http", "https"} or host not in YOUTUBE_ALLOWED_HOSTS:
        return ""

    path_parts = [part for part in parsed.path.split("/") if part]
    video_id = ""
    if host.endswith("youtu.be") and path_parts:
        video_id = path_parts[0]
    elif path_parts and path_parts[0] == "watch":
        video_id = parse_qs(parsed.query).get("v", [""])[0]
    elif len(path_parts) >= 2 and path_parts[0] in {"embed", "shorts", "live"}:
        video_id = path_parts[1]

    return video_id if YOUTUBE_VIDEO_ID_RE.match(video_id) else ""


def parse_timestamp_to_seconds(timestamp: str) -> int:
    """Chuyển chuỗi MM:SS hoặc HH:MM:SS sang tổng số giây."""
    parts = [part.strip() for part in timestamp.strip().split(":")]
    if len(parts) not in {2, 3} or not all(part.isdigit() for part in parts):
        raise ValueError(f"Mốc thời gian không hợp lệ: {timestamp!r}")
    numbers = [int(part) for part in parts]
    if len(numbers) == 2:
        minutes, seconds = numbers
        hours = 0
    else:
        hours, minutes, seconds = numbers
    if minutes >= 60 or seconds >= 60:
        raise ValueError(f"Phút/giây phải nhỏ hơn 60: {timestamp!r}")
    return hours * 3600 + minutes * 60 + seconds


def format_seconds_to_timestamp(seconds: int) -> str:
    """Định dạng số giây sang MM:SS hoặc HH:MM:SS."""
    total = max(0, int(seconds))
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def format_duration_vi(duration_seconds: int | None) -> str:
    """Hiển thị thời lượng thân thiện bằng tiếng Việt."""
    if duration_seconds is None or duration_seconds <= 0:
        return "Đến hết video"
    minutes, secs = divmod(int(duration_seconds), 60)
    if minutes == 0:
        return f"{secs} giây"
    if secs == 0:
        return f"{minutes} phút"
    return f"{minutes} phút {secs:02d} giây"


def build_youtube_embed_url(
    url: str,
    *,
    start_seconds: int | None = None,
    end_seconds: int | None = None,
    autoplay: bool = False,
    segmented_controls: bool = False,
) -> str:
    """Tạo URL nhúng iframe YouTube an toàn có hỗ trợ đoạn start/end và chế độ JSAPI."""
    video_id = extract_youtube_video_id(url)
    if not video_id:
        return ""
    params: dict[str, int] = {}
    if start_seconds is not None and start_seconds > 0:
        params["start"] = int(start_seconds)
    if (
        end_seconds is not None
        and end_seconds > 0
        and (start_seconds is None or end_seconds > start_seconds)
    ):
        params["end"] = int(end_seconds)
    if autoplay:
        params["autoplay"] = 1
    if segmented_controls:
        params["enablejsapi"] = 1
        params["controls"] = 0
        params["modestbranding"] = 1
        params["iv_load_policy"] = 3
        params["playsinline"] = 1
        params["fs"] = 0
        params["disablekb"] = 1
        params["rel"] = 0
        return f"https://www.youtube.com/embed/{video_id}?{urlencode(params)}"
    if params:
        params["rel"] = 0
        return f"https://www.youtube.com/embed/{video_id}?{urlencode(params)}"
    return f"https://www.youtube.com/embed/{video_id}"


def build_youtube_watch_url(url: str, *, start_seconds: int | None = None) -> str:
    """Tạo link xem trực tiếp trên YouTube tại đúng mốc giây của bài học."""
    video_id = extract_youtube_video_id(url)
    if not video_id:
        return ""
    if start_seconds is not None and start_seconds > 0:
        return f"https://www.youtube.com/watch?v={video_id}&t={int(start_seconds)}s"
    return f"https://www.youtube.com/watch?v={video_id}"


def parse_youtube_chapters(
    raw_chapters: str | list[tuple[str, str]],
    *,
    total_duration_seconds: int | None = None,
) -> list[dict]:
    """Phân tích danh sách mốc thời gian YouTube thành các bài học có start/end rõ ràng."""
    raw_items: list[tuple[int, str]] = []
    if isinstance(raw_chapters, str):
        for line in raw_chapters.splitlines():
            match = CHAPTER_LINE_RE.match(line)
            if not match:
                continue
            start_sec = parse_timestamp_to_seconds(match.group("ts"))
            title = match.group("title").strip()
            if title:
                raw_items.append((start_sec, title))
    else:
        for ts, title in raw_chapters:
            cleaned_title = str(title).strip()
            if not cleaned_title:
                continue
            start_sec = int(ts) if isinstance(ts, int) else parse_timestamp_to_seconds(str(ts))
            raw_items.append((start_sec, cleaned_title))

    raw_items.sort(key=lambda item: item[0])
    deduped: list[tuple[int, str]] = []
    seen_starts: set[int] = set()
    for start_sec, title in raw_items:
        if start_sec in seen_starts:
            continue
        seen_starts.add(start_sec)
        deduped.append((start_sec, title))

    lessons: list[dict] = []
    for idx, (start_sec, title) in enumerate(deduped):
        next_start = deduped[idx + 1][0] if idx + 1 < len(deduped) else total_duration_seconds
        end_sec = next_start if (next_start is not None and next_start > start_sec) else None
        duration_sec = (end_sec - start_sec) if end_sec is not None else None
        start_label = format_seconds_to_timestamp(start_sec)
        end_label = format_seconds_to_timestamp(end_sec) if end_sec is not None else "Hết"
        duration_minutes = max(1, math.ceil(duration_sec / 60)) if duration_sec else 10
        lessons.append(
            {
                "index": idx + 1,
                "title": title,
                "start_seconds": start_sec,
                "end_seconds": end_sec,
                "duration_seconds": duration_sec,
                "duration_minutes": duration_minutes,
                "duration_label": format_duration_vi(duration_sec),
                "start_label": start_label,
                "end_label": end_label,
                "time_range": f"{start_label} – {end_label}",
            }
        )
    return lessons


def split_youtube_video_into_sections(
    youtube_url: str,
    raw_chapters: str | list[tuple[str, str]],
    *,
    section_groups: list[tuple[str, int]] | None = None,
    lessons_per_section: int = 6,
    preview_count: int = 3,
    total_duration_seconds: int | None = None,
) -> list[dict]:
    """Tự động chia 1 video YouTube dài thành danh sách Chương -> Bài học kèm URL nhúng riêng."""
    video_id = extract_youtube_video_id(youtube_url)
    if not video_id:
        return []

    parsed_lessons = parse_youtube_chapters(
        raw_chapters,
        total_duration_seconds=total_duration_seconds,
    )
    if not parsed_lessons:
        return []

    enriched_lessons: list[dict] = []
    for lesson in parsed_lessons:
        start_sec = lesson["start_seconds"]
        end_sec = lesson["end_seconds"]
        enriched_lessons.append(
            {
                **lesson,
                "video_id": video_id,
                "embed_url": build_youtube_embed_url(
                    youtube_url,
                    start_seconds=start_sec,
                    end_seconds=end_sec,
                ),
                "player_embed_url": build_youtube_embed_url(
                    youtube_url,
                    start_seconds=start_sec,
                    end_seconds=end_sec,
                    segmented_controls=True,
                ),
                "autoplay_embed_url": build_youtube_embed_url(
                    youtube_url,
                    start_seconds=start_sec,
                    end_seconds=end_sec,
                    autoplay=True,
                ),
                "watch_url": build_youtube_watch_url(
                    youtube_url,
                    start_seconds=start_sec,
                ),
                "is_preview": lesson["index"] <= preview_count,
            }
        )

    sections: list[dict] = []
    cursor = 0
    if section_groups:
        for sec_idx, (sec_title, count) in enumerate(section_groups, start=1):
            chunk = enriched_lessons[cursor : cursor + count]
            if not chunk:
                break
            cursor += len(chunk)
            sections.append(
                {
                    "number": sec_idx,
                    "title": sec_title,
                    "lessons": chunk,
                    "lesson_count": len(chunk),
                    "time_range": f"{chunk[0]['start_label']} – {chunk[-1]['end_label']}",
                }
            )
    if cursor < len(enriched_lessons):
        chunk_size = max(1, int(lessons_per_section))
        while cursor < len(enriched_lessons):
            sec_idx = len(sections) + 1
            chunk = enriched_lessons[cursor : cursor + chunk_size]
            cursor += len(chunk)
            sections.append(
                {
                    "number": sec_idx,
                    "title": f"Phần {sec_idx}",
                    "lessons": chunk,
                    "lesson_count": len(chunk),
                    "time_range": f"{chunk[0]['start_label']} – {chunk[-1]['end_label']}",
                }
            )
    return sections
