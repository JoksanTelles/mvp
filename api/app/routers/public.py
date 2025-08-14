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

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    site = getattr(request.state, "site_slug", "platform")
    page = PAGES.get(site, {}).get("home")
    if not page:
        return HTMLResponse("<h1>site not found</h1>", status_code=404)
    html_blocks = [REGISTRY[b["type"]](b["props"]) for b in page["sections"]]
    tpl = env.get_template("layout.html")
    return tpl.render(
        title=page.get("title",""),
        header="",
        content="\n".join(html_blocks),
        footer=page.get("footer","")
    )
