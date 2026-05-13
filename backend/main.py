# main.py  (replace the whole file)
from fastapi import FastAPI
from app.database import engine
from app import models

models  # just importing triggers the __init__.py
from app.database import Base
Base.metadata.create_all(bind=engine)

app = FastAPI(title="ClinicDesk API")

@app.get("/")
def root():
    return {"message": "ClinicDesk API is running ✓"}