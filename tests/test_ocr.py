from services.ocr_service import extract_text

image_path = r"C:\Users\Admin\OneDrive\Pictures\Screenshots 1\ocr_test.png"

text = extract_text(image_path)

print("=" * 40)
print("Extracted Text:")
print("=" * 40)

if text:
    print(text)
else:
    print("No text detected.")






