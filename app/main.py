"""FastAPI application entry point for the application"""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import api_router
from app.exceptions import register_exception_handler
from app.database.connection import MongoManager
from app.core.settings import settings

logging.basicConfig(level=logging.INFO)

IS_PRODUCTION = settings.is_production

@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Connect to MongoDB on startup; close on shutdown."""
    await MongoManager.connect()
    # pipeline_queue.start()
    yield
    # await pipeline_queue.stop()
    MongoManager.on_close()

app = FastAPI(
    title="My easy Cart Application",
    description="A e-commerce application.",
    version="1.0.0",
    lifespan=lifespan,
    docs_url=None if IS_PRODUCTION else "/docs",
    redoc_url=None if IS_PRODUCTION else "/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handler(app)
app.include_router(api_router)
