#  Intelligent Media Processing Pipeline

A Flask-based Intelligent Media Processing Pipeline that processes uploaded images asynchronously and performs multiple image analysis tasks including blur detection, brightness analysis, OCR text extraction, duplicate image detection, and vehicle number extraction. The application stores all processing results in PostgreSQL and exposes REST APIs for upload, status tracking, and result retrieval.

---

##  Features

-  Upload images using REST API
-  Background image processing
-  Blur detection using OpenCV
-  Brightness analysis
-  OCR text extraction using EasyOCR
-  Duplicate image detection using ImageHash
-  Vehicle number extraction using Regex
-  PostgreSQL database integration
-  RESTful APIs
-  Docker support
-  Environment variable configuration using `.env`

---

##  Tech Stack

### Backend
- Python 3.12
- Flask
- SQLAlchemy

### Database
- PostgreSQL

### Image Processing
- OpenCV
- EasyOCR
- Pillow
- ImageHash
- NumPy

### Other Libraries
- Flask-SQLAlchemy
- python-dotenv
- psycopg2-binary

---

##  Project Structure

```text
intelligent-media-pipeline/
│
├── routes/
│   ├── upload.py
│   ├── status.py
│   └── result.py
│
├── services/
│   ├── upload_service.py
│   ├── analysis_service.py
│   ├── blur_detector.py
│   ├── brightness_detector.py
│   ├── ocr_service.py
│   ├── duplicate_detector.py
│   ├── plate_validator.py
│   └── queue.py
│
├── uploads/
├── database/
├── tests/
│
├── app.py
├── config.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
└── .env
```

---

##  Installation

### Clone the repository

```bash
git clone <repository-url>
cd intelligent-media-pipeline
```

### Create virtual environment

```bash
python -m venv venv
```

### Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

##  Configure Environment

Create a `.env` file.

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=media_pipeline
DB_USER=postgres
DB_PASSWORD=your_password

SECRET_KEY=your_secret_key

UPLOAD_FOLDER=uploads
```

---

##  Run the Application

```bash
python app.py
```

The server will start on

```
http://127.0.0.1:5000
```

---

#  API Endpoints

## Upload Image

**POST**

```
/api/upload
```

Response

```json
{
  "success": true,
  "processing_id": "...",
  "status": "pending"
}
```

---

## Check Status

**GET**

```
/api/status/<processing_id>
```

Response

```json
{
  "success": true,
  "status": "completed"
}
```

---

## Get Analysis Result

**GET**

```
/api/results/<processing_id>
```

Response

```json
{
  "success": true,
  "filename": "carplate.jpg",
  "blur_score": 2261.54,
  "brightness_score": 136.38,
  "ocr_text": "MH01AV8866",
  "is_duplicate": false,
  "vehicle_number": "MH01AV8866",
  "processing_time": 2.43
}
```

---

#  Database

## images

Stores

- Image UUID
- Filename
- Filepath
- Upload Status
- Upload Time

## analysis_results

Stores

- Blur Score
- Brightness Score
- OCR Text
- Duplicate Status
- Vehicle Number
- Processing Time

---

##  Docker

Build

```bash
docker-compose build
```

Run

```bash
docker-compose up
```

---

##  Future Improvements

- YOLO-based number plate detection
- Better OCR preprocessing
- Redis + Celery background workers
- JWT Authentication
- Swagger API documentation
- Cloud deployment (AWS/Azure)

---

##  Author

**G. Rajasekhar Reddy**

Computer Science & Engineering (Data Science)

---

##  License

This project is developed for educational and learning purposes.