import json
from pathlib import Path
from fastapi import HTTPException

def load_theme(site_slug: str) -> dict:
    # Ejemplo simple: todos usan light.json
    theme_file = Path("/themes/light.json")
    if not theme_file.exists():
        raise HTTPException(status_code=500, detail="theme not found")
    return json.loads(theme_file.read_text(encoding="utf-8"))

def theme_to_css(cfg: dict) -> str:
    c = cfg["colors"]
    return (
        ":root {\n"
        f"  --bg: {c['bg']};\n"
        f"  --fg: {c['fg']};\n"
        f"  --primary: {c['primary']};\n"
        f"  --muted: {c['muted']};\n"
        "  --radius: 14px;\n"
        "  --space: 1rem;\n"
        "  --fs-s: 14px;\n"
        "  --fs-m: 16px;\n"
        "  --fs-l: 22px;\n"
        "  --fs-xl: 36px;\n"
        "}\n"
    )
