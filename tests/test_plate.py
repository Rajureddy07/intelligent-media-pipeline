from services.plate_validator import extract_vehicle_number

tests = [
    "KA01AB1234",
    "KA 01 AB 1234",
    "AP39CD5678",
    "MH12 DE 4567",
    "No vehicle number here"
]

for t in tests:
    print(t, "->", extract_vehicle_number(t))