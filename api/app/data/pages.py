PAGES = {
  "platform": {
    "home": {
      "title": "Crea sitios con tu dominio",
      "sections": [
        {"type": "hero", "props": {
            "title":"Crea sitios con tu dominio",
            "subtitle":"Productos, páginas y cursos en minutos",
            "ctaText":"Comenzar","ctaHref":"http://admin.localhost:8080"
        }},
        {"type": "grid-card", "props": {"items": [
          {"title":"Productos","text":"Vende sin fricción","href":"/features/products"},
          {"title":"Páginas","text":"Secciones flexibles","href":"/features/pages"},
          {"title":"Cursos","text":"Lecciones públicas","href":"/features/courses"}
        ]}}
      ],
      "footer": "© Platform"
    },
    "features:products": {
      "title":"Productos",
      "sections":[{"type":"grid-card","props":{"items":[
        {"title":"Checkout simple","text":"Pagos rápidos"},
        {"title":"Inventario","text":"Control básico"},
        {"title":"Cupones","text":"Promos fáciles"}
      ]}}],
      "footer":"© Platform"
    },
    "features:pages":   {
      "title":"Páginas","sections":[{
        "type":"hero",
        "props":{
          "title":"Crea páginas",
          "subtitle":"Secciones reusables"
      }}],
      "footer":"© Platform"
    },
    "features:courses": {"title":"Cursos","sections":[{"type":"hero","props":{"title":"Publica cursos","subtitle":"Lecciones públicas"}}],"footer":"© Platform"}
  },
  "pagina-uno": {
    "home": {
      "title": "Página Uno",
      "sections": [
        {"type":"hero","props":{"title":"Página Uno","subtitle":"Catálogo y landing","ctaText":"Ver productos","ctaHref":"/products/"}},
        {"type":"grid-card","props":{"items":[
          {"title":"Novedades","text":"Lo último"},
          {"title":"Destacados","text":"Top ventas"},
          {"title":"Contacto","text":"Escríbenos","href":"#contacto"}
        ]}}
      ],
      "footer": "© Página Uno"
    }
  }
}
