from app import create_app
from services.duplicate_detector import is_duplicate_image

app = create_app()

with app.app_context():

    image_path = r"C:\Users\Admin\OneDrive\Desktop\test.jpg"

    print(is_duplicate_image(image_path))