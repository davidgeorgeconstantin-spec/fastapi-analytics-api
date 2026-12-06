from fastapi import FastAPI

from app.routers import api

app = FastAPI(title="Analytics API", version="1.1.0")
app.include_router(api.router)
