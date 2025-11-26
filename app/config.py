from typing import List
from pydantic_settings import BaseSettings
from typing import Optional
import os
from dotenv import load_dotenv

class Settings(BaseSettings):

    # MONGO_USERNAME:str = 'admin'
    # MONGO_PASSWORD:str = 'ecogo123'
    # MONGO_HOST:str = '68.183.82.88'
    # MONGO_PORT:int = 27017
    # MONGO_AUTH_SOURCE:str = 'admin'
    
    # # MONGO_USERNAME: Optional[str] = None
    # # MONGO_PASSWORD: Optional[str] = None
    # # MONGO_HOST: str = "host.docker.internal"
    # # MONGO_PORT: int = 27017
    # # MONGO_AUTH_SOURCE: Optional[str] = None
    
    # KAFKA_BROKER_URL:str = '159.89.199.213:9092'
    # KAFKA_TOPIC:List[str] = ['logging','count','auth_logging','api_logging','gst_logging', 'app_error']
    # KAFKA_USERNAME:str='arshad'
    # KAFKA_PASSWORD:str='KldkhhmS392'

    MONGO_USERNAME:str = os.getenv("MONGO_USERNAME", 'admin')
    MONGO_PASSWORD:str = os.getenv("MONGO_PASSWORD", 'ecogo123')
    MONGO_HOST:str = os.getenv("MONGO_HOST", '68.183.82.88')
    MONGO_PORT:int = os.getenv("MONGO_PORT",27017)
    MONGO_AUTH_SOURCE:str = os.getenv("MONGO_AUTH_SOURCE",'admin')
    
    # MONGO_USERNAME: Optional[str] = None
    # MONGO_PASSWORD: Optional[str] = None
    # MONGO_HOST: str = "host.docker.internal"
    # MONGO_PORT: int = 27017
    # MONGO_AUTH_SOURCE: Optional[str] = None
    
    KAFKA_BROKER_URL:str = os.getenv("KAFKA_BROKER_URL",'159.89.199.213:9092')
    KAFKA_TOPIC:List[str] = os.getenv("KAFKA_TOPIC",['logging','count','auth_logging','api_logging','gst_logging', 'app_error'])
    KAFKA_USERNAME:str=os.getenv("KAFKA_USERNAME",'arshad')
    KAFKA_PASSWORD:str=os.getenv("KAFKA_PASSWORD",'KldkhhmS392')


    class Config:
        env_file = ".env"

settings = Settings()