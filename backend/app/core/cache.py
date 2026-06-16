import json
from typing import Any

import redis

from app.core.config import settings

redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    db=settings.REDIS_DB,
    decode_responses=True
)

def cache_get(key: str) -> Any | None:
    try:
        value = redis_client.get(key)
    except redis.RedisError:
        return None
    if value is None:
        return None
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return None

def cache_set(key: str, value: Any, ttl: int | None = None) -> None:
    try:
        redis_client.setex(
            key,
            ttl or settings.CACHE_TTL_SECONDS,
            json.dumps(value, default=str),
        )
    except redis.RedisError:
        return

def cache_delete(key: str) -> None:
    try:
        redis_client.delete(key)
    except redis.RedisError:
        return

def cache_health() -> bool:
    try:
        return bool(redis_client.ping())
    except redis.RedisError:
        return False
