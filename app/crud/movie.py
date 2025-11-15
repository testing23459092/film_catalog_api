from sqlalchemy.orm import Session
from app import models, schemas


# CREATE
def create_movie(db: Session, movie: schemas.MovieCreate):
    db_movie = models.Movie(
        title=movie.title,
        release_year=movie.release_year,
        genre=movie.genre
    )
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie


# READ ALL + FILTERS
def get_movies(db: Session, genre: str = None, release_year: int = None):
    query = db.query(models.Movie)

    if genre:
        query = query.filter(models.Movie.genre == genre)
    if release_year:
        query = query.filter(models.Movie.release_year == release_year)

    return query.all()


# READ ONE
def get_movie(db: Session, movie_id: int):
    return db.query(models.Movie).filter(models.Movie.id == movie_id).first()


# UPDATE
def update_movie(db: Session, movie_id: int, movie: schemas.MovieCreate):
    db_movie = get_movie(db, movie_id)
    if db_movie is None:
        return None

    db_movie.title = movie.title
    db_movie.genre = movie.genre
    db_movie.release_year = movie.release_year

    db.commit()
    db.refresh(db_movie)
    return db_movie


# DELETE
def delete_movie(db: Session, movie_id: int):
    db_movie = get_movie(db, movie_id)
    if db_movie is None:
        return None

    db.delete(db_movie)
    db.commit()
    return db_movie


# GET REVIEWS FOR MOVIE (business logic)
def get_movie_reviews(db: Session, movie_id: int):
    movie = get_movie(db, movie_id)
    if movie:
        return movie.reviews
    return None


# ASSOCIATE ACTOR WITH MOVIE
def add_actor_to_movie(db: Session, movie_id: int, actor_id: int):
    movie = get_movie(db, movie_id)
    actor = db.query(models.Actor).filter(models.Actor.id == actor_id).first()

    if movie is None or actor is None:
        return None

    movie.actors.append(actor)
    db.commit()
    db.refresh(movie)
    return movie
