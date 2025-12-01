from sidra_logging import get_logger

log = get_logger(__name__)

async def init_db_pool():
    """
    Initialize the database connection pool.
    This function should be called during application startup.
    """
    try:
        from sidra_postgres import init_db_pool
        log.info("Initializing database pool...")
        await init_db_pool()
        log.info("Database pool initialized successfully.")
    except ImportError:
        log.info("sidra_postgres module not found. Skipping database pool initialization.")


async def close_db_pool():
    """
    Close the database connection pool.
    This function should be called during application shutdown.
    """
    try:
        from sidra_postgres import close_db_pool
        log.info("Closing database pool...")
        await close_db_pool()
        log.info("Database pool closed successfully.")
    except ImportError:
        log.info("sidra_postgres module not found. Skipping database pool closure.")