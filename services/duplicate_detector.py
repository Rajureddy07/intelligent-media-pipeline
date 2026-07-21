import imagehash
from PIL import Image as PILImage

from database.models import Image


def is_duplicate_image(image_path, current_image_id):
    current_hash = imagehash.phash(PILImage.open(image_path))

    images = Image.query.filter(Image.id != current_image_id).all()

    for image in images:
        try:
            existing_hash = imagehash.phash(PILImage.open(image.filepath))
        except Exception:
            continue

        if current_hash - existing_hash <= 5:
            return True

    return False