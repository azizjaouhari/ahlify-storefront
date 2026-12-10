#!/usr/bin/env python3
"""Builds the public ahlify.com site into landing/site/ (static, for GitHub Pages).

  site/index.html                    English home
  site/ar/index.html                 Arabic home (right to left)
  site/privacy/, site/ar/privacy/    Privacy notice for the website
  site/assets/                       style.css, app.js, favicon.svg, img/ (copied from src/)

Every link is relative, so the site works both at a GitHub Pages project address
(…github.io/ahlify-storefront/) and at the custom domain.
Words live in src/content.py; this file lays them out. Run: python3 landing/build.py
"""
import html, os, shutil, sys
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "src"))
from content import EN, AR, WA, WA_DISPLAY, EMAIL, WORKS  # noqa: E402

SITE = os.path.join(HERE, "site")
ORIGIN = "https://ahlify.com"
e = html.escape

ICONS = {
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/>',
    "tick": '<path d="M20 6 9 17l-5-5"/>',
}


def icon(name, size=18):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def wa_link(T):
    return f"{WA}?text={quote(T['wa_text'])}"


def win(rel, img, url, alt, cls=""):
    """A product screenshot inside an app window frame."""
    return (f'<div class="win {cls}"><div class="bar" aria-hidden="true"><span></span><span></span><span></span>'
            f'<em dir="ltr">app.ahlify.com/{url}</em></div>'
            f'<img src="{rel}assets/img/{img}.jpg" alt="{e(alt)}" loading="lazy" decoding="async" width="1600" height="1280"></div>')


def head(T, rel, title, desc, canon_path, alt_path):
    en_path, ar_path = (canon_path, alt_path) if T["lang"] == "en" else (alt_path, canon_path)
    return f"""<!doctype html>
<html lang="{T['lang']}" dir="{T['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{ORIGIN}{canon_path}">
<link rel="alternate" hreflang="en" href="{ORIGIN}{en_path}">
<link rel="alternate" hreflang="ar" href="{ORIGIN}{ar_path}">
<link rel="alternate" hreflang="x-default" href="{ORIGIN}{en_path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ahlify">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{ORIGIN}{canon_path}">
<meta property="og:image" content="{ORIGIN}/assets/img/s-myday.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f2419">
<link rel="icon" href="{rel}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Schibsted+Grotesk:wght@600;700;800&amp;family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}assets/style.css">
<script src="{rel}assets/app.js" defer></script>
</head>"""


def header(T, rel, home):
    """home: prefix for section links ('' on the home page, the home page's path elsewhere)."""
    nav = "".join(f'<a href="{home}#{i}">{e(l)}</a>' for i, l in T["nav"])
    other = rel + ("ar/" if T["lang"] == "en" else "")
    arrow = "←" if T["dir"] == "rtl" else "→"
    return f"""<a class="skip" href="#main">{e(T['skip'])}</a>
<div class="banner">{e(T['banner'])} · <a href="{home}#demo">{e(T['banner_link'])} <span aria-hidden="true">{arrow}</span></a></div>
<header class="top">
  <div class="wrap top-row">
    <a class="brand" href="{home or './'}"><span class="mark" aria-hidden="true">أ</span><span>Ahlify</span></a>
    <button class="navbtn" type="button" aria-expanded="false" aria-controls="nav">{e(T['menu'])}</button>
    <nav id="nav" aria-label="{e(T['menu'])}">
      <div class="links">{nav}</div>
      <a class="lang" href="{other or './'}" lang="{T['other_lang']}" hreflang="{T['other_lang']}">{e(T['other_label'])}</a>
      <a class="btn btn-light" href="{home}#demo">{e(T['cta_demo'])}</a>
    </nav>
  </div>
</header>"""


def footer(T, rel, home):
    product = "".join(f'<a href="{home}#{i}">{e(l)}</a>' for i, l in T["foot_product"])
    p, t, c = T["foot_cols"]
    other = rel + ("ar/" if T["lang"] == "en" else "")
    privacy = rel + ("privacy/" if T["lang"] == "en" else "ar/privacy/")
    return f"""<footer class="foot">
  <div class="wrap">
    <div class="cols">
      <div class="about"><div class="brand dark"><span class="mark" aria-hidden="true">أ</span><span>Ahlify</span></div><p>{e(T['foot_tag'])}</p></div>
      <div class="col"><b>{e(p)}</b>{product}</div>
      <div class="col"><b>{e(t)}</b><a href="{home}#security">{e(T['foot_security'])}</a><a href="{privacy}">{e(T['privacy_label'])}</a></div>
      <div class="col"><b>{e(c)}</b><a href="{wa_link(T)}" rel="noopener" dir="ltr">{WA_DISPLAY}</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{other or './'}" lang="{T['other_lang']}">{e(T['other_label'])}</a></div>
    </div>
    <div class="legal"><span>© 2026 Ahlify</span><span>{e(T['foot_note'])}</span></div>
  </div>
</footer>"""


