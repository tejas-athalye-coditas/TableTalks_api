from sqlalchemy.orm import declarative_base, sessionmaker
from app.restaurant_review_system.config.config import settings
from sqlalchemy import create_engine

engine = create_engine(
    f"postgresql://{settings.DB_USER}:{settings.DB_PASS}@{settings.DB_HOST}/{settings.DB_NAME}"
)

Base = declarative_base()

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
