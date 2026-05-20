"""Public Python API of the ComfyUI-USCG-CivitAI companion plugin.

Main USCG consumes via `comfyui_uscg_civitai` alias (registered by __init__.py).
"""

import usrv_civitai_network


__version__ = "0.1.0"


def fetch_by_hash(hash_value):
    """Look up CivitAI model version metadata by file hash.
    Returns parsed JSON dict on success, None on any error.
    """
    return usrv_civitai_network.fetch_by_hash(hash_value)


def is_available():
    """Returns True if the companion is loaded. Used by main USCG to detect
    companion presence (paired with the /uscg-civitai/health route)."""
    return True
