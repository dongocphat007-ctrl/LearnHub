from urllib.parse import parse_qs, urlparse
import re

from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import render


DELIVERY_MODE_RECORDED = "recorded_youtube"
DELIVERY_MODE_LIVE = "live_meet"

DELIVERY_MODE_CHOICES = [
    (DELIVERY_MODE_RECORDED, "Video có sẵn (YouTube)"),
    (DELIVERY_MODE_LIVE, "Học trực tiếp (Google Meet)"),
]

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


def build_youtube_embed_url(url: str) -> str:
    """Chuẩn hóa link YouTube sang URL nhúng iframe an toàn."""
    video_id = extract_youtube_video_id(url)
    return f"https://www.youtube.com/embed/{video_id}" if video_id else ""


COURSES = [
    {
        "id": 1,
        "name": "Python thực chiến: từ cơ bản đến dự án đầu tiên",
        "category": "Lập trình",
        "level": "Cơ bản",
        "delivery_mode": DELIVERY_MODE_RECORDED,
        "delivery_label": "Video có sẵn",
        "delivery_platform": "YouTube",
        "youtube_url": "https://youtu.be/cZQ6m3W4OU4",
        "youtube_embed_url": "",
        "meet_url": "",
        "live_schedule": "",
        "instructor": "Nguyễn Minh Anh",
        "title": "Giảng viên thỉnh giảng · Kỹ sư phần mềm 8 năm kinh nghiệm",
        "price": 549000,
        "lessons": 32,
        "hours": 12,
        "rating": "4.9",
        "students": 1840,
        "progress": 38,
        "image": "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?auto=format&fit=crop&w=1000&q=85",
        "description": "Khóa học video bài giảng YouTube có sẵn: nắm vững Python qua bài tập thực tế và dự án hoàn chỉnh, học mọi lúc mọi nơi.",
        "accent": "blue",
        "chapters": ["Làm quen với Python", "Kiểu dữ liệu và cấu trúc điều khiển", "Hàm, module và xử lý lỗi", "Xây dựng ứng dụng quản lý chi tiêu"],
    },
    {
        "id": 2,
        "name": "Thiết kế UI/UX hiện đại với Figma (Lớp tương tác)",
        "category": "Thiết kế",
        "level": "Cơ bản",
        "delivery_mode": DELIVERY_MODE_LIVE,
        "delivery_label": "Học trực tiếp",
        "delivery_platform": "Google Meet",
        "youtube_url": "",
        "youtube_embed_url": "",
        "meet_url": "https://meet.google.com/learnhub-uiux-live",
        "live_schedule": "Thứ 3 & Thứ 5 · 19:30 – 21:00 (Google Meet)",
        "instructor": "Lê Hoàng Yến",
        "title": "Giảng viên thỉnh giảng · Product Designer tại DesignLab",
        "price": 429000,
        "lessons": 24,
        "hours": 9,
        "rating": "4.8",
        "students": 1260,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1586717791821-3f44a563fa4c?auto=format&fit=crop&w=1000&q=85",
        "description": "Lớp học trực tiếp qua Google Meet cùng giảng viên: sửa bài trực tiếp, xây dựng wireframe, design system và prototype tương tác.",
        "accent": "purple",
        "chapters": ["Tư duy thiết kế lấy người dùng làm trung tâm", "Wireframe và cấu trúc thông tin", "Component và design system", "Prototype và handoff"],
    },
    {
        "id": 3,
        "name": "Digital Marketing: chiến lược đến thực thi",
        "category": "Kinh doanh",
        "level": "Trung cấp",
        "delivery_mode": DELIVERY_MODE_LIVE,
        "delivery_label": "Học trực tiếp",
        "delivery_platform": "Google Meet",
        "youtube_url": "",
        "youtube_embed_url": "",
        "meet_url": "https://meet.google.com/learnhub-mkt-live",
        "live_schedule": "Thứ 4 & Thứ 6 · 20:00 – 21:30 (Google Meet)",
        "instructor": "Trần Quốc Bảo",
        "title": "Giảng viên thỉnh giảng · Growth Lead 10 năm kinh nghiệm",
        "price": 699000,
        "lessons": 28,
        "hours": 11,
        "rating": "4.9",
        "students": 980,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=1000&q=85",
        "description": "Khóa học trực tiếp qua Google Meet: lập kế hoạch marketing dựa trên dữ liệu, thảo luận tình huống thực tế và tối ưu chuyển đổi.",
        "accent": "orange",
        "chapters": ["Nền tảng chiến lược", "Content và social media", "Quảng cáo trả phí", "Analytics và tối ưu chuyển đổi"],
    },
    {
        "id": 4,
        "name": "Phân tích dữ liệu với SQL và Power BI",
        "category": "Dữ liệu",
        "level": "Cơ bản",
        "delivery_mode": DELIVERY_MODE_RECORDED,
        "delivery_label": "Video có sẵn",
        "delivery_platform": "YouTube",
        "youtube_url": "https://www.youtube.com/watch?v=HXV3zeQKqGY",
        "youtube_embed_url": "https://www.youtube.com/embed/HXV3zeQKqGY",
        "meet_url": "",
        "live_schedule": "",
        "instructor": "Phạm Thu Hà",
        "title": "Giảng viên thỉnh giảng · Chuyên gia BI & Dữ liệu",
        "price": 599000,
        "lessons": 30,
        "hours": 13,
        "rating": "4.8",
        "students": 1430,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1000&q=85",
        "description": "Hệ thống bài giảng video YouTube có sẵn: biến dữ liệu thô thành insight và dashboard trực quan phục vụ ra quyết định.",
        "accent": "teal",
        "chapters": ["SQL nền tảng", "Làm sạch dữ liệu", "Mô hình dữ liệu trong Power BI", "Dashboard và kể chuyện bằng dữ liệu"],
    },
    {
        "id": 5,
        "name": "JavaScript và React cho người mới bắt đầu",
        "category": "Lập trình",
        "level": "Cơ bản",
        "delivery_mode": DELIVERY_MODE_RECORDED,
        "delivery_label": "Video có sẵn",
        "delivery_platform": "YouTube",
        "youtube_url": "https://www.youtube.com/watch?v=bMknfKXIFA8",
        "youtube_embed_url": "https://www.youtube.com/embed/bMknfKXIFA8",
        "meet_url": "",
        "live_schedule": "",
        "instructor": "Đỗ Đức Long",
        "title": "Giảng viên thỉnh giảng · Frontend Engineer",
        "price": 749000,
        "lessons": 36,
        "hours": 15,
        "rating": "5.0",
        "students": 2110,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=1000&q=85",
        "description": "Chuỗi video bài giảng YouTube có sẵn giúp học JavaScript hiện đại, React và xây dựng giao diện web mở rộng.",
        "accent": "yellow",
        "chapters": ["JavaScript hiện đại", "React và component", "State, props và hooks", "Hoàn thiện ứng dụng web"],
    },
    {
        "id": 6,
        "name": "Tiếng Anh giao tiếp cho môi trường công sở",
        "category": "Ngoại ngữ",
        "level": "Mọi trình độ",
        "delivery_mode": DELIVERY_MODE_LIVE,
        "delivery_label": "Học trực tiếp",
        "delivery_platform": "Google Meet",
        "youtube_url": "",
        "youtube_embed_url": "",
        "meet_url": "https://meet.google.com/learnhub-english-live",
        "live_schedule": "Thứ 2 & Thứ 4 · 19:00 – 20:30 (Google Meet)",
        "instructor": "Vũ Khánh Linh",
        "title": "Giảng viên thỉnh giảng · English Coach (TESOL)",
        "price": 389000,
        "lessons": 20,
        "hours": 7,
        "rating": "4.9",
        "students": 870,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1521737711867-e3b97375f902?auto=format&fit=crop&w=1000&q=85",
        "description": "Lớp luyện giao tiếp trực tiếp qua Google Meet: thực hành họp, thuyết trình và trao đổi công việc cùng giảng viên.",
        "accent": "pink",
        "chapters": ["Giới thiệu bản thân và công việc", "Họp và trao đổi ý kiến", "Thuyết trình rõ ràng", "Email và giao tiếp chuyên nghiệp"],
    },
]
for course in COURSES:
    course["price_display"] = f"{course['price']:,}".replace(",", ".")
    if course.get("youtube_url") and not course.get("youtube_embed_url"):
        course["youtube_embed_url"] = build_youtube_embed_url(course["youtube_url"])


