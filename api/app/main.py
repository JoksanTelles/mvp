from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
from pydantic_settings import BaseSettings
from .mw_tenant import TenantMiddleware
from .theme import load_theme, theme_to_css
from fastapi.middleware.cors import CORSMiddleware
from .routers.public import router as public_router
from .routers.auth import router as auth_router


class Settings(BaseSettings):
    ALLOWED_HOSTS: str = ".localhost,localhost"

settings = Settings()
app = FastAPI()

origins = [f"http://{h.strip()}:8080" for h in settings.ALLOWED_HOSTS.split(",")] + \
          [f"https://{h.strip()}:8080" for h in settings.ALLOWED_HOSTS.split(",")]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])

app.add_middleware(TenantMiddleware)

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/theme.css")
def theme_css(request: Request):
    theme_cfg = load_theme(request.state.site_slug)
    return PlainTextResponse(theme_to_css(theme_cfg), media_type="text/css")

app.include_router(public_router)
app.include_router(auth_router)