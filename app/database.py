from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./film_catalog.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Изискване за SQLite
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency for DB sessions used by routers
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
