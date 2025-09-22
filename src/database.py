from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Default file-based SQLite URL (used when running the app normally).
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Session factory bound to the engine. Tests will override the dependency
# and provide a TestingSessionLocal bound to a different engine when needed.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
