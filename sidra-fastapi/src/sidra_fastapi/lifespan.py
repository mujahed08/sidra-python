from contextlib import asynccontextmanager
from fastapi import FastAPI
from sidra_logging import get_logger
from sidra_fastapi.optional.postgres import init_db_pool, close_db_pool

log = get_logger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for FastAPI application.
    This is used to manage startup and shutdown events.
    """
    # Perform startup actions here
    log.info("Starting sidra-fastapi application...")
    await init_db_pool()
    yield  # This will pause the context manager until the app is shut down
    # Perform shutdown actions here
    # For example, closing database connections or cleaning up resources
    await close_db_pool()
    log.info("sidra-fastapi application shutdown completes...")
    