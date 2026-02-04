from fastapi import FastAPI
from . import models, database, api

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="SafeRoute AI Backend")

app.include_router(api.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Welcome to SafeRoute AI API"}
