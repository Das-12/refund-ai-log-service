import json
from .database import counts_collection,logs_collection,auth_collection,gst_collection,api_collection, app_error_collection
import asyncio 

async def consume_logs(consumer):
    loop = asyncio.get_running_loop()
    try:
        while True:
            # Run the synchronous Kafka consumer in a separate thread
            message_pack = await loop.run_in_executor(None, consumer.poll, 1.0)
            for tp, messages in message_pack.items():
                for message in messages:
                    # Process each message
                    print('message.topic',message.topic)
                    if isinstance(message.value, bytes):
                        value = message.value.decode('utf-8')
                        log_data = json.loads(value)
                        if message.topic == 'count':
                            await counts_collection.insert_one(log_data)
                        elif message.topic == 'auth_logging':
                            await auth_collection.insert_one(log_data)
                        elif message.topic == 'api_logging':
                            await api_collection.insert_one(log_data)
                        elif message.topic == 'gst_logging':
                            await gst_collection.insert_one(log_data)
                        elif message.topic == 'app_error':
                            await app_error_collection.insert_one(log_data)
                            print('app_error_collection', app_error_collection)
                        else:
                            await logs_collection.insert_one(log_data)
    except asyncio.CancelledError:
        pass  # Handle cancellation cleanly
    finally:
        consumer.close()
