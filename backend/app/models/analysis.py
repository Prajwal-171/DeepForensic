from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float, Boolean
from backend.app.core.database import Base

class ImageAnalysisResult(Base):
    __tablename__ = "image_analysis_results"

    id = Column(Integer, primary_key=True, index=True)
    evidence_id = Column(Integer, ForeignKey("evidence.id", ondelete="CASCADE"), nullable=False)
    dl_score = Column(Float, default=0.0)
    fft_score = Column(Float, default=0.0)
    stat_score = Column(Float, default=0.0)
    combined_score = Column(Float, nullable=False)
    is_ai = Column(Boolean, nullable=False)
    verdict = Column(String(100), nullable=False)
    confidence = Column(Float, nullable=False)
    indicators_json = Column(Text, nullable=True)
    ela_path = Column(String(500), nullable=True)
    fft_path = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class VideoAnalysisResult(Base):
    __tablename__ = "video_analysis_results"

    id = Column(Integer, primary_key=True, index=True)
    evidence_id = Column(Integer, ForeignKey("evidence.id", ondelete="CASCADE"), nullable=False)
    total_frames = Column(Integer, default=0)
    analyzed_frames = Column(Integer, default=0)
    suspicious_frames_count = Column(Integer, default=0)
    avg_score = Column(Float, default=0.0)
    verdict = Column(String(100), nullable=False)
    is_ai = Column(Boolean, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class ExtractedFrame(Base):
    __tablename__ = "extracted_frames"

    id = Column(Integer, primary_key=True, index=True)
    evidence_id = Column(Integer, ForeignKey("evidence.id", ondelete="CASCADE"), nullable=False)
    frame_number = Column(Integer, nullable=False)
    timestamp_sec = Column(Float, nullable=False)
    image_path = Column(String(500), nullable=False)
    score = Column(Float, default=0.0)
    is_suspicious = Column(Boolean, default=False)
    verdict = Column(String(100), nullable=True)
