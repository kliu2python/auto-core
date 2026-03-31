import os
from celery import Celery

# --- Redis Configuration ---
REDIS_MODE = os.getenv('REDIS_MODE', 'standalone')
REDIS_MASTER_NAME = os.getenv('REDIS_MASTER_NAME', 'mymaster')
REDIS_SENTINELS_ENV = os.getenv('REDIS_SENTINELS', 'sentinel1:26379,sentinel2:26379')

if REDIS_MODE == 'sentinel':
    # --- Critical Fix: Do not use localhost, use the sentinel container name ---
    # Format: sentinel://sentinel1:26379/0
    # Note: Only provide the first sentinel as entry point; the full list is provided below
    first_sentinel = REDIS_SENTINELS_ENV.split(',')[0]
    BROKER_URL = f"sentinel://{first_sentinel}/0"
    RESULT_BACKEND = BROKER_URL

    # Parse environment variable into a list of tuples: [('sentinel1', 26379), ('sentinel2', 26379)]
    sentinel_list = []
    for s in REDIS_SENTINELS_ENV.split(','):
        host, port = s.strip().split(':')
        sentinel_list.append((host, int(port)))

    sentinel_options = {
        'master_name': REDIS_MASTER_NAME,
        'sentinels': sentinel_list,
        'socket_timeout': 10,
        'retry_on_timeout': True,
    }
else:
    REDIS_HOST = os.getenv('REDIS_HOST', 'mymaster')
    REDIS_PORT = os.getenv('REDIS_PORT', '6379')
    BROKER_URL = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"
    RESULT_BACKEND = BROKER_URL
    sentinel_options = {}

celery_app = Celery(
    "worker",
    broker=BROKER_URL,
    backend=RESULT_BACKEND,
    include=['app.engine.worker']
)

celery_app.conf.update(
    broker_transport_options=sentinel_options,
    result_backend_transport_options=sentinel_options,
    
    task_track_started=True,
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    worker_concurrency=1,
    broker_connection_retry_on_startup=True,
    redis_backend_health_check_interval=30
)