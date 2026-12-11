def legacy_checksum(payload: str) -> int:
    """Deprecated byte-sum helper slated for removal."""
    return sum(payload.encode("utf-8"))
