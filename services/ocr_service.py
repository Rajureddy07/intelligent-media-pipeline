import easyocr


reader = easyocr.Reader(['en'], gpu=False)


def extract_text(image_path):
    """
    Extract text from an image using EasyOCR.
    """

    results = reader.readtext(image_path)

    extracted_text = " ".join([item[1] for item in results])

    return extracted_text.strip()