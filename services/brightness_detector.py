import cv2
import numpy as np


def detect_brightness(image_path):
    """
    Calculates average image brightness.
    """

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read image.")

    hsv = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2HSV
    )

    brightness = np.mean(hsv[:, :, 2])

    return round(float(brightness), 2)