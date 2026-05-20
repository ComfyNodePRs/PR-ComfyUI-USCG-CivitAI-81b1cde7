"""CivitAI API network transport.

This is the ONLY module in the companion that performs outbound network I/O.
All `urlopen()` calls are confined here. Ported verbatim from main USCG's
`network_utils.py:civitai_fetch_by_hash` (pre-extraction).
"""

import json
import urllib.error
import urllib.request


API_BASE = "https://civitai.com/api/v1"
TIMEOUT = 10  # seconds
USER_AGENT = "ComfyUI-ConfigBuilder"


def fetch_by_hash(hash_value):
    """Fetch model version info from CivitAI by file hash.

    Network call: GET https://civitai.com/api/v1/model-versions/by-hash/{hash}
    Timeout: 10 seconds.

    Returns parsed JSON dict on success, None on any error (404, network, etc.).
    Callers can treat None as "no metadata available" without wrapping in try/except.
    """
    api_url = f"{API_BASE}/model-versions/by-hash/{hash_value}"
    try:
        req = urllib.request.Request(
            api_url,
            headers={"User-Agent": USER_AGENT},
        )
        with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
            if response.status == 200:
                return json.loads(response.read().decode("utf-8"))
            return None
    except urllib.error.HTTPError:
        return None
    except Exception as e:
        print(f"[CivitAI companion] ⚠️ Lookup failed: {e}")
        return None
