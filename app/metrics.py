import os
from secrets import compare_digest

from fastapi import Header, HTTPException


# only allows authorised monitoring services to access metrics
def require_metrics_key(
    x_metrics_key: str = Header(default=""),
):
    expected = os.getenv("METRICS_API_KEY")

    if not expected or not compare_digest(x_metrics_key.encode(), expected.encode()):
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )
