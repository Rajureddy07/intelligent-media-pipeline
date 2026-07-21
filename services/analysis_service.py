import time

from database.db import db
from database.models import Image, AnalysisResult
from services.image_processor import process_image
from services.duplicate_detector import is_duplicate_image
from services.plate_validator import extract_vehicle_number


def analyze_image(app, image_id):

    with app.app_context():

        start_time = time.time()

        image = Image.query.get(image_id)

        if image is None:
            return

        image.status = "processing"
        db.session.commit()

        result = process_image(image.filepath)
        duplicate = is_duplicate_image(image.filepath, image.id)
        vehicle_number = extract_vehicle_number(result["ocr_text"])
        processing_time = round(time.time() - start_time, 2)

        analysis = AnalysisResult(
            image_id=image.id,
            blur_score=result["blur_score"],
            brightness_score=result["brightness_score"],
            is_duplicate=duplicate,
            ocr_text=result["ocr_text"],
            vehicle_number=vehicle_number,
            processing_time=processing_time
        )

        db.session.add(analysis)

        image.status = "completed"

        db.session.commit()