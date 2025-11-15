from fastapi import FastAPI
from app.database import SessionLocal, engine
from app import models
from app.routers import user, movie, actor, review

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Film Catalog API")

app.include_router(user.router)
app.include_router(movie.router)
app.include_router(actor.router)
app.include_router(review.router)

@app.get("/")
def root():
    return {"message": "API is running"}
