from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from courses.models import Category, Course
from orders.models import (
    Cart,
    CartItem,
    Combo,
    FlashSale,
    GiftCode,
    Order,
    OrderItem,
    Voucher,
)
from orders.services.referral_service import get_or_create_referral_code
from payments.models import (
    Payment,
    PaymentReconciliationLog,
    Wallet,
    WalletTransaction,
)

User = get_user_model()


class Command(BaseCommand):
    help = "Tạo dữ liệu demo (idempotent) cho phân hệ orders & payments trên môi trường local."

    def handle(self, *args, **options):
        now = timezone.now()
        demo_password = "DemoPassword123!"

        with transaction.atomic():
            # 1. Demo users
            admin, _ = User.objects.get_or_create(
                email="admin.demo@learnhub.vn",
                defaults={
                    "first_name": "Admin",
                    "last_name": "LearnHub",
                    "is_staff": True,
                    "is_superuser": True,
                    "role": User.Role.ADMIN,
                },
            )
            admin.set_password(demo_password)
            admin.save(update_fields=["password"])

            student, _ = User.objects.get_or_create(
                email="sv.demo@hcmus.edu.vn",
                defaults={
                    "first_name": "Minh",
                    "last_name": "Hiếu (.edu.vn)",
                },
            )
            student.set_password(demo_password)
            student.save(update_fields=["password"])

            friend, _ = User.objects.get_or_create(
                email="banbe.demo@gmail.com",
                defaults={
                    "first_name": "Bạn Bè",
                    "last_name": "Demo",
                },
            )
            friend.set_password(demo_password)
            friend.save(update_fields=["password"])

            instructor, _ = User.objects.get_or_create(
                email="giangvien.demo@learnhub.vn",
                defaults={
                    "first_name": "Giảng Viên",
                    "last_name": "Thỉnh Giảng",
                },
            )
            instructor.set_password(demo_password)
            instructor.save(update_fields=["password"])

            # 2. Category & Published Courses
            cat_prog, _ = Category.objects.get_or_create(
                name="Lập trình Backend",
                defaults={"description": "Khóa học Python, Django và PostgreSQL"},
            )
            cat_design, _ = Category.objects.get_or_create(
                name="Thiết kế UI/UX",
                defaults={"description": "Khóa học Figma và thiết kế sản phẩm"},
            )

            course_py, _ = Course.objects.update_or_create(
                slug="python-thuc-chien-demo",
                defaults={
                    "category": cat_prog,
                    "instructor": instructor,
                    "title": "Python Thực Chiến Từ Cơ Bản Đến Dự Án",
                    "short_description": "Nắm vững Python qua dự án thực tế.",
                    "price": Decimal("600000"),
                    "status": Course.Status.PUBLISHED,
                },
            )
            course_dj, _ = Course.objects.update_or_create(
                slug="django-postgresql-16-demo",
                defaults={
                    "category": cat_prog,
                    "instructor": instructor,
                    "title": "Django 6 & PostgreSQL 16 Chuyên Sâu",
                    "short_description": "Xây dựng hệ thống thanh toán atomic và bảo mật.",
                    "price": Decimal("750000"),
                    "status": Course.Status.PUBLISHED,
                },
            )
            course_ui, _ = Course.objects.update_or_create(
                slug="figma-ui-ux-demo",
                defaults={
                    "category": cat_design,
                    "instructor": instructor,
                    "title": "Thiết Kế UI/UX Hiện Đại Với Figma",
                    "short_description": "Từ wireframe đến design system hoàn chỉnh.",
                    "price": Decimal("450000"),
                    "status": Course.Status.PUBLISHED,
                },
            )

            # 3. Flash Sale & Combo (REQ-ORDER-05)
            FlashSale.objects.update_or_create(
                course=course_py,
                title="Flash Sale Demo Tuần 4",
                defaults={
                    "sale_price": Decimal("399000"),
                    "starts_at": now - timedelta(hours=1),
                    "ends_at": now + timedelta(hours=12),
                    "is_active": True,
                },
            )
            combo, _ = Combo.objects.update_or_create(
                slug="combo-backend-python-django-demo",
                defaults={
                    "title": "Combo Backend Fullstack (Python + Django)",
                    "description": "Tiết kiệm 351.000đ khi mua trọn bộ 2 khóa Backend.",
                    "combo_price": Decimal("999000"),
                    "is_active": True,
                    "valid_from": now - timedelta(days=1),
                    "valid_until": now + timedelta(days=14),
                },
            )
            combo.courses.set([course_py, course_dj])

            # 4. Vouchers (REQ-ORDER-03)
            voucher_ok, _ = Voucher.objects.update_or_create(
                code="LEARNHUB20",
                defaults={
                    "discount_percent": 20,
                    "max_discount_amount": Decimal("150000"),
                    "valid_from": now - timedelta(days=1),
                    "valid_until": now + timedelta(days=30),
                    "usage_limit": 20,
                    "used_count": 1,
                    "is_active": True,
                },
            )
            Voucher.objects.update_or_create(
                code="HETLUOT",
                defaults={
                    "discount_percent": 50,
                    "max_discount_amount": Decimal("200000"),
                    "valid_from": now - timedelta(days=1),
                    "valid_until": now + timedelta(days=30),
                    "usage_limit": 1,
                    "used_count": 1,
                    "is_active": True,
                },
            )

            # 5. Cart pre-filled for student demo
            cart, _ = Cart.objects.get_or_create(user=student)
            CartItem.objects.get_or_create(cart=cart, course=course_py)
            CartItem.objects.get_or_create(cart=cart, course=course_ui)

            # 6. Wallet for student (REQ-PAY-05/06)
            wallet, _ = Wallet.objects.get_or_create(
                user=student,
                defaults={"balance": Decimal("1500000")},
            )
            if wallet.balance < Decimal("500000"):
                wallet.balance = Decimal("1500000")
                wallet.save(update_fields=["balance", "updated_at"])

            # 7. Sample Orders & Payments for PDF, Excel, Chart.js & Reconciliation
            # 7a. Paid order -> ready for PDF invoice & positive revenue
            paid_order, _ = Order.objects.update_or_create(
                order_code="LHDEMO20270101",
                defaults={
                    "user": student,
                    "voucher": voucher_ok,
                    "status": Order.Status.PAID,
                    "subtotal_amount": Decimal("750000"),
                    "voucher_discount_amount": Decimal("150000"),
                    "edu_discount_amount": Decimal("60000"),
                    "total_amount": Decimal("540000"),
                    "paid_at": now - timedelta(days=1),
                },
            )
            OrderItem.objects.get_or_create(
                order=paid_order,
                course=course_dj,
                defaults={
                    "course_title_snapshot": course_dj.title,
                    "original_price_snapshot": course_dj.price,
                    "unit_price_snapshot": course_dj.price,
                },
            )
            Payment.objects.update_or_create(
                provider_transaction_id="SEPAY-DEMO-PAID-001",
                defaults={
                    "order": paid_order,
                    "provider": Payment.Provider.SEPAY,
                    "method": Payment.Method.BANK_TRANSFER_QR,
                    "status": Payment.Status.SUCCEEDED,
                    "amount": Decimal("540000"),
                    "received_amount": Decimal("540000"),
                    "transfer_content": paid_order.order_code,
                    "raw_response": {"id": "SEPAY-DEMO-PAID-001", "transferAmount": 540000},
                    "paid_at": now - timedelta(days=1),
                },
            )

            # 7b. Refunded order -> demonstrates net revenue = gross - refunded
            refunded_order, _ = Order.objects.update_or_create(
                order_code="LHDEMO20270102",
                defaults={
                    "user": student,
                    "status": Order.Status.REFUNDED,
                    "subtotal_amount": Decimal("450000"),
                    "total_amount": Decimal("450000"),
                    "paid_at": now - timedelta(days=2),
                },
            )
            OrderItem.objects.get_or_create(
                order=refunded_order,
                course=course_ui,
                defaults={
                    "course_title_snapshot": course_ui.title,
                    "original_price_snapshot": course_ui.price,
                    "unit_price_snapshot": course_ui.price,
                },
            )
            refunded_payment, _ = Payment.objects.update_or_create(
                provider_transaction_id="WALLET-DEMO-REFUND-002",
                defaults={
                    "order": refunded_order,
                    "provider": Payment.Provider.WALLET,
                    "method": Payment.Method.WALLET,
                    "status": Payment.Status.REFUNDED,
                    "amount": Decimal("450000"),
                    "received_amount": Decimal("450000"),
                    "transfer_content": refunded_order.order_code,
                    "paid_at": now - timedelta(days=2),
                },
            )
            WalletTransaction.objects.get_or_create(
                idempotency_key=f"refund:order:{refunded_order.pk}",
                defaults={
                    "wallet": wallet,
                    "transaction_type": WalletTransaction.TransactionType.REFUND,
                    "amount": Decimal("450000"),
                    "balance_before": Decimal("1050000"),
                    "balance_after": Decimal("1500000"),
                    "reference_code": refunded_order.order_code,
                    "order": refunded_order,
                    "payment": refunded_payment,
                    "note": "Hoàn tiền demo đơn LHDEMO20270102",
                },
            )

            # 7c. Mismatched order -> ready for Admin reconciliation queue
            recon_order, _ = Order.objects.update_or_create(
                order_code="LHDEMO20270103",
                defaults={
                    "user": friend,
                    "status": Order.Status.NEEDS_RECONCILIATION,
                    "subtotal_amount": Decimal("600000"),
                    "total_amount": Decimal("600000"),
                    "expires_at": now + timedelta(hours=2),
                },
            )
            OrderItem.objects.get_or_create(
                order=recon_order,
                course=course_py,
                defaults={
                    "course_title_snapshot": course_py.title,
                    "original_price_snapshot": course_py.price,
                    "unit_price_snapshot": course_py.price,
                },
            )
            recon_payment, created_recon = Payment.objects.update_or_create(
                provider_transaction_id="SEPAY-DEMO-SHORT-003",
                defaults={
                    "order": recon_order,
                    "provider": Payment.Provider.SEPAY,
                    "method": Payment.Method.BANK_TRANSFER_QR,
                    "status": Payment.Status.NEEDS_RECONCILIATION,
                    "amount": Decimal("600000"),
                    "received_amount": Decimal("500000"),
                    "transfer_content": recon_order.order_code,
                    "raw_response": {"id": "SEPAY-DEMO-SHORT-003", "transferAmount": 500000},
                },
            )
            if created_recon:
                PaymentReconciliationLog.objects.create(
                    payment=recon_payment,
                    actor=None,
                    action=PaymentReconciliationLog.Action.FLAGGED,
                    previous_status=Payment.Status.PENDING,
                    new_status=Payment.Status.NEEDS_RECONCILIATION,
                    note="Chuyển thiếu 100.000 VND cho đơn LHDEMO20270103 (cần 600.000, thực nhận 500.000).",
                )

            # 7d. Pending order -> ready for live VietQR / Wallet / DEBUG webhook demo
            pending_order, _ = Order.objects.update_or_create(
                order_code="LHDEMO20270104",
                defaults={
                    "user": student,
                    "status": Order.Status.PENDING,
                    "subtotal_amount": Decimal("399000"),
                    "edu_discount_amount": Decimal("39900"),
                    "total_amount": Decimal("359100"),
                    "expires_at": now + timedelta(minutes=30),
                },
            )
            OrderItem.objects.get_or_create(
                order=pending_order,
                course=course_py,
                defaults={
                    "course_title_snapshot": course_py.title,
                    "original_price_snapshot": course_py.price,
                    "unit_price_snapshot": Decimal("399000"),
                },
            )

            # 8. Referral code & Active GiftCode for live demo
            ref_code = get_or_create_referral_code(student)

            gift_order, _ = Order.objects.update_or_create(
                order_code="LHDEMO20270105",
                defaults={
                    "user": student,
                    "status": Order.Status.PAID,
                    "subtotal_amount": Decimal("450000"),
                    "total_amount": Decimal("450000"),
                    "paid_at": now - timedelta(hours=2),
                },
            )
            OrderItem.objects.get_or_create(
                order=gift_order,
                course=course_ui,
                defaults={
                    "course_title_snapshot": course_ui.title,
                    "original_price_snapshot": course_ui.price,
                    "unit_price_snapshot": course_ui.price,
                },
            )
            gift, _ = GiftCode.objects.update_or_create(
                code="GIFTDEMO2027",
                defaults={
                    "order": gift_order,
                    "course": course_ui,
                    "purchaser": student,
                    "recipient_email": friend.email,
                    "status": GiftCode.Status.ACTIVE,
                    "note": "Tặng bạn khóa Figma UI/UX để học cùng nhau!",
                    "email_sent_at": now - timedelta(hours=2),
                },
            )

        self.stdout.write(self.style.SUCCESS("=== ĐÃ TẠO DỮ LIỆU DEMO ORDERS & PAYMENTS THÀNH CÔNG ==="))
        self.stdout.write(f"- Admin:      admin.demo@learnhub.vn / {demo_password}")
        self.stdout.write(f"- Học viên:   sv.demo@hcmus.edu.vn / {demo_password} (Ví: {wallet.balance} VND)")
        self.stdout.write(f"- Bạn bè:     banbe.demo@gmail.com / {demo_password}")
        self.stdout.write(f"- Voucher:    LEARNHUB20 (hợp lệ) | HETLUOT (đã hết lượt)")
        self.stdout.write(f"- Đơn mẫu:    LHDEMO20270101 (PAID/PDF) | LHDEMO20270102 (REFUNDED) | LHDEMO20270103 (Cần đối soát) | LHDEMO20270104 (PENDING/QR)")
        self.stdout.write(f"- Mã Referral của sv.demo: {ref_code.code}")
        self.stdout.write(f"- Mã GiftCode đang chờ kích hoạt: {gift.code}")
