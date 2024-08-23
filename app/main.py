from fastapi import FastAPI, HTTPException, status, Depends
from .models import LogEntry
from .database import logs_collection,database
from contextlib import asynccontextmanager


app = FastAPI()

@app.post("/log", status_code=status.HTTP_201_CREATED)
async def log_entry(log_entry: LogEntry):
    try:
        await logs_collection.insert_one(log_entry.dict())
        return {"message": "Log entry created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
