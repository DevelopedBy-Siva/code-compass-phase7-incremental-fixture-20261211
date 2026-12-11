def load_record(store: dict[str, str], key: str) -> str | None:
    """Fetch a persisted record by key from the in-memory store."""
    return store.get(key)
