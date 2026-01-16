"""URL path normalization utilities."""

import re


def normalize_path(path: str | None) -> str:
    """
    Normalize a URL path by:
    - Removing duplicate slashes
    - Adding leading slash if missing
    - Removing trailing slashes (unless path is just "/")
    - Returning "/" for empty or None input
    
    Args:
        path: The path string to normalize
        
    Returns:
        The normalized path string
        
    Examples:
        >>> normalize_path("/api//users/")
        '/api/users'
        >>> normalize_path("api/users")
        '/api/users'
        >>> normalize_path("")
        '/'
    """
    # Handle None or empty string
    if not path:
        return "/"
    
    # Remove duplicate slashes
    normalized = re.sub(r'/+', '/', path)
    
    # Add leading slash if missing
    if not normalized.startswith('/'):
        normalized = '/' + normalized
    
    # Remove trailing slash (BUG: only removes one trailing slash)
    if len(normalized) > 1 and normalized.endswith('/'):
        normalized = normalized[:-1]
    
    return normalized
