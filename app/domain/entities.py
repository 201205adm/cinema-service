from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class Genre(str, Enum):
    DRAMA = "Drama"
    ACTION = "Action"
    COMEDY = "Comedy"
    HORROR = "Horror"
    SCIFI = "Sci-Fi"
    ROMANCE = "Romance"
    THRILLER = "Thriller"

class Movie(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    title: str
    description: str
    year: int
    genre: Genre
    duration: int  # in minutes
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "title": "The Shawshank Redemption",
                "description": "Two imprisoned men bond over years",
                "year": 1994,
                "genre": "Drama",
                "duration": 142
            }
        }

class MovieCreate(BaseModel):
    title: str
    description: str
    year: int
    genre: Genre
    duration: int

class MovieUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    year: Optional[int] = None
    genre: Optional[Genre] = None
    duration: Optional[int] = None