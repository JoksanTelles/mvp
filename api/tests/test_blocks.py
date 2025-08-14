from app.blocks import hero, grid_card

def test_hero_basic():
    html = hero({"title":"Hola","subtitle":"Sub","ctaText":"Ir","ctaHref":"/x"})
    assert "<h1" in html and "Hola" in html and "btn-primary" in html

def test_grid_card_items():
    html = grid_card({"items":[{"title":"A","text":"t"},{"title":"B","text":"u","href":"/b"}]})
    assert html.count("<article") == 2
    assert "href='/b'" in html
