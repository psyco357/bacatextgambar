from fastapi import FastAPI

from app.database.connection import Base, engine
from app.routes.auth_route import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)