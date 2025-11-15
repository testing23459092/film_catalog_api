from sqlalchemy.orm import Session
from app import models, schemas


# CREATE
def create_review(db: Session, review: schemas.ReviewCreate):
    db_review = models.Review(
        rating=review.rating,
        comment=review.comment,
        user_id=review.user_id,
        movie_id=review.movie_id
    )
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


# READ ALL
def get_reviews(db: Session):
    return db.query(models.Review).all()


# READ ONE
def get_review(db: Session, review_id: int):
    return db.query(models.Review).filter(models.Review.id == review_id).first()


# UPDATE
def update_review(db: Session, review_id: int, review: schemas.ReviewCreate):
    db_review = get_review(db, review_id)
    if db_review is None:
        return None

    db_review.rating = review.rating
    db_review.comment = review.comment
    db_review.user_id = review.user_id
    db_review.movie_id = review.movie_id

    db.commit()
    db.refresh(db_review)
    return db_review


# DELETE
def delete_review(db: Session, review_id: int):
    db_review = get_review(db, review_id)
    if db_review is None:
        return None

    db.delete(db_review)
    db.commit()
    return db_review
