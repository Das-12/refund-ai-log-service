from motor.motor_asyncio import AsyncIOMotorClient
from fastapi import FastAPI

MONGO_DETAILS = "mongodb+srv://muhammedarshadm:QgZEv11DThwYkC1y@cluster0.mfwgw.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"  # Replace with your MongoDB URI

client = AsyncIOMotorClient(MONGO_DETAILS)
database = client.logs
logs_collection = database.get_collection("logs")
