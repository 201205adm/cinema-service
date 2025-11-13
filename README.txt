# Cinema Management Microservice

A FastAPI-based CRUD microservice for managing movies, built with Clean Architecture principles.

## Features
- Clean Architecture with separated layers (Domain, Use Cases, Infrastructure, Interface)
- RESTful API with FastAPI
- MongoDB Atlas integration
- Docker containerization
- Deployed on Render

## API Endpoints

### Movies
- `POST /api/v1/movies` - Create a new movie
- `GET /api/v1/movies` - List all movies (with pagination)
- `GET /api/v1/movies/{id}` - Get a specific movie
- `PUT /api/v1/movies/{id}` - Update a movie
- `DELETE /api/v1/movies/{id}` - Delete a movie

### Health Checks
- `GET /health` - Basic health check
- `GET /health/db` - Database connectivity check

## Project Structure
```
cinema-service/
├── app/
│   ├── domain/          # Business entities
│   ├── use_cases/       # Business logic
│   ├── infrastructure/  # Database & repositories
│   ├── interfaces/      # API routes
│   └── main.py         # FastAPI application
├── Dockerfile
├── requirements.txt
└── README.md
```