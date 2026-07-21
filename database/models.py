import uuid
from datetime import datetime

from database.db import db


class Image(db.Model):
    """Stores uploaded image metadata."""

    __tablename__ = "images"

    id = db.Column(db.Integer, primary_key=True)

    image_uuid = db.Column(
        db.String(36),
        unique=True,
        nullable=False,
        default=lambda: str(uuid.uuid4())
    )

    filename = db.Column(
        db.String(255),
        nullable=False
    )

    filepath = db.Column(
        db.Text,
        nullable=False
    )

    file_size = db.Column(
        db.Integer,
        nullable=True
    )

    content_type = db.Column(
        db.String(100),
        nullable=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="pending"
    )

    uploaded_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # One-to-One Relationship with AnalysisResult
    analysis = db.relationship(
        "AnalysisResult",
        back_populates="image",
        uselist=False,
        cascade="all, delete-orphan"
    )


class AnalysisResult(db.Model):
    """Stores analysis results for uploaded images."""

    __tablename__ = "analysis_results"

    id = db.Column(db.Integer, primary_key=True)

    image_id = db.Column(
        db.Integer,
        db.ForeignKey("images.id"),
        nullable=False,
        unique=True
    )

    blur_score = db.Column(
        db.Float,
        nullable=True
    )

    brightness_score = db.Column(
        db.Float,
        nullable=True
    )

    is_duplicate = db.Column(
        db.Boolean,
        default=False
    )

    ocr_text = db.Column(
        db.Text,
        nullable=True
    )

    vehicle_number = db.Column(
        db.String(20),
        nullable=True
    )

    processing_time = db.Column(
        db.Float,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    # Relationship back to Image
    image = db.relationship(
        "Image",
        back_populates="analysis"
    )