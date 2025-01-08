from typing import List
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):

    MONGO_USERNAME:str = 'admin'
    MONGO_PASSWORD:str = 'KldkhhmS%23392'
    MONGO_HOST:str = '206.189.91.84'
    MONGO_PORT:int = 27017
    MONGO_AUTH_SOURCE:str = 'admin'

    KAFKA_BROKER_URL:str = 'kafka:9092'
    KAFKA_TOPIC:List[str] = ['logging','count','auth_logging','api_logging','gst_logging']
    KAFKA_USERNAME:str='arshad'
    KAFKA_PASSWORD:str='KldkhhmS392'

    class Config:
        env_file = ".env"

settings = Settings()