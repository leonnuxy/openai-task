# OpenAI Task - Path Normalizer

A minimal Python package demonstrating a URL path normalization function.

## Installation

```bash
python -m venv venv
source venv/bin/activate
pip install -e .
```

## Usage

```python
from openai_task import normalize_path

normalize_path("/api//users/")  # Returns: "/api/users"
normalize_path("api/users")     # Returns: "/api/users"
```

## Testing

```bash
pytest -v
```

## Function Specification

`normalize_path(path: str) -> str`

- Removes duplicate slashes (e.g., `//` → `/`)
- Adds leading slash if missing
- Removes trailing slashes (unless path is just `"/"`)
- Returns `"/"` for empty string or `None`