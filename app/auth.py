import hmac


def verify_api_token(provided: str, expected: str) -> bool:
    """Validate an incoming bearer token using constant-time hmac.compare_digest."""
    if not provided or not expected:
        return False
    return hmac.compare_digest(provided.encode("utf-8"), expected.encode("utf-8"))
