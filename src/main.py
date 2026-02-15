from fastapi import FastAPI
from src.auth.routes import router as auth_router
from src.users.routes import router as users_router
from src.utils.database import init_db, close_db
import logging

app = FastAPI(title="Dummy Auth API", version="1.0.0")

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(users_router, prefix="/users", tags=["users"])


@app.on_event("startup")
async def startup():
    await init_db()


@app.on_event("shutdown")
async def shutdown():
    await close_db()


@app.get("/")
async def root():
    return {"message": "Welcome to Dummy Auth API"}
