from sidra_fastapi import app
from sidra_logging import get_config

@app.get("/config")
async def get_config_endpoint():
    config = get_config()
    return {"config": config}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("sidra_fastapi:app", host="localhost", port=8000, log_level="debug", reload=True)
