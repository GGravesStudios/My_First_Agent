"""
retry.py — Exponential backoff + retry logic for external API calls.

Usage:
    from utils.retry import retry_with_backoff

    result = retry_with_backoff(my_api_call, max_retries=5, base_delay=1.0)
"""

import time
import random
import functools
from typing import Callable, TypeVar, Any

T = TypeVar("T")


def retry_with_backoff(
    func: Callable[..., T],
    *args: Any,
    max_retries: int = 5,
    base_delay: float = 1.0,
    max_delay: float = 60.0,
    jitter: bool = True,
    retryable_exceptions: tuple = (Exception,),
    **kwargs: Any,
) -> T:
    """
    Call `func` with retry logic and exponential backoff.

    Args:
        func: The function to call.
        max_retries: Maximum number of retry attempts.
        base_delay: Initial delay in seconds before first retry.
        max_delay: Cap on delay between retries.
        jitter: Add random jitter to prevent thundering herd.
        retryable_exceptions: Tuple of exception types that trigger a retry.

    Returns:
        The return value of `func` on success.

    Raises:
        The last exception if all retries are exhausted.
    """
    last_exception = None

    for attempt in range(max_retries + 1):
        try:
            return func(*args, **kwargs)
        except retryable_exceptions as e:
            last_exception = e
            if attempt == max_retries:
                break

            delay = min(base_delay * (2 ** attempt), max_delay)
            if jitter:
                delay *= 0.5 + random.random()

            print(f"  ⚠️  Attempt {attempt + 1}/{max_retries} failed: {e}")
            print(f"     Retrying in {delay:.1f}s...")
            time.sleep(delay)

    raise last_exception  # type: ignore


def retry_decorator(
    max_retries: int = 3,
    base_delay: float = 1.0,
    retryable_exceptions: tuple = (Exception,),
):
    """Decorator version of retry_with_backoff."""

    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            return retry_with_backoff(
                func,
                *args,
                max_retries=max_retries,
                base_delay=base_delay,
                retryable_exceptions=retryable_exceptions,
                **kwargs,
            )

        return wrapper

    return decorator
