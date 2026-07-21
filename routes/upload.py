from flask import Blueprint, request

from services.upload_service import save_uploaded_image
from utils.helpers import allowed_file

from services.queue import run_in_background
from services.analysis_service import analyze_image
from flask import current_app

upload_bp = Blueprint("upload", __name__)


@upload_bp.route("/upload", methods=["POST"])
def upload_image():

    if "image" not in request.files:
        return {
            "success": False,
            "message": "No image file provided."
        }, 400

    file = request.files["image"]

    if file.filename == "":
        return {
            "success": False,
            "message": "No file selected."
        }, 400

    if not allowed_file(file.filename):
        return {
            "success": False,
            "message": "Invalid file type."
        }, 400

    image = save_uploaded_image(file)

    # Start analysis in the background
    run_in_background(
        analyze_image,
        current_app._get_current_object(),
        image.id
    )
    return {
        "success": True,
        "processing_id": image.image_uuid,
        "status": image.status,
        "message": "Image uploaded successfully. Processing started."
    }, 201