"""
Helper utility functions
"""
from typing import Any, Dict
from datetime import datetime


def to_dict(obj: Any, exclude: set = None) -> Dict[str, Any]:
    """
    Convert object to dictionary

    Args:
        obj: Object to convert
        exclude: Set of field names to exclude

    Returns:
        Dictionary representation of the object
    """
    if hasattr(obj, '__dict__'):
        result = {}
        for key, value in obj.__dict__.items():
            if key.startswith('_'):
                continue
            if exclude and key in exclude:
                continue
            result[key] = value
        return result
    return {}


def format_datetime(dt: datetime, format: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Format datetime to string

    Args:
        dt: Datetime object
        format: Format string

    Returns:
        Formatted datetime string
    """
    return dt.strftime(format)


def is_empty(value: Any) -> bool:
    """
    Check if value is empty

    Args:
        value: Value to check

    Returns:
        True if value is empty, False otherwise
    """
    if value is None:
        return True
    if isinstance(value, (str, list, dict, set)):
        return len(value) == 0
    return False


def merge_dicts(*dicts: Dict[str, Any]) -> Dict[str, Any]:
    """
    Merge multiple dictionaries

    Args:
        *dicts: Dictionaries to merge

    Returns:
        Merged dictionary
    """
    result = {}
    for d in dicts:
        result.update(d)
    return result
