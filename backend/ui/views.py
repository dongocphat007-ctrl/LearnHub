from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import render


COURSES = [
    {
        "id": 1,
        "name": "Python thực chiến: từ cơ bản đến dự án đầu tiên",
        "category": "Lập trình",
        "level": "Cơ bản",
        "instructor": "Nguyễn Minh Anh",
        "title": "Kỹ sư phần mềm · 8 năm kinh nghiệm",
        "price": 549000,
        "lessons": 32,
        "hours": 12,
        "rating": "4.9",
        "students": 1840,
        "progress": 38,
        "image": "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?auto=format&fit=crop&w=1000&q=85",
        "description": "Nắm vững Python qua bài tập thực tế, tư duy giải quyết vấn đề và một dự án hoàn chỉnh có thể đưa vào portfolio.",
        "accent": "blue",
        "chapters": ["Làm quen với Python", "Kiểu dữ liệu và cấu trúc điều khiển", "Hàm, module và xử lý lỗi", "Xây dựng ứng dụng quản lý chi tiêu"],
    },
    {
        "id": 2,
        "name": "Thiết kế UI/UX hiện đại với Figma",
        "category": "Thiết kế",
        "level": "Cơ bản",
        "instructor": "Lê Hoàng Yến",
        "title": "Product Designer · Mentor tại DesignLab",
        "price": 429000,
        "lessons": 24,
        "hours": 9,
        "rating": "4.8",
        "students": 1260,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1586717791821-3f44a563fa4c?auto=format&fit=crop&w=1000&q=85",
        "description": "Đi từ nghiên cứu người dùng đến prototype tương tác, với quy trình thiết kế sản phẩm số dễ áp dụng vào công việc.",
        "accent": "purple",
        "chapters": ["Tư duy thiết kế lấy người dùng làm trung tâm", "Wireframe và cấu trúc thông tin", "Component và design system", "Prototype và handoff"],
    },
    {
        "id": 3,
        "name": "Digital Marketing: chiến lược đến thực thi",
        "category": "Kinh doanh",
        "level": "Trung cấp",
        "instructor": "Trần Quốc Bảo",
        "title": "Growth Lead · 10 năm trong ngành",
        "price": 699000,
        "lessons": 28,
        "hours": 11,
        "rating": "4.9",
        "students": 980,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=1000&q=85",
        "description": "Lập kế hoạch marketing dựa trên dữ liệu, chọn đúng kênh và đo lường hiệu quả qua từng chiến dịch.",
        "accent": "orange",
        "chapters": ["Nền tảng chiến lược", "Content và social media", "Quảng cáo trả phí", "Analytics và tối ưu chuyển đổi"],
    },
    {
        "id": 4,
        "name": "Phân tích dữ liệu với SQL và Power BI",
        "category": "Dữ liệu",
        "level": "Cơ bản",
        "instructor": "Phạm Thu Hà",
        "title": "Data Analyst · Chuyên gia BI",
        "price": 599000,
        "lessons": 30,
        "hours": 13,
        "rating": "4.8",
        "students": 1430,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1000&q=85",
        "description": "Biến dữ liệu thô thành insight và dashboard trực quan để hỗ trợ quyết định kinh doanh.",
        "accent": "teal",
        "chapters": ["SQL nền tảng", "Làm sạch dữ liệu", "Mô hình dữ liệu trong Power BI", "Dashboard và kể chuyện bằng dữ liệu"],
    },
    {
        "id": 5,
        "name": "JavaScript và React cho người mới bắt đầu",
        "category": "Lập trình",
        "level": "Cơ bản",
        "instructor": "Đỗ Đức Long",
        "title": "Frontend Engineer · Open source contributor",
        "price": 749000,
        "lessons": 36,
        "hours": 15,
        "rating": "5.0",
        "students": 2110,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=1000&q=85",
        "description": "Học JavaScript hiện đại, React và cách xây dựng giao diện web có thể mở rộng.",
        "accent": "yellow",
        "chapters": ["JavaScript hiện đại", "React và component", "State, props và hooks", "Hoàn thiện ứng dụng web"],
    },
    {
        "id": 6,
        "name": "Tiếng Anh giao tiếp cho môi trường công sở",
        "category": "Ngoại ngữ",
        "level": "Mọi trình độ",
        "instructor": "Vũ Khánh Linh",
        "title": "English Coach · TESOL certified",
        "price": 389000,
        "lessons": 20,
        "hours": 7,
        "rating": "4.9",
        "students": 870,
        "progress": 0,
        "image": "https://images.unsplash.com/photo-1521737711867-e3b97375f902?auto=format&fit=crop&w=1000&q=85",
        "description": "Tự tin họp, thuyết trình và trao đổi công việc bằng tiếng Anh với các tình huống thực tế.",
        "accent": "pink",
        "chapters": ["Giới thiệu bản thân và công việc", "Họp và trao đổi ý kiến", "Thuyết trình rõ ràng", "Email và giao tiếp chuyên nghiệp"],
    },
]
for course in COURSES:
    course["price_display"] = f"{course['price']:,}".replace(",", ".")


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
            "query": query,
            "selected_category": category,
            "selected_price": price_range,
            "result_count": len(courses),
        },
    )


def course_detail(request, course_id):
    course = next((item for item in COURSES if item["id"] == course_id), None)
    if course is None:
        raise Http404("Khóa học không tồn tại.")
    return render(request, "courses/course_detail.html", {"course": course})
