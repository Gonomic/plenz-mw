import os

from fastapi import FastAPI

app = FastAPI(title="Plenz Middleware")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def root() -> dict[str, str]:
    return {
        "name": "plenz-mw",
        "database_url": os.getenv("DATABASE_URL", "not-configured"),
    }
