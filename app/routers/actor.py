from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import ActorCreate, ActorResponse
from app.crud import actor as actor_crud
from app.database import get_db

router = APIRouter(prefix="/actors", tags=["Actors"])


@router.post("/", response_model=ActorResponse)
def create_actor(actor: ActorCreate, db: Session = Depends(get_db)):
    return actor_crud.create_actor(db, actor)


@router.get("/", response_model=list[ActorResponse])
def get_actors(db: Session = Depends(get_db)):
    return actor_crud.get_actors(db)


@router.get("/{actor_id}", response_model=ActorResponse)
def get_actor(actor_id: int, db: Session = Depends(get_db)):
    db_actor = actor_crud.get_actor(db, actor_id)
    if db_actor is None:
        raise HTTPException(status_code=404, detail="Actor not found")
    return db_actor


@router.put("/{actor_id}", response_model=ActorResponse)
def update_actor(actor_id: int, actor: ActorCreate, db: Session = Depends(get_db)):
    db_actor = actor_crud.update_actor(db, actor_id, actor)
    if db_actor is None:
        raise HTTPException(status_code=404, detail="Actor not found")
    return db_actor


@router.delete("/{actor_id}")
def delete_actor(actor_id: int, db: Session = Depends(get_db)):
    db_actor = actor_crud.delete_actor(db, actor_id)
    if db_actor is None:
        raise HTTPException(status_code=404, detail="Actor not found")
    return {"detail": "Actor deleted"}


# BUSINESS LOGIC: MOVIES OF ACTOR
@router.get("/{actor_id}/movies")
def get_actor_movies(actor_id: int, db: Session = Depends(get_db)):
    movies = actor_crud.get_actor_movies(db, actor_id)
    if movies is None:
        raise HTTPException(status_code=404, detail="Actor not found")
    return movies
