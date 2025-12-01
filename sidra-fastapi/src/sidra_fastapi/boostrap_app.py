from fastapi import FastAPI
from sidra_fastapi.lifespan import lifespan
from sidra_postgres import db_fetch_all_json
from sidra_logging import get_logger

log = get_logger(__name__)

log.info("Starting application...")
app = FastAPI(lifespan=lifespan)

@app.get("/")
async def read_root():
    return {"message": "Hello from sidra-fastapi!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.get("/medicines")
async def get_medicines():
    """Fetch all medicines from the database."""
    sql = "SELECT * FROM pyschema.medicine"
    medicines = await db_fetch_all_json(sql)
    return {"medicines": medicines}