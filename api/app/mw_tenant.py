from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

# Simulación: mapear host -> site_slug
HOST_MAP = {
    "platform.localhost": "platform",
    "pagina-uno.localhost": "pagina-uno"
}

class TenantMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        host = request.headers.get("host", "").split(":")[0].lower()
        site_slug = HOST_MAP.get(host)
        if not site_slug:
            return JSONResponse({"detail": "site not found"}, status_code=404)
        request.state.site_slug = site_slug
        return await call_next(request)
