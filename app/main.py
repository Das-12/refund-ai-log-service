from kafka import KafkaConsumer
from app.kafka_consumer import consume_logs
from fastapi import FastAPI, HTTPException, status
from .models import LogEntry,CountLogEntry
from .database import logs_collection,counts_collection
from contextlib import asynccontextmanager
import asyncio
from .config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    retries = 10
    while retries > 0:
        try:
            consumer = KafkaConsumer(
                *settings.KAFKA_TOPIC,
                bootstrap_servers=settings.KAFKA_BROKER_URL,
                auto_offset_reset='latest',
                group_id='logging-group',
                enable_auto_commit=True,              
                security_protocol='SASL_PLAINTEXT',  # Use SASL with PLAINTEXT
                sasl_mechanism='PLAIN',              # Specify the SASL mechanism
                sasl_plain_username=settings.KAFKA_USERNAME,  # Username for SASL/PLAIN
                sasl_plain_password=settings.KAFKA_PASSWORD   
            )
            print('consumer started')
            break
        except Exception as e:
            print('failed starting consumer')
            retries -= 1
            await asyncio.sleep(10)  # Wait before retrying
    

    task = asyncio.create_task(consume_logs(consumer=consumer))
    try:
        yield
    finally:
        task.cancel()
        await asyncio.wait_for(task, timeout=5)

app = FastAPI(lifespan=lifespan)


@app.post("/log", status_code=status.HTTP_201_CREATED)
async def log_entry(log_entry: LogEntry):
    try:
        await logs_collection.insert_one(log_entry.dict())
        return {"message": "Log entry created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/count", status_code=status.HTTP_201_CREATED)
async def log_entry(log_entry: CountLogEntry):
    try:
        await counts_collection.insert_one(log_entry.dict())
        return {"message": "Log entry created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
