from django.core.exceptions import ValidationError
from PIL import Image, UnidentifiedImageError

MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5 MB

ALLOWED_FORMATS = ['JPEG', 'PNG']


def validate_inspection_image(image):
    # Check file size
    if image.size > MAX_IMAGE_SIZE:
        raise ValidationError("Image size must not exceed 5 MB.")

    # Check actual image format
    try:
        image.seek(0)
        with Image.open(image) as img:
            if img.format not in ALLOWED_FORMATS:
                raise ValidationError("Only JPG, JPEG and PNG images are allowed.")

            img.verify()

        image.seek(0)

    except (UnidentifiedImageError, OSError):
        raise ValidationError("Invalid or corrupted image file.")