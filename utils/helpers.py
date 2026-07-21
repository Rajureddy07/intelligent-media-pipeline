from pathlib import Path

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}


def allowed_file(filename: str) -> bool:
    """Check whether the uploaded file has an allowed extension."""
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def create_upload_folder(folder: str) -> None:
    """Create the upload folder if it doesn't exist."""
    Path(folder).mkdir(parents=True, exist_ok=True)