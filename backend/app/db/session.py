import certifi
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from backend.app.core.config import settings


class Base(DeclarativeBase):
    pass


# TLS is only switched on for hosted databases (set MYSQL_SSL=true there).
_connect_args = {"ssl": {"ca": certifi.where()}} if settings.MYSQL_SSL else {}

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    pool_recycle=3600,
    connect_args=_connect_args,
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()