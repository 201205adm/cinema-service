from fastapi import APIRouter, HTTPException, status
from typing import List
from app.domain.entities import Movie, MovieCreate, MovieUpdate
from app.use_cases.movie_use_cases import MovieUseCases
from app.infrastructure.repositories import MovieRepository

router = APIRouter(prefix="/api/v1/movies", tags=["movies"])

def get_use_cases():
    repository = MovieRepository()
    return MovieUseCases(repository)

@router.post("/", response_model=Movie, status_code=status.HTTP_201_CREATED)
async def create_movie(movie: MovieCreate):
    """Create a new movie"""
    use_cases = get_use_cases()
    return await use_cases.create_movie(movie)

@router.get("/", response_model=List[Movie])
async def list_movies(skip: int = 0, limit: int = 100):
    """Get all movies with pagination"""
    use_cases = get_use_cases()
    return await use_cases.list_movies(skip, limit)

@router.get("/{movie_id}", response_model=Movie)
async def get_movie(movie_id: str):
    """Get a specific movie by ID"""
    use_cases = get_use_cases()
    movie = await use_cases.get_movie(movie_id)
    if not movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Movie with id {movie_id} not found"
        )
    return movie

@router.put("/{movie_id}", response_model=Movie)
async def update_movie(movie_id: str, movie_update: MovieUpdate):
    """Update a movie"""
    use_cases = get_use_cases()
    movie = await use_cases.update_movie(movie_id, movie_update)
    if not movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Movie with id {movie_id} not found"
        )
    return movie

@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_movie(movie_id: str):
    """Delete a movie"""
    use_cases = get_use_cases()
    deleted = await use_cases.delete_movie(movie_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Movie with id {movie_id} not found"
        )