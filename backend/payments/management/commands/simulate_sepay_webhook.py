import secrets

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from payments.services.webhook_service import process_sepay_webhook


class Command(BaseCommand):
    help = "Giả lập webhook SePay cho môi trường local/demo (chỉ bật khi DEBUG=True)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--code",
            required=True,
            help="Mã đơn hàng (LH...) hoặc mã nạp ví (NAP...) hoặc nội dung bất kỳ để test đối soát.",
        )
        parser.add_argument(
            "--amount",
            required=True,
            type=int,
            help="Số tiền chuyển khoản (VND).",
        )
        parser.add_argument(
            "--tx-id",
            default="",
            help="Mã giao dịch SePay giả lập (bỏ trống sẽ tự sinh ngẫu nhiên).",
        )
        parser.add_argument(
            "--gateway",
            default="SimulatedBank",
            help="Tên ngân hàng giả lập.",
        )

    def handle(self, *args, **options):
        if not settings.DEBUG:
            raise CommandError("Giả lập webhook SePay bị vô hiệu hóa khi DEBUG=False.")

        tx_id = options["tx_id"].strip() or f"SIM-{secrets.token_hex(6).upper()}"
        code = options["code"].strip()
        amount = options["amount"]

        payload = {
            "id": tx_id,
            "gateway": options["gateway"],
            "transactionDate": timezone.localtime().strftime("%Y-%m-%d %H:%M:%S"),
            "accountNumber": getattr(settings, "SEPAY_ACCOUNT_NUMBER", "0000000000"),
            "code": code,
            "content": f"{code} chuyen khoan gia lap",
            "transferType": "in",
            "description": f"Simulated transfer {code}",
            "transferAmount": amount,
            "referenceCode": f"SIMREF{secrets.token_hex(4).upper()}",
        }

        try:
            result = process_sepay_webhook(payload)
        except ValidationError as exc:
            raise CommandError(f"Webhook giả lập thất bại: {exc}") from exc

        self.stdout.write(
            self.style.SUCCESS(
                f"Đã xử lý webhook giả lập (tx_id={tx_id}): status={result.get('status')}"
            )
        )
