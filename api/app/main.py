from fastapi import FastAPI
from pydantic_settings import BaseSettings
from fastapi.middleware.cors import CORSMiddleware

class Settings(BaseSettings):
    ALLOWED_HOSTS: str = ".localhost,localhost"

settings = Settings()
app = FastAPI()

origins = [f"http://{h.strip()}:8080" for h in settings.ALLOWED_HOSTS.split(",")] + \
          [f"https://{h.strip()}:8080" for h in settings.ALLOWED_HOSTS.split(",")]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
def health():
    return {"ok": True}