def feature(T, rel, f, i):
    tone = f.get("tone", "")
    cls = ["feat", "flip" if i % 2 else ""]
    if tone == "dark":
        cls.append("dark")
    elif i % 2:
        cls.append("tint")
    pts = "".join(f"<li>{icon('tick', 16)}<span>{e(p)}</span></li>" for p in f["points"])
    phone = ""
    if f.get("phone"):
        phone = (f'<img class="phone-shot" src="{rel}assets/img/{f["phone"]}-{T["lang"]}.jpg" alt="{e(f["phone_alt"])}" '
                 f'loading="lazy" decoding="async" width="480" height="882">')
    return f"""<section class="{' '.join(c for c in cls if c)}" id="{f['key']}">
  <div class="wrap split{' has-phone' if phone else ''}">
    <div class="txt">
      <p class="eyebrow{' red' if tone == 'red' else ''}">{e(f['eyebrow'])}</p>
      <h2 class="h3">{e(f['h3'])}</h2>
      <ul class="ticks">{pts}</ul>
    </div>
    <div class="vis">{win(rel, f['img'], f['url'], f['alt'])}{phone}</div>
  </div>
</section>"""


def form(T):
    F = T["form"]
    roles = "".join(f"<option>{e(r)}</option>" for r in F["roles"])
    return f"""<form class="demo-form" id="demo-form" data-wa="{WA}" data-email="{EMAIL}" data-intro="{e(F['intro'])}">
  <label>{e(F['name'])}<input name="name" type="text" autocomplete="name" required></label>
  <label>{e(F['school'])}<input name="school" type="text" autocomplete="organization" required></label>
  <label>{e(F['role'])}<select name="role">{roles}</select></label>
  <label>{e(F['students'])}<input name="students" type="text" inputmode="numeric"></label>
  <label class="full">{e(F['phone'])}<input name="phone" type="tel" autocomplete="tel" dir="ltr" required></label>
  <div class="full actions">
    <button class="btn btn-mint btn-lg" type="submit">{e(F['submit'])}</button>
    <button class="linkbtn" type="button" data-send="email">{e(F['email'])}</button>
  </div>
  <p class="full note">{e(F['note'])}</p>
</form>"""


