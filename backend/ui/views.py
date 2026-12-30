from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import render

from core.youtube import (
    PYTHON_BASIC_SECTION_GROUPS,
    PYTHON_BASIC_YOUTUBE_CHAPTERS,
    PYTHON_BASIC_YOUTUBE_URL,
    build_youtube_embed_url,
    extract_youtube_video_id,
    split_youtube_video_into_sections,
)


DELIVERY_MODE_RECORDED = "recorded_youtube"
DELIVERY_MODE_LIVE = "live_meet"

DELIVERY_MODE_CHOICES = [
    (DELIVERY_MODE_RECORDED, "Video có sẵn (YouTube)"),
    (DELIVERY_MODE_LIVE, "Học trực tiếp (Google Meet)"),
]

PYTHON_COURSE_SECTIONS = split_youtube_video_into_sections(
    PYTHON_BASIC_YOUTUBE_URL,
    PYTHON_BASIC_YOUTUBE_CHAPTERS,
    section_groups=PYTHON_BASIC_SECTION_GROUPS,
    preview_count=3,
)


COURSES = [
    {
        "id": 1,
        "name": "Python thực chiến: từ cơ bản đến dự án đầu tiên",
        "category": "Lập trình",
        "level": "Cơ bản",
        "delivery_mode": DELIVERY_MODE_RECORDED,
        "delivery_label": "Video có sẵn",
        "delivery_platform": "YouTube",
        "youtube_url": PYTHON_BASIC_YOUTUBE_URL,
        "youtube_embed_url": "",
        "meet_url": "",
        "live_schedule": "",
        "instructor": "Nguyễn Minh Anh",
        "title": "Giảng viên thỉnh giảng · Kỹ sư phần mềm 8 năm kinh nghiệm",
        "price": 549000,
        "lessons": sum(sec["lesson_count"] for sec in PYTHON_COURSE_SECTIONS),
        "hours": 4,
        "rating": "4.9",
        "students": 1840,
        "progress": 38,
        "image": "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?auto=format&fit=crop&w=1000&q=85",
        "description": "Khóa học video bài giảng YouTube có sẵn (tự động chia 31 bài học theo mốc thời gian): nắm vững Python từ cài đặt đến dự án trắc nghiệm OOP.",
        "accent": "blue",
        "chapters": [sec["title"] for sec in PYTHON_COURSE_SECTIONS],
        "sections": PYTHON_COURSE_SECTIONS,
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
    sections = course.get("sections") or []
    flat_lessons = [lesson for section in sections for lesson in section["lessons"]]
    course["flat_lessons"] = flat_lessons
    if flat_lessons:
        course["lessons"] = len(flat_lessons)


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

    flat_lessons = course.get("flat_lessons") or []
    active_lesson = None
    prev_lesson = None
    next_lesson = None
    active_section_number = 1

    if flat_lessons:
        raw_index = request.GET.get("lesson", "").strip()
        try:
            requested_index = int(raw_index)
        except (TypeError, ValueError):
            requested_index = 1
        if requested_index < 1 or requested_index > len(flat_lessons):
            requested_index = 1

        active_lesson = flat_lessons[requested_index - 1]
        if requested_index > 1:
            prev_lesson = flat_lessons[requested_index - 2]
        if requested_index < len(flat_lessons):
            next_lesson = flat_lessons[requested_index]
        for section in course.get("sections") or []:
            if any(lesson["index"] == active_lesson["index"] for lesson in section["lessons"]):
                active_section_number = section["number"]
                break

    return render(
        request,
        "courses/course_detail.html",
        {
            "course": course,
            "active_lesson": active_lesson,
            "prev_lesson": prev_lesson,
            "next_lesson": next_lesson,
            "active_section_number": active_section_number,
            "total_split_lessons": len(flat_lessons),
        },
    )
