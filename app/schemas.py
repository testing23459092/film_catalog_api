from pydantic import BaseModel
from typing import List, Optional

# ---------------------------
# USER SCHEMAS
# ---------------------------
class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    id: int

    class Config:
        orm_mode = True

# Nested schema for Review
class UserNested(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True

# ---------------------------
# MOVIE SCHEMAS
# ---------------------------
class MovieBase(BaseModel):
    title: str
    release_year: int
    genre: str

class MovieCreate(MovieBase):
    pass

# Nested schema for Review
class MovieNested(BaseModel):
    id: int
    title: str

    class Config:
        orm_mode = True

# Nested schema for Actor
class ActorNested(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True

class MovieResponse(MovieBase):
    id: int
    actors: List[ActorNested] = []
    reviews: List["ReviewResponse"] = []

    class Config:
        orm_mode = True

# ---------------------------
# ACTOR SCHEMAS
# ---------------------------
class ActorBase(BaseModel):
    name: str

class ActorCreate(ActorBase):
    pass

class ActorResponse(ActorBase):
    id: int
    movies: List[MovieNested] = []

    class Config:
        orm_mode = True

# ---------------------------
# REVIEW SCHEMAS
# ---------------------------
class ReviewBase(BaseModel):
    rating: int
    comment: Optional[str] = None

class ReviewCreate(ReviewBase):
    user_id: int
    movie_id: int

class ReviewResponse(ReviewBase):
    id: int
    user: Optional[UserNested] = None
    movie: Optional[MovieNested] = None

    class Config:
        orm_mode = True

# ---------------------------
# Resolve forward references (Pydantic v2)
# ---------------------------
MovieResponse.model_rebuild()
ActorResponse.model_rebuild()
ReviewResponse.model_rebuild()
