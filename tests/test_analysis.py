from app import create_app
from services.analysis_service import analyze_image

app = create_app()

with app.app_context():
    analyze_image(1)

print("Analysis completed.")