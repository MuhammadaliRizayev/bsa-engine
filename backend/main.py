import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from backend.api.routes import router

app = FastAPI()

app.include_router(router)

app.mount("/", StaticFiles(directory="static", html=True), name="static")