import os
import uuid

from werkzeug.utils import secure_filename

from config import Config
from database.db import db
from database.models import Image


def save_uploaded_image(file):
    """
    Save uploaded image and metadata.
    Returns the created Image object.
    """

    filename = secure_filename(file.filename)

    extension = filename.rsplit(".", 1)[1].lower()

    unique_filename = f"{uuid.uuid4()}.{extension}"

    upload_folder = Config.UPLOAD_FOLDER

    os.makedirs(upload_folder, exist_ok=True)

    filepath = os.path.join(upload_folder, unique_filename)

    file.save(filepath)

    image = Image(
        filename=filename,
        filepath=filepath,
        file_size=os.path.getsize(filepath),
        content_type=file.content_type,
        status="pending"
    )

    db.session.add(image)
    db.session.commit()

    db.session.refresh(image)
    return image