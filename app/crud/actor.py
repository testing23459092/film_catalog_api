from sqlalchemy.orm import Session
from app import models, schemas


# CREATE
def create_actor(db: Session, actor: schemas.ActorCreate):
    db_actor = models.Actor(
        name=actor.name
    )
    db.add(db_actor)
    db.commit()
    db.refresh(db_actor)
    return db_actor


# READ ALL
def get_actors(db: Session):
    return db.query(models.Actor).all()


# READ ONE
def get_actor(db: Session, actor_id: int):
    return db.query(models.Actor).filter(models.Actor.id == actor_id).first()


# UPDATE
def update_actor(db: Session, actor_id: int, actor: schemas.ActorCreate):
    db_actor = get_actor(db, actor_id)
    if db_actor is None:
        return None

    db_actor.name = actor.name
    db.commit()
    db.refresh(db_actor)
    return db_actor


# DELETE
def delete_actor(db: Session, actor_id: int):
    db_actor = get_actor(db, actor_id)
    if db_actor is None:
        return None

    db.delete(db_actor)
    db.commit()
    return db_actor


# BUSINESS LOGIC: get all movies for actor
def get_actor_movies(db: Session, actor_id: int):
    actor = get_actor(db, actor_id)
    if actor:
        return actor.movies
    return None
