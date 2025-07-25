from typing import List
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):

    # MONGO_USERNAME:str = 'admin'
    # MONGO_PASSWORD:str = 'KldkhhmS%23392'
    # MONGO_HOST:str = '206.189.91.84'
    # MONGO_PORT:int = 27017
    # MONGO_AUTH_SOURCE:str = 'admin'
    
    MONGO_USERNAME: Optional[str] = None
    MONGO_PASSWORD: Optional[str] = None
    MONGO_HOST: str = "host.docker.internal"
    MONGO_PORT: int = 27017
    MONGO_AUTH_SOURCE: Optional[str] = None
    
    KAFKA_BROKER_URL:str = '159.89.199.213:9092'
    KAFKA_TOPIC:List[str] = ['logging','count','auth_logging','api_logging','gst_logging', 'app_error']
    KAFKA_USERNAME:str='arshad'
    KAFKA_PASSWORD:str='KldkhhmS392'

    class Config:
        env_file = ".env"

settings = Settings()