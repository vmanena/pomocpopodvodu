"""Generate static sharing pages from the homepage milestones."""
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re

BASE = "https://pomocpopodvodu.cz/"


class News(HTMLParser):
    active = False
    article = None
    field = None

    def __init__(self):
        super().__init__()
        self.posts = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section" and "milestones" in attrs.get("class", "").split():
            self.active = True
        if not self.active:
            return
        if tag == "article":
            slug = attrs.get("id", "")
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or slug in self.posts:
                raise ValueError(f"Invalid or duplicate milestone id: {slug}")
            self.article = self.posts[slug] = {"p": []}
        if self.article is not None and tag in ("p", "h3"):
            self.field = tag
            self.parts = []

    def handle_data(self, data):
        if self.field:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == self.field:
            value = " ".join("".join(self.parts).split())
            if tag == "p":
                self.article[tag].append(value)
            else:
                self.article[tag] = value
            self.field = None
        if tag == "article":
            self.article = None
        if tag == "section":
            self.active = False


news = News()
news.feed(Path("index.html").read_text(encoding="utf-8"))
news.close()
if not news.posts:
    raise ValueError("No milestones found")
for slug, post in news.posts.items():
    title = escape(post["h3"])
    if not title or not post["p"] or not post["p"][0]:
        raise ValueError(f"Missing content: {slug}")
    description = escape(post["p"][0])
    body = "".join(f"<p>{escape(p)}</p>" for p in post["p"])
    url = f"{BASE}novinky/{slug}/"
    target = f"{BASE}#{slug}"
    folder = Path("novinky", slug)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(f"""<!doctype html>
<html lang="cs">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | Pomoc po podvodu</title>
  <link rel="canonical" href="{url}">
  <meta name="description" content="{description}">
  <meta property="og:type" content="article">
  <meta property="og:locale" content="cs_CZ">
  <meta property="og:site_name" content="Pomoc po podvodu">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{BASE}nahled-srdce.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Červené srdce na světlém pozadí">
  <meta name="twitter:card" content="summary_large_image">
  <script>window.location.replace("{target}")</script>
  <style>body {{max-width:38rem;margin:3rem auto;padding:0 1rem;font:1.15rem/1.6 system-ui;color:#302728}} h1 {{font: bold 2rem Georgia}} a {{color:#ae2337}}    a {{ text-decoration-thickness:1px; text-decoration-color:rgba(174,35,55,.52); text-underline-offset:.18em; }} a:is(:hover,:focus-visible) {{ text-decoration-color:rgba(174,35,55,.82); }}
  </style>
</head>
<body>
  <main>
    <h1>{title}</h1>
    {body}
    <a href="{target}">Přejít na výzvu a pomoci Veronice</a>
  </main>
</body>
</html>
""", encoding="utf-8")
    print(url)
