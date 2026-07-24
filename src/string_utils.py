"""String manipulation helpers."""


def snake_to_camel(s: str) -> str:
    """Convert snake_case to camelCase."""
    parts = s.split('_')
    return parts[0] + ''.join(p.capitalize() for p in parts[1:])


def truncate(s: str, max_len: int = 80, suffix: str = '...') -> str:
    """Truncate a string to max_len, appending suffix if truncated."""
    if len(s) <= max_len:
        return s
    return s[: max_len - len(suffix)] + suffix
