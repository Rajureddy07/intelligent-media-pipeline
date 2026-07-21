import cv2


def detect_blur(image_path):
    """
    Detects image blur using Laplacian variance.
    Returns a float blur score.
    """

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read image.")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    score = cv2.Laplacian(gray, cv2.CV_64F).var()

    return round(float(score), 2)