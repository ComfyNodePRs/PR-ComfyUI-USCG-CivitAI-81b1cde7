"""ComfyUI-USCG-CivitAI - optional companion plugin for the Ultimate Sampler
Config Grid (USCG) custom node suite.

Looks up model and LoRA metadata (trigger words, model IDs, etc.) from the
CivitAI API. Loaded by ComfyUI at startup; inserts the companion folder onto
sys.path, imports submodules (which side-effect register HTTP routes), and
registers a Python-importable alias so main USCG can do:

    try:
        from comfyui_uscg_civitai import fetch_by_hash
    except ImportError:
        ...

See README.md for details.
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import usrv_civitai_network    # noqa: E402  (urlopen transport)
import usrv_civitai_api        # noqa: E402  (public Python API)
import usrv_civitai_routes     # noqa: E402, F401  (side effect: registers HTTP routes)

sys.modules["comfyui_uscg_civitai"] = usrv_civitai_api

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
