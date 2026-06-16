from fastapi import FastAPI

from app.database import Base, engine
from app.routers import items, cats, users, auth
from app.auth import auth as auth_config
# import app.models

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(items.router)
app.include_router(cats.router)

auth_config.handle_errors(app)