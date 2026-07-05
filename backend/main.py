"""
PDF invoice generator
"""

from fastapi import FastAPI
import import io
import json
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="invoice-generator", description="PDF invoice generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "invoice-generator"}


@app.get("/api/info")
async def info():
    return {"name": "invoice-generator", "description": "PDF invoice generator"}
