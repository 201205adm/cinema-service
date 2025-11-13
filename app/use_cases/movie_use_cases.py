from typing import List, Optional
from app.domain.entities import Movie, MovieCreate, MovieUpdate
from app.infrastructure.repositories import MovieRepository


class MovieUseCases:
    def __init__(self, repository: MovieRepository):
        self.repository = repository

    async def create_movie(self, movie: MovieCreate) -> Movie:
        return await self.repository.create(movie)

    async def get_movie(self, movie_id: str) -> Optional[Movie]:
        return await self.repository.get_by_id(movie_id)

    async def list_movies(self, skip: int = 0, limit: int = 100) -> List[Movie]:
        return await self.repository.get_all(skip, limit)

    async def update_movie(self, movie_id: str, movie_update: MovieUpdate) -> Optional[Movie]:
        return await self.repository.update(movie_id, movie_update)

    async def delete_movie(self, movie_id: str) -> bool:
        return await self.repository.delete(movie_id)