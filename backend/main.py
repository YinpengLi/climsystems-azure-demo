
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os

app = FastAPI()

DATA_DIR = os.getenv("DATA_DIR", "./data")
os.makedirs(DATA_DIR, exist_ok=True)

@app.get("/api/health")
def health():
    return {"ok": True}

@app.get("/")
def root():
    return JSONResponse({"message": "ClimSystems Azure Demo Backend running"})
