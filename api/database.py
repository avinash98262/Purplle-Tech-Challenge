import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_CONN_STR = os.getenv("DATABASE_URL", "postgresql://store_admin:admin_password@localhost:5432/store_intelligence")
engine = create_engine(DB_CONN_STR)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()