from datetime import datetime
from pydantic import BaseModel, field_validator
from typing import Optional, List
import json

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class LectureBase(BaseModel):
    title: str
    description: Optional[str] = None

class LectureCreate(LectureBase):
    pass

class LectureResponse(LectureBase):
    id: int
    transcript: Optional[str] = None
    summary: Optional[str] = None
    key_points: Optional[List[str]] = None
    flashcards: Optional[List[dict]] = None
    quiz: Optional[List[dict]] = None
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

    @field_validator('key_points', 'flashcards', 'quiz', mode='before')
    @classmethod
    def parse_json_fields(cls, v):
        if isinstance(v, str):
            try:
                return json.loads(v)
            except:
                return []
        return v
    
    @field_validator('created_at', mode='before')
    @classmethod
    def parse_datetime(cls, v):
        # Handle case where it might be string, though usually it's datetime from DB
        if isinstance(v, str):
            return datetime.fromisoformat(v)
        return v

class YoutubeRequest(BaseModel):
    url: str
