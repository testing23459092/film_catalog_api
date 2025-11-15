from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import ReviewCreate, ReviewResponse
from app.crud import review as review_crud
from app.database import get_db

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.post("/", response_model=ReviewResponse)
def create_review(review: ReviewCreate, db: Session = Depends(get_db)):
    return review_crud.create_review(db, review)


@router.get("/", response_model=list[ReviewResponse])
def get_reviews(db: Session = Depends(get_db)):
    return review_crud.get_reviews(db)


@router.get("/{review_id}", response_model=ReviewResponse)
def get_review(review_id: int, db: Session = Depends(get_db)):
    review = review_crud.get_review(db, review_id)
    if review is None:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@router.put("/{review_id}", response_model=ReviewResponse)
def update_review(review_id: int, review: ReviewCreate, db: Session = Depends(get_db)):
    updated = review_crud.update_review(db, review_id, review)
    if updated is None:
        raise HTTPException(status_code=404, detail="Review not found")
    return updated


@router.delete("/{review_id}")
def delete_review(review_id: int, db: Session = Depends(get_db)):
    deleted = review_crud.delete_review(db, review_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail="Review not found")
    return {"detail": "Review deleted"}
