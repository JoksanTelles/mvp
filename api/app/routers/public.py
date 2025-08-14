from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from ..blocks import REGISTRY
from ..data.pages import PAGES

env = Environment(
    loader=FileSystemLoader("/app/app/templates"),
    autoescape=select_autoescape(["html"])
)

router = APIRouter()

def render_page(site: str, key: str) -> HTMLResponse:
    page = PAGES.get(site, {}).get(key)
    if not page:
        return HTMLResponse("<h1>not found</h1>", status_code=404)
    html_blocks = [REGISTRY[b["type"]](b["props"]) for b in page["sections"]]
    tpl = env.get_template("layout.html")
    return HTMLResponse(tpl.render(
        title=page.get("title",""),
        header="", content="\n".join(html_blocks),
        footer=page.get("footer","")
    ))

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    site = getattr(request.state, "site_slug", "platform")
    return render_page(site, "home")

@router.get("/features/{slug}", response_class=HTMLResponse)
async def features(request: Request, slug: str):
    site = getattr(request.state, "site_slug", "platform")
    return render_page(site, f"features:{slug}")
