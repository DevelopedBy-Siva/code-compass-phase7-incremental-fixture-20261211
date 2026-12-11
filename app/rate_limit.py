class SlidingLimiter:
    """Simple per-client sliding window request cap."""

    def __init__(self, max_requests: int = 60) -> None:
        self.max_requests = max_requests
