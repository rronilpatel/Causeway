from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import get_settings

settings = get_settings()

engine = create_engine(settings.DATABASE_URL, echo=settings.DEBUG)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


def init_db():
    from sqlalchemy import text
    from app.models.orm import Base
    Base.metadata.create_all(bind=engine)
    with engine.connect() as conn:
        conn.execute(text("ALTER TABLE projects ADD COLUMN IF NOT EXISTS gatekeeper_audit TEXT;"))
        conn.execute(text("ALTER TABLE projects ADD COLUMN IF NOT EXISTS gatekeeper_passed BOOLEAN DEFAULT FALSE;"))
        conn.commit()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
