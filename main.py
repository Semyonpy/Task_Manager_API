from fastapi import FastAPI
from router import router
from repo import engine
from models import Base

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router)