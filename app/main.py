from fastapi import FastAPI
from app.database import Base, engine
from app.routers import items, cats, users, auth

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI + PostgreSQL",
    description="A template for FastAPI with PostgreSQL",
    version="1.0.0"
)

# Include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(items.router)
app.include_router(cats.router)
