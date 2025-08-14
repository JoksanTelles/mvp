def hero(p: dict) -> str:
    img = f"<img src='{p.get('image','')}' alt='' style='max-width:100%;border-radius:14px'>" if p.get('image') else ""
    return f"""
<section style="display:grid;gap:1.25rem;grid-template-columns:1.2fr .8fr;align-items:center">
  <div>
    <h1 style="font-size:36px;margin:0 0 1rem 0">{p['title']}</h1>
    <p style="font-size:22px;opacity:.9;margin:0 0 1rem 0">{p.get('subtitle','')}</p>
    <a class="btn btn-primary" href="{p.get('ctaHref','#')}">{p.get('ctaText','Ver')}</a>
  </div>
  <div>{img}</div>
</section>"""

def grid_card(p: dict) -> str:
    items = p.get('items', [])
    cards = []
    for it in items:
        btn = f"<a class='btn' href='{it.get('href')}'>Ver</a>" if it.get('href') else ""
        cards.append(f"<article class='card'><h3 style='margin:0 0 .5rem 0'>{it.get('title','')}</h3><p>{it.get('text','')}</p>{btn}</article>")
    return f"<section><div class='grid'>{''.join(cards)}</div></section>"

REGISTRY = {'hero': hero, 'grid-card': grid_card}
