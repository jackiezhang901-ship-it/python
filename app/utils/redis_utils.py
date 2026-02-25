"""
Redis utility functions for common operations
"""
import json
from typing import Optional, Any, List, Dict
from ..core.redis_client import redis_client


class RedisUtils:
    """Redis utility functions"""

    @staticmethod
    def set_json(key: str, value: Any, ex: Optional[int] = None) -> bool:
        """Set JSON value"""
        try:
            return redis_client.set(key, json.dumps(value), ex=ex)
        except Exception:
            return False

    @staticmethod
    def get_json(key: str) -> Optional[Any]:
        """Get JSON value"""
        try:
            value = redis_client.get(key)
            return json.loads(value) if value else None
        except Exception:
            return None

    @staticmethod
    def set_list(key: str, values: List[Any], ex: Optional[int] = None) -> bool:
        """Set list of values"""
        try:
            return redis_client.set(key, json.dumps(values), ex=ex)
        except Exception:
            return False

    @staticmethod
    def get_list(key: str) -> Optional[List[Any]]:
        """Get list of values"""
        try:
            value = redis_client.get(key)
            return json.loads(value) if value else None
        except Exception:
            return None

    @staticmethod
    def set_dict(key: str, value: Dict[str, Any], ex: Optional[int] = None) -> bool:
        """Set dictionary value"""
        try:
            return redis_client.set(key, json.dumps(value), ex=ex)
        except Exception:
            return False

    @staticmethod
    def get_dict(key: str) -> Optional[Dict[str, Any]]:
        """Get dictionary value"""
        try:
            value = redis_client.get(key)
            return json.loads(value) if value else None
        except Exception:
            return None

    @staticmethod
    def cache_data(key: str, data: Any, ttl: int = 3600) -> bool:
        """Cache data with TTL"""
        return RedisUtils.set_json(key, data, ex=ttl)

    @staticmethod
    def get_cached_data(key: str) -> Optional[Any]:
        """Get cached data"""
        return RedisUtils.get_json(key)

    @staticmethod
    def delete_pattern(pattern: str) -> int:
        """Delete keys matching pattern"""
        try:
            keys = redis_client.client.keys(pattern)
            if keys:
                return redis_client.client.delete(*keys)
            return 0
        except Exception:
            return 0

    @staticmethod
    def increment(key: str, amount: int = 1) -> Optional[int]:
        """Increment value"""
        try:
            return redis_client.client.incrby(key, amount)
        except Exception:
            return None

    @staticmethod
    def decrement(key: str, amount: int = 1) -> Optional[int]:
        """Decrement value"""
        try:
            return redis_client.client.incrby(key, -amount)
        except Exception:
            return None

    @staticmethod
    def setnx(key: str, value: Any, ex: Optional[int] = None) -> bool:
        """Set key if not exists"""
        try:
            result = redis_client.client.setnx(key, value)
            if result and ex:
                redis_client.client.expire(key, ex)
            return bool(result)
        except Exception:
            return False

    @staticmethod
    def get_multiple(keys: List[str]) -> Dict[str, Optional[str]]:
        """Get multiple values"""
        try:
            values = redis_client.client.mget(keys)
            return dict(zip(keys, values))
        except Exception:
            return {}

    @staticmethod
    def set_multiple(mapping: Dict[str, Any], ex: Optional[int] = None) -> bool:
        """Set multiple key-value pairs"""
        try:
            pipe = redis_client.client.pipeline()
            for key, value in mapping.items():
                pipe.set(key, value, ex=ex)
            pipe.execute()
            return True
        except Exception:
            return False
