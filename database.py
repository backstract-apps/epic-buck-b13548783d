

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a9ee826d91174689b849a6f2d1c5f779-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njc2OTAwOTQsInAiOnsicm9hIjp7Im5zIjpbIjY5YTk4NmRmLTA2YWMtNDU4MS1iOGIyLTk4MDMyMjVjNDk5ZCJdfSwicnciOnsibnMiOlsiNjlhOTg2ZGYtMDZhYy00NTgxLWI4YjItOTgwMzIyNWM0OTlkIl19fSwicmlkIjoiYjI4Y2UzNTEtOTE0NS00MGIyLWI2MzEtMDdiM2RlNmM3MjBjIn0.VpiQxVYLeJD_Q5g5fRDkiGhIrSMZmPtoSTycy8RVH3XPb7BmncYIxo8eTJlFgaxan11h6uIy81dIy0UGEuC9Bg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

