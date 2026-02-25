"""
Redis client configuration and utilities
"""
import redis
from typing import Optional, Any, Union
from ..config.settings import get_settings

settings = get_settings()


class RedisClient:
    """Redis client wrapper"""

    _instance: Optional['RedisClient'] = None
    _client: Optional[redis.Redis] = None

    def __new__(cls):
        """Singleton pattern"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Initialize Redis client"""
        if self._client is None:
            self._client = redis.Redis(
                host=settings.REDIS_HOST,
                port=settings.REDIS_PORT,
                db=settings.REDIS_DB,
                password=settings.REDIS_PASSWORD,
                decode_responses=True,
                socket_connect_timeout=5,
                socket_keepalive=True,
                health_check_interval=30
            )

    @property
    def client(self) -> redis.Redis:
        """Get Redis client instance"""
        return self._client

    def ping(self) -> bool:
        """Check Redis connection"""
        try:
            return self._client.ping()
        except Exception:
            return False

    def get(self, key: str) -> Optional[str]:
        """Get value by key"""
        return self._client.get(key)

    def set(
        self,
        key: str,
        value: Any,
        ex: Optional[int] = None,
        px: Optional[int] = None
    ) -> bool:
        """Set key-value pair with optional expiration"""
        try:
            return self._client.set(key, value, ex=ex, px=px)
        except Exception:
            return False

    def delete(self, key: str) -> bool:
        """Delete key"""
        try:
            return bool(self._client.delete(key))
        except Exception:
            return False

    def exists(self, key: str) -> bool:
        """Check if key exists"""
        return bool(self._client.exists(key))

    def expire(self, key: str, seconds: int) -> bool:
        """Set expiration time for key"""
        try:
            return self._client.expire(key, seconds)
        except Exception:
            return False

    def ttl(self, key: str) -> int:
        """Get time to live for key"""
        return self._client.ttl(key)

    def close(self):
        """Close Redis connection"""
        if self._client:
            self._client.close()
            self._client = None


# Global Redis client instance
redis_client = RedisClient()
