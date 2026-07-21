from flask import Blueprint

from database.models import Image

result_bp = Blueprint("result", __name__)


@result_bp.route("/results/<processing_id>", methods=["GET"])
def get_result(processing_id):

    image = Image.query.filter_by(
        image_uuid=processing_id
    ).first()

    if image is None:
        return {
            "success": False,
            "message": "Processing ID not found."
        }, 404

    if image.analysis is None:
        return {
            "success": False,
            "message": "Analysis not completed yet.",
            "status": image.status
        }, 202

    analysis = image.analysis

    return {
        "success": True,
        "processing_id": image.image_uuid,
        "filename": image.filename,
        "status": image.status,
        "blur_score": analysis.blur_score,
        "brightness_score": analysis.brightness_score,
        "ocr_text": analysis.ocr_text,
        "is_duplicate": analysis.is_duplicate,
        "vehicle_number": analysis.vehicle_number,
        "processing_time": analysis.processing_time
    }, 200