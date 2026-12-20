from collections import deque
from threading import Lock
from time import monotonic

from fastapi import HTTPException, Request

MAX_ATTEMPTS = 5
WINDOW_SECONDS = 60

attempts: dict[str, deque[float]] = {}
lock = Lock()


# limits repeated login attempts from the same client
def limit_login(request: Request):
    client_ip = request.client.host if request.client else "unknown"

    with lock:
        now = monotonic()

        # removes expired attempts to avoid storing old entries
        for ip, timestamps in list(attempts.items()):
            while timestamps and now - timestamps[0] >= WINDOW_SECONDS:
                timestamps.popleft()

            if not timestamps:
                del attempts[ip]

        timestamps = attempts.setdefault(client_ip, deque())

        if len(timestamps) >= MAX_ATTEMPTS:
            retry_after = max(1, int(WINDOW_SECONDS - (now - timestamps[0])) + 1)

            raise HTTPException(
                status_code=429,
                detail="Too many login attempts",
                headers={"Retry-After": str(retry_after)},
            )

        timestamps.append(now)
