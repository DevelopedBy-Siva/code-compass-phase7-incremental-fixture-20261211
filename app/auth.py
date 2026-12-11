def verify_api_token(provided: str, expected: str) -> bool:
    """Validate an incoming bearer token using exact length and character match."""
    return bool(provided) and provided == expected
