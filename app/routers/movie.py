from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import MovieCreate, MovieResponse
from app.crud import movie as movie_crud
from app.database import get_db

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.post("/", response_model=MovieResponse)
def create_movie(movie: MovieCreate, db: Session = Depends(get_db)):
    return movie_crud.create_movie(db, movie)


@router.get("/", response_model=list[MovieResponse])
def get_movies(
    genre: str | None = None,
    release_year: int | None = None,
    db: Session = Depends(get_db),
):
    return movie_crud.get_movies(db, genre, release_year)


@router.get("/{movie_id}", response_model=MovieResponse)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    db_movie = movie_crud.get_movie(db, movie_id)
    if db_movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return db_movie


@router.put("/{movie_id}", response_model=MovieResponse)
def update_movie(movie_id: int, movie: MovieCreate, db: Session = Depends(get_db)):
    db_movie = movie_crud.update_movie(db, movie_id, movie)
    if db_movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return db_movie


@router.delete("/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    db_movie = movie_crud.delete_movie(db, movie_id)
    if db_movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"detail": "Movie deleted"}


# BUSINESS LOGIC — REVIEWS FOR MOVIE
@router.get("/{movie_id}/reviews")
def get_movie_reviews(movie_id: int, db: Session = Depends(get_db)):
    reviews = movie_crud.get_movie_reviews(db, movie_id)
    if reviews is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return reviews


# BUSINESS LOGIC — ADD ACTOR TO MOVIE
@router.post("/{movie_id}/actors/{actor_id}")
def add_actor_to_movie(movie_id: int, actor_id: int, db: Session = Depends(get_db)):
    result = movie_crud.add_actor_to_movie(db, movie_id, actor_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Movie or Actor not found")
    return {"detail": "Actor added to movie"}