def home(request):
    featured_courses = COURSES[:3]
    learning_course = next(
        (course for course in COURSES if course["progress"] > 0),
        COURSES[0] if COURSES else None,
    )
    return render(
        request,
        "home.html",
        {"featured_courses": featured_courses, "learning_course": learning_course},
    )


def course_list(request):
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    price_range = request.GET.get("price", "").strip()
    delivery = request.GET.get("delivery", "").strip()
    courses = COURSES
    if query:
        normalized_query = query.casefold()
        courses = [
            course
            for course in courses
            if normalized_query in course["name"].casefold()
            or normalized_query in course["description"].casefold()
            or normalized_query in course["instructor"].casefold()
        ]
    if category:
        courses = [course for course in courses if course["category"] == category]
    if delivery in {DELIVERY_MODE_RECORDED, DELIVERY_MODE_LIVE}:
        courses = [course for course in courses if course["delivery_mode"] == delivery]
    if price_range == "under-500":
        courses = [course for course in courses if course["price"] < 500000]
    elif price_range == "500-700":
        courses = [course for course in courses if 500000 <= course["price"] <= 700000]
    elif price_range == "over-700":
        courses = [course for course in courses if course["price"] > 700000]

    page_obj = Paginator(courses, 4).get_page(request.GET.get("page"))
    categories = sorted({course["category"] for course in COURSES})
    return render(
        request,
        "courses/course_list.html",
        {
            "page_obj": page_obj,
            "categories": categories,
            "delivery_choices": DELIVERY_MODE_CHOICES,
            "query": query,
            "selected_category": category,
            "selected_price": price_range,
            "selected_delivery": delivery,
            "result_count": len(courses),
        },
    )


def course_detail(request, course_id):
    course = next((item for item in COURSES if item["id"] == course_id), None)
    if course is None:
        raise Http404("Khóa học không tồn tại.")
    return render(request, "courses/course_detail.html", {"course": course})
