from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, Body
from pydantic import BaseModel
from typing import List
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import lecture_model
from ..schemas import LectureResponse, YoutubeRequest
from ..services import speech_to_text, ai_generator, video_processor
import os
import shutil
import json as json_module

router = APIRouter()

# Helper to process audio chain
def process_audio_chain(db: Session, audio_path: str, title: str, user_id: int = 1):
    # 1. Transcribe
    try:
        print(f"Transcribing: {audio_path}")
        transcript = speech_to_text.transcribe_audio(audio_path)
    except Exception as e:
        print(f"Transcription failed: {e}")
        # Build a robust fallback or error
        raise HTTPException(status_code=500, detail=f"Transcription failed: {str(e)}")

    # 2. Generate AI content
    try:
        print("Generating Summary...")
        summary = ai_generator.generate_summary(transcript)
    except Exception as e:
        summary = "Summary generation failed."
    
    try:
        print("Extracting Key Points...")
        key_points = ai_generator.generate_key_points(transcript)
    except Exception as e:
        key_points = []
        print(f"Key points extraction failed: {e}")
    
    # Flashcards and Quiz are now lazy-loaded on demand
    flashcards = None
    quiz = None

    # 3. Save to Database
    lecture = lecture_model.Lecture(
        user_id=user_id,
        title=title,
        audio_path=audio_path,
        transcript=transcript,
        summary=summary,
        key_points=key_points, # Save as Python list, let SQLAlchemy handle JSON serialization
        flashcards=None,
        quiz=None,
    )
    db.add(lecture)
    db.commit()
    db.refresh(lecture)

    # 4. Return response with datetime converted to string
    return LectureResponse(
        id=lecture.id,
        user_id=lecture.user_id,
        title=lecture.title,
        audio_path=lecture.audio_path,
        transcript=lecture.transcript,
        summary=lecture.summary,
        key_points=key_points,
        flashcards=flashcards,
        quiz=quiz,
        created_at=lecture.created_at.isoformat() if lecture.created_at else None
    )

@router.post("/process-youtube", response_model=LectureResponse)
async def process_youtube(request: YoutubeRequest, db: Session = Depends(get_db)):
    try:
        # Download Audio
        audio_path = video_processor.download_youtube_audio(request.url)
        # Use simple title for now
        title = f"YouTube Lecture - {request.url[-11:]}"
        
        return process_audio_chain(db, audio_path, title)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/upload", response_model=LectureResponse)
async def upload_lecture(file: UploadFile = File(...), db: Session = Depends(get_db)):
    try:
        # Create uploads directory with absolute path
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        upload_dir = os.path.join(base_dir, "uploads")
        os.makedirs(upload_dir, exist_ok=True)
        
        # Generate unique filename
        import uuid
        file_extension = os.path.splitext(file.filename)[1].lower()
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = os.path.join(upload_dir, unique_filename)
        
        print(f"📁 Saving file to: {file_path}")
        
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        print(f"✅ File saved successfully")
        
        # Check if it's a video file
        video_extensions = ('.mp4', '.mkv', '.mov', '.avi', '.webm')
        audio_extensions = ('.mp3', '.wav', '.m4a', '.aac', '.ogg', '.flac')
        
        if file_extension in video_extensions:
            # Video file - needs FFmpeg for conversion
            print("🎥 Video detected, attempting audio extraction...")
            try:
                audio_path = video_processor.extract_audio_from_video(file_path)
            except Exception as e:
                error_msg = str(e)
                if "FFmpeg" in error_msg:
                    # Clear user-friendly error
                    raise HTTPException(
                        status_code=400, 
                        detail="Video files require FFmpeg. Please upload an audio file (MP3, WAV, M4A) or install FFmpeg."
                    )
                raise HTTPException(status_code=500, detail=f"Video processing failed: {error_msg}")
        elif file_extension in audio_extensions:
            # Audio file - works without FFmpeg!
            print("🎵 Audio file detected - no conversion needed")
            audio_path = file_path
        else:
            # Unknown format
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file type: {file_extension}. Please upload MP3, WAV, M4A, or video files."
            )
        
        print(f"🎙️ Processing audio file: {audio_path}")
        return process_audio_chain(db, audio_path, file.filename)
        
    except HTTPException:
        raise  # Re-raise HTTP exceptions as-is
    except Exception as e:
        print(f"❌ Upload error: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history", response_model=List[LectureResponse])
def get_history(db: Session = Depends(get_db)):
    return db.query(lecture_model.Lecture).order_by(lecture_model.Lecture.created_at.desc()).all()

@router.get("/{lecture_id}", response_model=LectureResponse)
def get_lecture(lecture_id: int, db: Session = Depends(get_db)):
    lecture = db.query(lecture_model.Lecture).filter(lecture_model.Lecture.id == lecture_id).first()
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    return lecture



@router.delete("/{lecture_id}")
def delete_lecture(lecture_id: int, db: Session = Depends(get_db)):
    lecture = db.query(lecture_model.Lecture).filter(lecture_model.Lecture.id == lecture_id).first()
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    try:
        db.delete(lecture)
        db.commit()
        return {"message": "Lecture deleted successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to delete lecture: {str(e)}")

class LectureUpdate(BaseModel):
    title: str

@router.patch("/{lecture_id}", response_model=LectureResponse)
def update_lecture(lecture_id: int, lecture_update: LectureUpdate, db: Session = Depends(get_db)):
    lecture = db.query(lecture_model.Lecture).filter(lecture_model.Lecture.id == lecture_id).first()
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    try:
        lecture.title = lecture_update.title
        db.commit()
        db.refresh(lecture)
        
        # Manually construct response to handle validation logic if needed, or let Pydantic handle it
        return LectureResponse(
            id=lecture.id,
            user_id=lecture.user_id,
            title=lecture.title,
            audio_path=lecture.audio_path,
            transcript=lecture.transcript,
            summary=lecture.summary,
            key_points=lecture.key_points,
            flashcards=lecture.flashcards,
            quiz=lecture.quiz,
            created_at=lecture.created_at.isoformat() if lecture.created_at else None
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to update lecture: {str(e)}")
