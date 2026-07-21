from flask import Blueprint

from database.models import Image

status_bp = Blueprint("status", __name__)


@status_bp.route("/status/<processing_id>", methods=["GET"])
def get_status(processing_id):

    image = Image.query.filter_by(
        image_uuid=processing_id
    ).first()

    if image is None:
        return {
            "success": False,
            "message": "Processing ID not found."
        }, 404

    return {
        "success": True,
        "processing_id": image.image_uuid,
        "status": image.status
    }, 200