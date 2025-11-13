from typing import List, Optional
from bson import ObjectId
from app.domain.entities import Movie, MovieCreate, MovieUpdate
from app.infrastructure.database import Database
from datetime import datetime


class MovieRepository:
    def __init__(self):
        self.collection = Database.get_collection("movies")

    async def create(self, movie: MovieCreate) -> Movie:
        movie_dict = movie.model_dump()
        movie_dict["created_at"] = datetime.utcnow()
        movie_dict["updated_at"] = datetime.utcnow()

        result = await self.collection.insert_one(movie_dict)
        movie_dict["_id"] = str(result.inserted_id)
        return Movie(**movie_dict)

    async def get_by_id(self, movie_id: str) -> Optional[Movie]:
        movie_data = await self.collection.find_one({"_id": ObjectId(movie_id)})
        if movie_data:
            movie_data["_id"] = str(movie_data["_id"])
            return Movie(**movie_data)
        return None

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[Movie]:
        movies = []
        cursor = self.collection.find().skip(skip).limit(limit)
        async for movie_data in cursor:
            movie_data["_id"] = str(movie_data["_id"])
            movies.append(Movie(**movie_data))
        return movies

    async def update(self, movie_id: str, movie_update: MovieUpdate) -> Optional[Movie]:
        update_data = {k: v for k, v in movie_update.model_dump().items() if v is not None}

        if not update_data:
            return await self.get_by_id(movie_id)

        update_data["updated_at"] = datetime.utcnow()

        result = await self.collection.update_one(
            {"_id": ObjectId(movie_id)},
            {"$set": update_data}
        )

        if result.modified_count:
            return await self.get_by_id(movie_id)
        return None

    async def delete(self, movie_id: str) -> bool:
        result = await self.collection.delete_one({"_id": ObjectId(movie_id)})
        return result.deleted_count > 0