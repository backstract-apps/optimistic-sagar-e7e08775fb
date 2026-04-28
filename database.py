

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8b027e28e09a4fc3b8c119e61b087d89-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1NzQxNTUsInAiOnsicm9hIjp7Im5zIjpbImY4MWVjY2NlLThkYjEtNGI3OC1iZGJiLWU4MTM0MjQzZjY5OSJdfSwicnciOnsibnMiOlsiZjgxZWNjY2UtOGRiMS00Yjc4LWJkYmItZTgxMzQyNDNmNjk5Il19fSwicmlkIjoiYTk1NzEzODAtMWQ5NC00YjYyLWJlYWMtMDNlZGRkMDQ5YTU3In0.Xj6BfY28-Gktv2kdJW6p8y9tWuq9hdj3KlB38M6FZP79gpbyNeN_hdYaRgapcZbKGTxRWe4F1aQAt40i35iBCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

