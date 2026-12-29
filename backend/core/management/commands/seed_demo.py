"""Lệnh tạo dữ liệu mẫu idempotent cho LearnHub (REQ-OPS-02 / DEC-007).

Chạy lại nhiều lần không tạo bản ghi trùng lặp.
Phạm vi bản khung Tuần 2:
- Phòng ban & chức vụ nội bộ công ty (Department, Position).
- Tài khoản 3 vai trò chuẩn (admin, instructor thỉnh giảng, student nhân viên công ty)
  kèm StudentProfile / InstructorProfile tách biệt đúng DEC-007.
- Danh mục, khóa học đã xuất bản, chương, bài học (có preview), topic, quiz, câu hỏi & đáp án.
- Voucher, đơn hàng & chi tiết đơn hàng mẫu.
- Thông báo khởi tạo idempotent qua create_notification(event_key=...).

Lưu ý: Dữ liệu lịch sử QuizAttempt đa dạng cho Skill Radar sẽ được bổ sung sau khi
app `learning` của Trang được merge vào nhánh `develop` ở Tuần 3.
"""

from __future__ import annotations

import os
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from accounts.models import Department, InstructorProfile, Position, StudentProfile
from core.youtube import (
    PYTHON_BASIC_SECTION_GROUPS,
    PYTHON_BASIC_YOUTUBE_CHAPTERS,
    PYTHON_BASIC_YOUTUBE_URL,
    split_youtube_video_into_sections,
)
from courses.models import Category, Choice, Course, Lesson, Question, Quiz, Section, Topic
from notifications.models import Notification
from notifications.services import create_notification
from orders.models import Order, OrderItem, Voucher

User = get_user_model()


