from services.blur_detector import detect_blur
from services.brightness_detector import detect_brightness
from services.ocr_service import extract_text


def process_image(image_path):
    """
    Process an uploaded image.
    """

    result = {
        "blur_score": detect_blur(image_path),
        "brightness_score": detect_brightness(image_path),
        "ocr_text": extract_text(image_path)
    }

    return result