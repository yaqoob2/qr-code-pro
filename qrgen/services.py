import qrcode
from PIL import Image
from io import BytesIO
from django.core.files.base import ContentFile
import os

class QRService:
    @staticmethod
    def embed_logo(qr_img, logo_file, scale=0.20):
        """
        Expert method to embed a logo into the center of a QR code.
        - qr_img: PIL Image of the QR code
        - logo_file: Uploaded file or path to logo
        - scale: Percentage of the QR size (0.15 to 0.25 recommended)
        """
        qr_img = qr_img.convert("RGBA")
        logo = Image.open(logo_file).convert("RGBA")

        # Calculate dimensions
        qr_width, qr_height = qr_img.size
        logo_max_size = int(qr_width * scale)
        
        # Resize logo proportionally
        logo.thumbnail((logo_max_size, logo_max_size), Image.Resampling.LANCZOS)
        
        # Center position
        logo_width, logo_height = logo.size
        offset = ((qr_width - logo_width) // 2, (qr_height - logo_height) // 2)

        # Create a combined image (mask handles transparency)
        combined = Image.new("RGBA", qr_img.size, (0, 0, 0, 0))
        combined.paste(qr_img, (0, 0))
        combined.paste(logo, offset, mask=logo)
        
        return combined.convert("RGB")

    @staticmethod
    def generate_qr(data, qr_color="#000000", bg_color="#FFFFFF", box_size=10, border=4, error_correction='M', logo=None):
        """
        Generates a customized QR code.
        Returns: (PIL Image object, image_bytes)
        """
        correction_map = {
            'L': qrcode.constants.ERROR_CORRECT_L,
            'M': qrcode.constants.ERROR_CORRECT_M,
            'Q': qrcode.constants.ERROR_CORRECT_Q,
            'H': qrcode.constants.ERROR_CORRECT_H,
        }

        # If a logo is provided, force High error correction to ensure scannability
        if logo and error_correction in ['L', 'M']:
            error_correction = 'H'

        qr = qrcode.QRCode(
            version=None,
            error_correction=correction_map.get(error_correction.upper(), qrcode.constants.ERROR_CORRECT_M),
            box_size=box_size,
            border=border,
        )
        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(fill_color=qr_color, back_color=bg_color).convert('RGB')

        if logo:
            img = QRService.embed_logo(img, logo)

        buffer = BytesIO()
        img.save(buffer, format='PNG')
        return img, buffer.getvalue()