def home(T):
    rel = "" if T["lang"] == "en" else "../"
    ticks = "".join(f"<li>{icon('tick', 15)}<span>{e(t)}</span></li>" for t in T["hero_ticks"])
    how = "".join(f'<div class="card"><div class="ic{" red" if k == "shield" else ""}">{icon(k)}</div><h3>{e(h)}</h3><p>{e(p)}</p></div>'
                  for k, h, p in T["how"])
    feats = "\n".join(feature(T, rel, f, i) for i, f in enumerate(T["features"]))
    plat = "".join(f'<div class="card"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in T["platform"])
    sec = "".join(f"<div><dt>{e(h)}</dt><dd>{e(p)}</dd></div>" for h, p in T["sec"])
    steps = "".join(f'<li{" class=on" if i < 2 else ""}><span class="n">{e(T["step"])} {i + 1}</span><h3>{e(h)}</h3><p>{e(p)}</p></li>'
                    for i, (h, p) in enumerate(T["steps"]))
    faq = "".join(f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for i, (q, a) in enumerate(T["faq"]))
    works = "".join(f"<li>{e(w)}</li>" for w in WORKS)
    alt_path = "/ar/" if T["lang"] == "en" else "/"
    c = T["case_lines"]
    return f"""{head(T, rel, T['title'], T['desc'], T['path'], alt_path)}
<body>
{header(T, rel, '')}
<main id="main">
<section class="hero">
  <div class="wrap">
    <div class="hero-copy">
      <p class="chip">{e(T['hero_chip'])}</p>
      <h1>{e(T['hero_h1'])}</h1>
      <p class="sub">{e(T['hero_sub'])}</p>
      <div class="ctas"><a class="btn btn-mint btn-lg" href="#demo">{e(T['hero_cta1'])}</a><a class="btn btn-ghost btn-lg" href="#product">{e(T['hero_cta2'])}</a></div>
      <ul class="hero-ticks">{ticks}</ul>
    </div>
    <div class="hero-vis">
      {win(rel, 's-myday', 'today', T['hero_img_alt'], 'hero-win').replace('loading="lazy"', 'fetchpriority="high"')}
      <img class="phone-shot hero-phone" src="{rel}assets/img/p-admissions-{T['lang']}.jpg" alt="{e(T['hero_phone_alt'])}" width="480" height="882">
      <div class="case" aria-hidden="true"><b>{e(T['case_title'])}</b><span>{e(c[0])}</span><span>{e(c[1])}</span><div><i>{e(T['case_btns'][0])}</i><i>{e(T['case_btns'][1])}</i></div></div>
    </div>
  </div>
</section>

<section class="works" aria-label="{e(T['works_label'])}">
  <div class="wrap"><span>{e(T['works_label'])}</span><ul>{works}</ul></div>
</section>

<section id="product" class="sec">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{e(T['how_eyebrow'])}</p><h2>{e(T['how_h2'])}</h2></div>
    <div class="grid grid4">{how}</div>
  </div>
</section>

{feats}

<section id="platform" class="sec">
  <div class="wrap">
    <div class="head row-end"><div><p class="eyebrow">{e(T['platform_eyebrow'])}</p><h2>{e(T['platform_h2'])}</h2></div><p class="aside">{e(T['platform_note'])}</p></div>
    <div class="grid grid3">{plat}</div>
  </div>
</section>

<section id="security" class="sec tint">
  <div class="wrap split">
    <div class="txt"><p class="eyebrow">{e(T['sec_eyebrow'])}</p><h2>{e(T['sec_h2'])}</h2><dl class="facts">{sec}</dl></div>
    <div class="vis">{win(rel, 'a-privacy', 'settings/privacy', T['sec_alt'])}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{e(T['live_eyebrow'])}</p><h2>{e(T['live_h2'])}</h2></div>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section id="pricing" class="sec pt0">
  <div class="wrap">
    <div class="price"><div><p class="eyebrow">{e(T['price_eyebrow'])}</p><h2>{e(T['price_h2'])}</h2><p>{e(T['price_text'])}</p></div><a class="btn btn-dark btn-lg" href="#demo">{e(T['price_cta'])}</a></div>
  </div>
</section>

<section id="faq" class="sec tint">
  <div class="wrap split al-top">
    <div class="txt narrow-col"><p class="eyebrow">{e(T['faq_eyebrow'])}</p><h2>{e(T['faq_h2'])}</h2></div>
    <div class="qa">{faq}</div>
  </div>
</section>

<section id="demo" class="sec">
  <div class="wrap">
    <div class="demo">
      <div class="demo-copy"><h2>{e(T['demo_h2'])}</h2><p>{e(T['demo_text'])}</p><p class="or">{e(T['demo_or'])} <a href="{wa_link(T)}" rel="noopener" dir="ltr">{WA_DISPLAY}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
      {form(T)}
    </div>
  </div>
</section>
</main>
{footer(T, rel, '')}
</body>
</html>
"""


def privacy(T):
    rel = "../" if T["lang"] == "en" else "../../"
    home_href = rel + ("" if T["lang"] == "en" else "ar/")
    canon = "/privacy/" if T["lang"] == "en" else "/ar/privacy/"
    alt = "/ar/privacy/" if T["lang"] == "en" else "/privacy/"
    body = "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in T["privacy"])
    return f"""{head(T, rel, T['privacy_title'] + ' · Ahlify', T['privacy_title'], canon, alt)}
<body>
{header(T, rel, home_href)}
<main id="main" class="doc">
  <div class="wrap narrow">
    <h1>{e(T['privacy_title'])}</h1>
    <p class="muted">{e(T['privacy_updated'])}</p>
    {body}
    <p><a href="{home_href}">{e(T['back'])}</a></p>
  </div>
</main>
{footer(T, rel, home_href)}
</body>
</html>
"""


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", os.path.relpath(path, HERE), f"{os.path.getsize(path) // 1024} KB")


if __name__ == "__main__":
    if os.path.isdir(SITE):
        shutil.rmtree(SITE)
    write(os.path.join(SITE, "index.html"), home(EN))
    write(os.path.join(SITE, "ar", "index.html"), home(AR))
    write(os.path.join(SITE, "privacy", "index.html"), privacy(EN))
    write(os.path.join(SITE, "ar", "privacy", "index.html"), privacy(AR))
    os.makedirs(os.path.join(SITE, "assets"), exist_ok=True)
    for f in ("style.css", "app.js", "favicon.svg"):
        shutil.copy(os.path.join(HERE, "src", f), os.path.join(SITE, "assets", f))
    shutil.copytree(os.path.join(HERE, "src", "img"), os.path.join(SITE, "assets", "img"))
    write(os.path.join(SITE, ".nojekyll"), "")
    write(os.path.join(SITE, "robots.txt"), f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")
    urls = "".join(f"<url><loc>{ORIGIN}{p}</loc></url>\n" for p in ("/", "/ar/", "/privacy/", "/ar/privacy/"))
    write(os.path.join(SITE, "sitemap.xml"),
          f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
