"""HTTP route registration for /uscg-civitai/* endpoints.

Imported for side effects by __init__.py. Provides:
    GET /uscg-civitai/health -> 200 {"version": "...", "installed": true}

The Builder UI calls /health to detect whether the companion is installed
(200 = yes, 404 = no), so it can show or hide the inline install-hint notices.

Server-import guard pattern (Phase 1/2 lesson): only registers routes when
ComfyUI runtime is loaded. Lets the file import standalone for tests/AST checks.
"""

import sys


if "server" in sys.modules:
    import server
    from aiohttp import web

    @server.PromptServer.instance.routes.get("/uscg-civitai/health")
    async def _health(_request):
        from usrv_civitai_api import __version__ as _v
        return web.json_response({
            "version": _v,
            "installed": True,
        })