class Command(BaseCommand):
    help = "Tạo dữ liệu mẫu LearnHub cho môi trường phát triển/demo (idempotent)."

    @transaction.atomic
    def handle(self, *args, **options):
        demo_password = os.getenv("SEED_DEMO_PASSWORD", "LearnHub@2026")

        departments = self._seed_departments()
        positions = self._seed_positions()
        users = self._seed_users(demo_password, departments, positions)
        courses = self._seed_courses_and_quiz(users)
        self._seed_orders(users, courses)
        self._seed_notifications(users, courses)

        self.stdout.write(
            self.style.SUCCESS(
                "Đã đồng bộ dữ liệu mẫu LearnHub thành công (idempotent). "
                "Tài khoản mẫu: admin@learnhub.local, gv.python@learnhub.local, "
                "gv.data@learnhub.local, hv.an@learnhub.local, hv.binh@learnhub.local."
            )
        )

    def _seed_departments(self) -> dict[str, Department]:
        specs = [
            ("IT", "Phòng Công nghệ Thông tin", "Phát triển phần mềm và hạ tầng kỹ thuật nội bộ."),
            ("SALES", "Phòng Kinh doanh", "Phát triển thị trường và chăm sóc khách hàng doanh nghiệp."),
            ("HR", "Phòng Nhân sự & Đào tạo", "Tuyển dụng và quản lý đào tạo nội bộ."),
        ]
        result = {}
        for code, name, description in specs:
            dept, _ = Department.objects.update_or_create(
                code=code,
                defaults={"name": name, "description": description},
            )
            result[code] = dept
        return result

    def _seed_positions(self) -> dict[str, Position]:
        specs = [
            ("STAFF", "Chuyên viên", "Nhân viên chuyên môn thuộc các phòng ban."),
            ("LEAD", "Trưởng nhóm", "Phụ trách điều phối nhóm công việc."),
            ("HEAD", "Trưởng phòng", "Quản lý phòng ban và phát triển đội ngũ."),
            ("MANAGER", "Quản lý bộ phận", "Quản lý vận hành và đào tạo bộ phận."),
        ]
        result = {}
        for code, name, description in specs:
            pos, _ = Position.objects.update_or_create(
                code=code,
                defaults={"name": name, "description": description},
            )
            result[code] = pos
        return result

    def _get_or_create_user(self, *, email: str, password: str, defaults: dict):
        user, created = User.objects.get_or_create(email=email, defaults=defaults)
        if created:
            user.set_password(password)
            user.save(update_fields=["password"])
        else:
            changed = []
            for field in ("first_name", "last_name", "role", "is_staff", "is_superuser", "is_active"):
                if field in defaults and getattr(user, field) != defaults[field]:
                    setattr(user, field, defaults[field])
                    changed.append(field)
            if changed:
                user.save(update_fields=changed)
        return user

    def _seed_users(
        self,
        demo_password: str,
        departments: dict[str, Department],
        positions: dict[str, Position],
    ) -> dict[str, User]:
        admin_user = self._get_or_create_user(
            email="admin@learnhub.local",
            password=demo_password,
            defaults={
                "first_name": "Quản trị",
                "last_name": "LearnHub",
                "role": User.Role.ADMIN,
                "is_staff": True,
                "is_superuser": True,
                "is_active": True,
            },
        )

        gv_python = self._get_or_create_user(
            email="gv.python@learnhub.local",
            password=demo_password,
            defaults={
                "first_name": "Minh Khoa",
                "last_name": "Trần",
                "phone": "0901000001",
                "role": User.Role.INSTRUCTOR,
                "is_staff": False,
                "is_superuser": False,
                "is_active": True,
            },
        )
        InstructorProfile.objects.update_or_create(
            user=gv_python,
            defaults={
                "instructor_code": "GV-TG-001",
                "degree": "Tiến sĩ Khoa học Máy tính",
                "qualification": "Giảng viên thỉnh giảng cao cấp / Kiến trúc sư phần mềm",
                "certificates": "AWS Solutions Architect Professional; Chứng chỉ Nghiệp vụ Sư phạm Đại học",
                "specialty": "Python, Django & Kiến trúc hệ thống web",
                "years_of_experience": 12,
                "organization": "Khoa CNTT - Đại học Bách Khoa (Thỉnh giảng)",
                "bio": "12 năm kinh nghiệm thiết kế hệ thống Python/Django và đào tạo kỹ sư doanh nghiệp.",
                "portfolio_url": "https://example.org/instructors/tran-minh-khoa",
                "is_verified": True,
            },
        )

        gv_data = self._get_or_create_user(
            email="gv.data@learnhub.local",
            password=demo_password,
            defaults={
                "first_name": "Hoàng Mai",
                "last_name": "Lê",
                "phone": "0901000002",
                "role": User.Role.INSTRUCTOR,
                "is_staff": False,
                "is_superuser": False,
                "is_active": True,
            },
        )
        InstructorProfile.objects.update_or_create(
            user=gv_data,
            defaults={
                "instructor_code": "GV-TG-002",
                "degree": "Thạc sĩ Khoa học Dữ liệu",
                "qualification": "Chuyên gia Dữ liệu & Giảng viên thỉnh giảng",
                "certificates": "Google Professional Data Engineer; Microsoft Certified Trainer",
                "specialty": "PostgreSQL, BI & Phân tích dữ liệu doanh nghiệp",
                "years_of_experience": 9,
                "organization": "Học viện Dữ liệu Ứng dụng (Thỉnh giảng)",
                "bio": "Chuyên đào tạo SQL, PostgreSQL và kỹ năng đọc báo cáo dữ liệu cho doanh nghiệp.",
                "portfolio_url": "https://example.org/instructors/le-hoang-mai",
                "is_verified": True,
            },
        )

        hv_an = self._get_or_create_user(
            email="hv.an@learnhub.local",
            password=demo_password,
            defaults={
                "first_name": "Văn An",
                "last_name": "Nguyễn",
                "phone": "0902000001",
                "role": User.Role.STUDENT,
                "is_staff": False,
                "is_superuser": False,
                "is_active": True,
            },
        )
        StudentProfile.objects.update_or_create(
            user=hv_an,
            defaults={
                "employee_code": "NV-2026-001",
                "department": departments["IT"],
                "position": positions["STAFF"],
                "work_unit": "Đội Phát triển Phần mềm Nội bộ",
            },
        )

        hv_binh = self._get_or_create_user(
            email="hv.binh@learnhub.local",
            password=demo_password,
            defaults={
                "first_name": "Thị Bình",
                "last_name": "Phạm",
                "phone": "0902000002",
                "role": User.Role.STUDENT,
                "is_staff": False,
                "is_superuser": False,
                "is_active": True,
            },
        )
        StudentProfile.objects.update_or_create(
            user=hv_binh,
            defaults={
                "employee_code": "NV-2026-002",
                "department": departments["SALES"],
                "position": positions["LEAD"],
                "work_unit": "Khối Khách hàng Doanh nghiệp",
            },
        )

        return {
            "admin": admin_user,
            "gv_python": gv_python,
            "gv_data": gv_data,
            "hv_an": hv_an,
            "hv_binh": hv_binh,
        }

    def _seed_courses_and_quiz(self, users: dict[str, User]) -> dict[str, Course]:
        cat_backend, _ = Category.objects.update_or_create(
            slug="lap-trinh-backend",
            defaults={
                "name": "Lập trình Backend",
                "description": "Khóa học thiết kế API, bảo mật và cơ sở dữ liệu với Python/Django.",
            },
        )
        cat_data, _ = Category.objects.update_or_create(
            slug="du-lieu-va-sql",
            defaults={
                "name": "Dữ liệu & SQL",
                "description": "Khóa học PostgreSQL, tối ưu truy vấn và phân tích dữ liệu nội bộ.",
            },
        )

        course_django, _ = Course.objects.update_or_create(
            slug="django-thuc-chien-cho-doanh-nghiep",
            defaults={
                "category": cat_backend,
                "instructor": users["gv_python"],
                "title": "Django Thực Chiến Cho Doanh Nghiệp",
                "short_description": "Xây dựng hệ thống web Django chuẩn service layer, phân quyền và PostgreSQL 16.",
                "description": (
                    "Khóa học do giảng viên thỉnh giảng biên soạn cho kỹ sư nội bộ: "
                    "tổ chức model/service, xác thực 3 vai trò, transaction an toàn và kiểm thử."
                ),
                "price": Decimal("790000"),
                "level": Course.Level.INTERMEDIATE,
                "status": Course.Status.PUBLISHED,
            },
        )

        course_sql, _ = Course.objects.update_or_create(
            slug="postgresql-va-phan-tich-du-lieu-noi-bo",
            defaults={
                "category": cat_data,
                "instructor": users["gv_data"],
                "title": "PostgreSQL & Phân Tích Dữ Liệu Nội Bộ",
                "short_description": "Làm chủ truy vấn SQL, đánh index và trực quan hóa chỉ số vận hành công ty.",
                "description": (
                    "Khóa học giúp nhân viên các phòng ban khai thác PostgreSQL hiệu quả, "
                    "lập báo cáo KPI và tránh lỗi hiệu năng truy vấn."
                ),
                "price": Decimal("590000"),
                "level": Course.Level.BEGINNER,
                "status": Course.Status.PUBLISHED,
            },
        )

        sec1, _ = Section.objects.update_or_create(
            course=course_django,
            order=1,
            defaults={"title": "Chương 1: Kiến trúc dự án & Xác thực"},
        )
        sec2, _ = Section.objects.update_or_create(
            course=course_django,
            order=2,
            defaults={"title": "Chương 2: ORM, Transaction & Kiểm thử"},
        )

        lesson_preview, _ = Lesson.objects.update_or_create(
            section=sec1,
            order=1,
            defaults={
                "title": "[Video có sẵn] Lập trình Python cơ bản cho người mới bắt đầu (Học thử YouTube)",
                "lesson_type": Lesson.LessonType.VIDEO,
                "video_url": "https://youtu.be/cZQ6m3W4OU4",
                "content": "Video có sẵn từ YouTube: bài giảng Python cơ bản giúp học viên nắm vững nền tảng trước khi thực hành Django.",
                "duration_minutes": 15,
                "is_preview": True,
            },
        )
        Lesson.objects.update_or_create(
            section=sec1,
            order=2,
            defaults={
                "title": "[Học trực tiếp] Thiết kế Custom User 3 vai trò & Phân quyền (Google Meet)",
                "lesson_type": Lesson.LessonType.VIDEO,
                "video_url": "https://meet.google.com/learnhub-django-live",
                "content": "Buổi học trực tiếp qua Google Meet cùng giảng viên thỉnh giảng về phân quyền 3 vai trò và hồ sơ người dùng.",
                "duration_minutes": 45,
                "is_preview": False,
            },
        )
        lesson_orm, _ = Lesson.objects.update_or_create(
            section=sec2,
            order=1,
            defaults={
                "title": "Transaction atomic, select_for_update và chống trùng thanh toán",
                "lesson_type": Lesson.LessonType.ARTICLE,
                "content": "Áp dụng idempotency key và row-level locking trên PostgreSQL 16.",
                "duration_minutes": 30,
                "is_preview": False,
            },
        )

        sql_sec1, _ = Section.objects.update_or_create(
            course=course_sql,
            order=1,
            defaults={"title": "Chương 1: Tư duy dữ liệu & Truy vấn cơ bản"},
        )
        Lesson.objects.update_or_create(
            section=sql_sec1,
            order=1,
            defaults={
                "title": "Giới thiệu PostgreSQL 16 trong doanh nghiệp (Học thử)",
                "lesson_type": Lesson.LessonType.ARTICLE,
                "content": "Tổng quan bảng quan hệ, khóa ngoại và nguyên tắc toàn vẹn dữ liệu.",
                "duration_minutes": 12,
                "is_preview": True,
            },
        )

        topic_names = [
            ("orm-truy-van", "ORM & Truy vấn"),
            ("xac-thuc-phan-quyen", "Xác thực & Phân quyền"),
            ("transaction-thanh-toan", "Transaction & Thanh toán"),
            ("kiem-thu-tu-dong", "Kiểm thử tự động"),
        ]
        topics = {}
        for slug, name in topic_names:
            topic, _ = Topic.objects.update_or_create(
                course=course_django,
                slug=slug,
                defaults={"name": name},
            )
            topics[slug] = topic

        quiz, _ = Quiz.objects.update_or_create(
            course=course_django,
            title="Kiểm tra nền tảng Django Thực Chiến",
            defaults={
                "lesson": lesson_orm,
                "description": "Bài kiểm tra 4 chủ đề cốt lõi chuẩn bị dữ liệu cho Skill Radar.",
                "pass_score": 70,
                "time_limit_minutes": 15,
                "is_published": True,
                "is_ai_generated": False,
            },
        )

        question_specs = [
            (
                1,
                topics["xac-thuc-phan-quyen"],
                "Trong LearnHub, lớp nào bắt buộc phải kiểm tra phân quyền vai trò?",
                [
                    ("Backend (decorator/service/view) kiểm tra trên máy chủ", True),
                    ("Chỉ cần ẩn nút trên giao diện HTML là đủ", False),
                    ("Để trình duyệt tự kiểm tra bằng localStorage", False),
                ],
            ),
            (
                2,
                topics["orm-truy-van"],
                "Phương thức nào giúp giảm lỗi N+1 query khi truy vấn ForeignKey trong Django?",
                [
                    ("select_related()", True),
                    ("count()", False),
                    ("delete()", False),
                ],
            ),
            (
                3,
                topics["transaction-thanh-toan"],
                "Cơ chế nào giúp xử lý webhook thanh toán an toàn khi cổng gửi trùng request?",
                [
                    ("transaction.atomic() kết hợp idempotency key và khóa dòng", True),
                    ("Tắt kiểm tra trạng thái đơn hàng", False),
                    ("Chỉ kiểm tra bằng biến toàn cục trong RAM", False),
                ],
            ),
            (
                4,
                topics["kiem-thu-tu-dong"],
                "Mục tiêu quan trọng nhất khi viết test cho luồng nhạy cảm là gì?",
                [
                    ("Kiểm tra cả happy path lẫn nhánh quyền/ownership/lỗi (403, replay, khóa)", True),
                    ("Chỉ cần kiểm tra HTTP 200 ở trang chủ", False),
                    ("Bỏ qua test khi đã chạy thử bằng tay", False),
                ],
            ),
        ]
        for order_idx, topic, content, choices in question_specs:
            question, _ = Question.objects.update_or_create(
                quiz=quiz,
                order=order_idx,
                defaults={
                    "topic": topic,
                    "content": content,
                    "question_type": Question.QuestionType.SINGLE,
                    "points": 1,
                },
            )
            for choice_content, is_correct in choices:
                Choice.objects.update_or_create(
                    question=question,
                    content=choice_content,
                    defaults={"is_correct": is_correct},
                )

        course_python_yt, _ = Course.objects.update_or_create(
            slug="python-co-ban-video-youtube",
            defaults={
                "category": cat_backend,
                "instructor": users["gv_python"],
                "title": "Python Cơ Bản Từ Đầu (Video có sẵn — Tự chia 31 bài YouTube)",
                "short_description": (
                    "Khóa học video YouTube có sẵn (cZQ6m3W4OU4) được tự động chia thành "
                    "5 chương và 31 bài học theo đúng mốc thời gian."
                ),
                "description": (
                    "Học Python từ con số 0 qua video bài giảng YouTube được tự động tách thành "
                    "31 bài học ngắn có mốc start/end rõ ràng: biến, chuỗi, list, hàm, vòng lặp, "
                    "xử lý file, OOP và dự án thi trắc nghiệm."
                ),
                "price": Decimal("549000"),
                "level": Course.Level.BEGINNER,
                "status": Course.Status.PUBLISHED,
            },
        )
        python_sections = split_youtube_video_into_sections(
            PYTHON_BASIC_YOUTUBE_URL,
            PYTHON_BASIC_YOUTUBE_CHAPTERS,
            section_groups=PYTHON_BASIC_SECTION_GROUPS,
            preview_count=3,
        )
        for sec_data in python_sections:
            section_obj, _ = Section.objects.update_or_create(
                course=course_python_yt,
                order=sec_data["number"],
                defaults={"title": sec_data["title"]},
            )
            for lesson_order, lesson_data in enumerate(sec_data["lessons"], start=1):
                Lesson.objects.update_or_create(
                    section=section_obj,
                    order=lesson_order,
                    defaults={
                        "title": f"[Video có sẵn] Bài {lesson_data['index']}: {lesson_data['title']}",
                        "lesson_type": Lesson.LessonType.VIDEO,
                        "video_url": lesson_data["embed_url"],
                        "content": (
                            f"Đoạn video YouTube ({lesson_data['time_range']}, "
                            f"thời lượng {lesson_data['duration_label']}). "
                            f"Xem gốc: {lesson_data['watch_url']}"
                        ),
                        "duration_minutes": lesson_data["duration_minutes"],
                        "is_preview": lesson_data["is_preview"],
                    },
                )

        # Đảm bảo biến lesson_preview được tham chiếu rõ ràng cho người bảo trì
        _ = lesson_preview
        return {"django": course_django, "sql": course_sql, "python_yt": course_python_yt}

    def _seed_orders(self, users: dict[str, User], courses: dict[str, Course]) -> None:
        now = timezone.now()
        Voucher.objects.update_or_create(
            code="WELCOME20",
            defaults={
                "discount_percent": 20,
                "max_discount_amount": Decimal("200000"),
                "valid_from": now - timedelta(days=1),
                "valid_until": now + timedelta(days=90),
                "usage_limit": 100,
                "is_active": True,
            },
        )

        course_django = courses["django"]
        order, _ = Order.objects.update_or_create(
            order_code="LHDEMO2026001",
            defaults={
                "user": users["hv_an"],
                "status": Order.Status.PAID,
                "subtotal_amount": course_django.price,
                "voucher_discount_amount": Decimal("0"),
                "edu_discount_amount": Decimal("0"),
                "total_amount": course_django.price,
                "paid_at": now,
            },
        )
        OrderItem.objects.update_or_create(
            order=order,
            course_id=course_django.id,
            defaults={
                "course_title_snapshot": course_django.title,
                "original_price_snapshot": course_django.price,
                "unit_price_snapshot": course_django.price,
            },
        )

    def _seed_notifications(self, users: dict[str, User], courses: dict[str, Course]) -> None:
        create_notification(
            users["hv_an"],
            f"Đơn hàng LHDEMO2026001 đã thanh toán thành công cho khóa «{courses['django'].title}».",
            link="/accounts/profile/",
            message="Bạn đã được cấp dữ liệu mẫu để kiểm thử luồng học viên và thông báo.",
            category=Notification.Category.PAYMENT,
            event_key="seed:order-paid:LHDEMO2026001",
        )
        create_notification(
            users["gv_python"],
            f"Khóa học «{courses['django'].title}» đang ở trạng thái Đã xuất bản.",
            link="/accounts/profile/",
            message="Hồ sơ giảng viên thỉnh giảng của bạn đã được xác minh trên môi trường demo.",
            category=Notification.Category.COURSE,
            event_key="seed:course-published:django-thuc-chien-cho-doanh-nghiep",
        )
