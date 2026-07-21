import re


def extract_vehicle_number(ocr_text):
    if not ocr_text:
        return None

    # Normalize OCR output
    text = ocr_text.upper()

    # Common OCR corrections
    text = text.replace(" ", "")
    text = text.replace("-", "")
    text = text.replace("O", "0")  # Letter O -> Zero
    text = text.replace("I", "1")  # Letter I -> One

    pattern = r"[A-Z]{2}[0-9]{2}[A-Z]{1,3}[0-9]{4}"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return None