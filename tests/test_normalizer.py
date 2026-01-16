"""Tests for path normalizer."""

import pytest
from openai_task import normalize_path


def test_removes_duplicate_slashes():
    """Should collapse multiple slashes into one."""
    assert normalize_path("/api//users") == "/api/users"
    assert normalize_path("/api///users////data") == "/api/users/data"


def test_adds_leading_slash():
    """Should add leading slash if missing."""
    assert normalize_path("api/users") == "/api/users"
    assert normalize_path("users") == "/users"


def test_removes_single_trailing_slash():
    """Should remove single trailing slash."""
    assert normalize_path("/api/users/") == "/api/users"
    assert normalize_path("/api/") == "/api"


def test_removes_multiple_trailing_slashes():
    """Should remove multiple trailing slashes (THIS TEST WILL FAIL)."""
    assert normalize_path("/api/users///") == "/api/users"
    assert normalize_path("/data//") == "/data"


def test_handles_root_path():
    """Should preserve single slash as root."""
    assert normalize_path("/") == "/"
    assert normalize_path("///") == "/"


def test_handles_empty_and_none():
    """Should return root for empty string or None."""
    assert normalize_path("") == "/"
    assert normalize_path(None) == "/"


def test_complex_path():
    """Should handle complex paths with multiple issues."""
    assert normalize_path("//api///users//123/") == "/api/users/123"
