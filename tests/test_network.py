"""Tests for usrv_civitai_network — URL shape, request shape, error paths.
Mocks urlopen so tests don't make real network calls."""

import json
from unittest.mock import MagicMock, patch

import pytest

import usrv_civitai_network


def _mock_response(status=200, body=b""):
    resp = MagicMock()
    resp.status = status
    resp.read.return_value = body
    cm = MagicMock()
    cm.__enter__.return_value = resp
    cm.__exit__.return_value = False
    return cm


def test_fetch_by_hash_returns_parsed_json_on_200():
    payload = {"trainedWords": ["word1", "word2"], "modelId": 12345}
    with patch("usrv_civitai_network.urllib.request.urlopen") as mock_open:
        mock_open.return_value = _mock_response(status=200, body=json.dumps(payload).encode("utf-8"))
        result = usrv_civitai_network.fetch_by_hash("abc123hash")
    assert result == payload


def test_fetch_by_hash_returns_none_on_404():
    with patch("usrv_civitai_network.urllib.request.urlopen") as mock_open:
        mock_open.return_value = _mock_response(status=404, body=b"not found")
        result = usrv_civitai_network.fetch_by_hash("nonexistent")
    assert result is None


def test_fetch_by_hash_returns_none_on_exception():
    """Network errors (timeout, DNS, etc.) return None — caller doesn't have to wrap."""
    import urllib.error
    with patch("usrv_civitai_network.urllib.request.urlopen") as mock_open:
        mock_open.side_effect = urllib.error.URLError("connection refused")
        result = usrv_civitai_network.fetch_by_hash("abc")
    assert result is None


def test_fetch_by_hash_hits_correct_url():
    with patch("usrv_civitai_network.urllib.request.urlopen") as mock_open:
        mock_open.return_value = _mock_response(status=200, body=b'{}')
        usrv_civitai_network.fetch_by_hash("THEHASH")
    req = mock_open.call_args.args[0]
    assert "civitai.com/api/v1/model-versions/by-hash/THEHASH" in req.full_url


def test_fetch_by_hash_sets_user_agent():
    with patch("usrv_civitai_network.urllib.request.urlopen") as mock_open:
        mock_open.return_value = _mock_response(status=200, body=b'{}')
        usrv_civitai_network.fetch_by_hash("abc")
    req = mock_open.call_args.args[0]
    assert req.get_header("User-agent") is not None
