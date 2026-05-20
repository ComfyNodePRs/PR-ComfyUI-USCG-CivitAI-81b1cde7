"""Tests for usrv_civitai_api — public Python API contract."""

from unittest.mock import patch

import pytest

import usrv_civitai_api


def test_version_string_present_and_parseable():
    assert hasattr(usrv_civitai_api, "__version__")
    parts = usrv_civitai_api.__version__.split(".")
    assert len(parts) >= 2
    assert all(p.isdigit() for p in parts[:2])


def test_fetch_by_hash_forwards_to_network():
    with patch("usrv_civitai_api.usrv_civitai_network.fetch_by_hash") as mock_fetch:
        mock_fetch.return_value = {"trainedWords": ["x"]}
        result = usrv_civitai_api.fetch_by_hash("THEHASH")
    assert result == {"trainedWords": ["x"]}
    mock_fetch.assert_called_once_with("THEHASH")


def test_is_available_returns_true():
    """When the companion is loaded, it's always available (no external dep check)."""
    assert usrv_civitai_api.is_available() is True
