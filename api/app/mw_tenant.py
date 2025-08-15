from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

# Simulación: mapear host -> site_slug
HOST_MAP = {
    "admin.localhost": "platform",
    "localhost": "platform",
    "pagina-uno.localhost": "pagina-uno",
    "127.0.0.1": "platform",
}
HOST_MAP.update({"admin.localhost": "platform", "localhost": "platform", "127.0.0.1": "platform"})

BYPASS_PREFIXES = ("/api/auth", "/health", "/openapi.json", "/docs", "/redoc")  # no requieren site
BYPASS_EXACT = ("/theme.css")

class TenantMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        path = request.url.path
        host = request.headers.get("host", "").split(":")[0].lower()

        if path.startswith(BYPASS_PREFIXES) or path in BYPASS_EXACT:
            request.state.site_slug = HOST_MAP.get(host, "platform")  # o "localhost" por defecto
            return await call_next(request)
        
        site_slug = HOST_MAP.get(host) # Resolución normal
        if not site_slug:
            return JSONResponse({"detail": "site not found"}, status_code=404)
        
        request.state.site_slug = site_slug
        return await call_next(request)
