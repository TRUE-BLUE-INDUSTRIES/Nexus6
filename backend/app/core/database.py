from sqlalchemy.orm import Session
from app.db.database import SessionLocal, engine
from app.models.node import Base

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
