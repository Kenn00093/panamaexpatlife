"""Builds PanamaExpatLife.com into ../site as plain static HTML.

No JavaScript is used anywhere: every word is in the HTML that crawlers and AI
answer engines download. Run:  python3 build/build.py
"""

import html
import os
import urllib.parse
import re
import tracking
import json
import shutil
from pathlib import Path

from titles import short_title
from config import (GUIDE_BUY_URL, GUIDE_NAME, GUIDE_PATH, GUIDE_PRICE, KIT_FORM_ID, LANG,
                    LAST_CHECKED, LAST_CHECKED_HUMAN, NAV, PANAMA_PROPERTIES_URL, SITE_NAME,
                    SITE_TAGLINE, SITE_URL)
from content import CHECKLIST, PAGES
from seo import META, SECTIONS, SECTION_OF, SECTION_TITLE, hub_path, link_page, seo_title
for _p in PAGES:
    _p.update(META.get(_p["slug"], {}))

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
STATIC = ROOT / "build" / "static"

PAGE_BY_SLUG = {p["slug"]: p for p in PAGES}

import hashlib
CSS_VERSION = hashlib.md5((STATIC / "style.css").read_bytes()).hexdigest()[:8]


def text(s):
    """Plain text (entities decoded, tags stripped) for JSON-LD and llms.txt."""
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def human_date(iso):
    y, m, _ = iso.split("-")
    return f"{MONTHS[int(m) - 1]} {y}"


def page_date(p):
    return p.get("checked", LAST_CHECKED)


LIC_URL = {"CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/", "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/", "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 2.5 ca": "https://creativecommons.org/licenses/by-sa/2.5/ca/", "CC0": "https://creativecommons.org/publicdomain/zero/1.0/"}


def commons_thumb(title, width=1280):
    name = title.replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    q = urllib.parse.quote(name)
    suffix = ".jpg" if name.lower().endswith((".tif", ".tiff")) else ""
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{width}px-{q}{suffix}"


IMAGES = {}
for _line in open(os.path.join(os.path.dirname(__file__), "images.tsv"), encoding="utf-8"):
    _p = _line.rstrip("\n").split("\t")
    if len(_p) == 7:
        IMAGES[_p[0]] = {"title": _p[1], "license": _p[2], "artist": _p[3], "w": int(_p[4]), "h": int(_p[5]), "alt": _p[6],
                         "src": commons_thumb(_p[1], int(_p[4])), "card": commons_thumb(_p[1], 500), "big": commons_thumb(_p[1], 1920), "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(_p[1].replace(" ", "_"))}


def sec_of(path):
    """Topic key for a page, used for the section colours."""
    slug = path.strip("/")
    return slug.split("/")[1] if slug.startswith("guides/") else SECTION_OF.get(slug, "")


def card_img(path):
    i = IMAGES.get(path)
    return (f'<img src="{i["card"]}" width="500" height="{round(500 * i["h"] / i["w"])}" alt="" loading="lazy" decoding="async">') if i else ""


HERO_POS = {'/': '50% 55%', '/guides/getting-started/': '50% 32%', '/guides/compare/': '50% 55%', '/guides/where-to-live/': '50% 22%', '/guides/residency/': '50% 30%', '/guides/money/': '50% 70%', '/guides/health/': '50% 70%', '/guides/moving/': '50% 50%', '/guides/daily-life/': '50% 70%'}  # keeps the subject in frame on wide screens


def photo_hero(path, kicker, h1, lead="", extra="", cls=""):
    i = IMAGES[path]
    lic = f'<a href="{LIC_URL[i["license"]]}" rel="license noopener" target="_blank">{i["license"]}</a>' if i["license"] in LIC_URL else i["license"]
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f"""
<section class="hero hero-photo {cls}">
  <img src="{i["src"]}" srcset="{i["src"]} 1280w, {i["big"]} 1920w" sizes="100vw" width="{i["w"]}" height="{i["h"]}" alt="{html.escape(i["alt"])}" style="object-position:{HERO_POS.get(path, '50% 50%')}" fetchpriority="high" decoding="async">
  <div class="wrap hero-inner">
    <p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    {lead_html}{extra}
  </div>
  <p class="photo-credit">Photo: <a href="{i["page"]}" rel="noopener" target="_blank">{html.escape(i["artist"])}</a>, {lic}</p>
</section>"""


def figure_html(path):
    i = IMAGES.get(path)
    if not i:
        return ""
    lic = f'<a href="{LIC_URL[i["license"]]}" rel="license noopener" target="_blank">{i["license"]}</a>' if i["license"] in LIC_URL else i["license"]
    return (f'<figure class="lead-photo"><img src="{i["src"]}" width="{i["w"]}" height="{i["h"]}" alt="{html.escape(i["alt"])}" fetchpriority="high" decoding="async">'
            f'<figcaption>Photo: <a href="{i["page"]}" rel="noopener" target="_blank">{html.escape(i["artist"])}</a>, {lic}, via Wikimedia Commons</figcaption></figure>')


def credits_html():
    items = "".join(
        f'<li><a href="{i["page"]}" rel="noopener" target="_blank">{html.escape(i["title"].rsplit(".", 1)[0])}</a> by {html.escape(i["artist"])}, '
        + (f'<a href="{LIC_URL[i["license"]]}" rel="license noopener" target="_blank">{i["license"]}</a>' if i["license"] in LIC_URL else i["license"]) + "</li>"
        for i in {v["title"]: v for v in IMAGES.values()}.values())
    return f"<p>Every photo on this site is a freely licensed image from Wikimedia Commons. Photos are shown resized and may be cropped to fit. Thank you to the photographers.</p><ul class=\"credits\">{items}</ul>"


def ld(obj):
    return ('<script type="application/ld+json">'
            + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            + "</script>")


ORG = {
    "@type": "Organization",
    "@id": SITE_URL + "/#organization",
    "name": SITE_NAME,
    "url": SITE_URL + "/",
    "logo": SITE_URL + "/brand/logo-round-cream-512.png",
    "description": SITE_TAGLINE,
    "areaServed": {"@type": "Country", "name": "Panama"},
}
WEBSITE = {
    "@type": "WebSite",
    "@id": SITE_URL + "/#website",
    "name": SITE_NAME,
    "url": SITE_URL + "/",
    "inLanguage": LANG,
    "publisher": {"@id": SITE_URL + "/#organization"},
}


def nav_html(current):
    items = []
    for slug, label in NAV:
        cur = ' aria-current="page"' if slug == current else ""
        items.append(f'<li><a href="/{slug}/"{cur}>{label}</a></li>')
    return "\n        ".join(items)


def layout(*, path, title, description, body, current="", schema=None, og_type="website",
           noindex=False, og_image=None):
    url = SITE_URL + path
    robots = '<meta name="robots" content="noindex">' if noindex else \
        '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">'
    # Impact.com (affiliate network) site verification, homepage only
    verify = ("<meta name='impact-site-verification' value='b0d95ea4-9ee7-4595-a4f1-52f46f5ef2b8'>\n"
              '<meta name="fo-verify" content="34a00910-623a-4b8e-a31a-d72cf568bb4d" />\n') if path == "/" else ""
    schema_html = ld({"@context": "https://schema.org", "@graph": [ORG, WEBSITE] + (schema or [])})
    return f"""<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{verify}<title>{short_title(path, seo_title(title))}</title>
<meta name="description" content="{description}">
{robots}
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{short_title(path, seo_title(title))}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_CA">
<meta property="og:image" content="{og_image or SITE_URL + "/og-image.png"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1f3a68">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://upload.wikimedia.org">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@500;700&display=swap">
<link rel="stylesheet" href="/style.css?v={CSS_VERSION}">
{schema_html}
</head>
<body data-sec="{sec_of(path)}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="{SITE_NAME} home">
      <img class="brand-mark" src="/brand/logo-round-stamp-512.png" width="48" height="48" alt="">
      <span>Panama <em>Expat</em> Life</span>
    </a>
    <nav aria-label="Main">
      <ul class="nav">
        {nav_html(current)}
      </ul>
    </nav>
    {header_cta(path)}
  </div>
</header>
<div class="stripe" aria-hidden="true"></div>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">Panama Expat Life</p>
      <p>{SITE_TAGLINE}. Written by a team that lives and works across Panama.</p>
      <p><a class="btn btn-small" href="{GUIDE_PATH}">Get the relocation guide{(' &middot; ' + GUIDE_PRICE) if GUIDE_PRICE else ''}</a></p>
      <p>Not ready yet? <a href="/free-checklist/">Get the free move checklist</a>.</p>
    </div>
    <div>
      <p class="footer-head">Guides</p>
      <ul class="footer-links">
        {"".join(f'<li><a href="/{s}/">{l}</a></li>' for s, l in NAV)}
      </ul>
    </div>
    <div>
      <p class="footer-head">Topics</p>
      <ul class="footer-links">
        {"".join(f'<li><a href="{hub_path(k)}">{t}</a></li>' for k, t, _, _ in SECTIONS)}
      </ul>
    </div>
    <div>
      <p class="footer-head">About</p>
      <ul class="footer-links">
        <li><a href="/about/">About us</a></li>
        <li><a href="/about/#disclosure">Disclosure</a></li>
        <li><a href="/about/#standards">Editorial standards</a></li>
        <li><a href="/privacy/">Privacy</a></li>
        <li><a href="/photo-credits/">Photo credits</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap disclosure">
    <p>Panama Expat Life is run by a team affiliated with <a href="{PANAMA_PROPERTIES_URL}" rel="noopener">Panama Properties</a>, a licensed Panamanian real estate brokerage. Some links on this site are affiliate links. Everything here is general information, not legal, tax, immigration or medical advice.</p>
    <p>&copy; 2026 Panama Expat Life. Published by <a href="https://nortongm.com/" rel="noopener">NGM Holdings Inc</a>.</p>
  </div>
</footer>
</body>
</html>
"""


def breadcrumb(items, path=None):
    out = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + p}
            for i, (n, p) in enumerate(items)
        ],
    }
    if path:
        out["@id"] = SITE_URL + path + "#breadcrumb"
    return out


def hub_page(key, title, intro, slugs):
    path = hub_path(key)
    cards = "".join(
        f'<li><a class="card-link" data-sec="{SECTION_OF[s]}" href="/{s}/">{card_img("/" + s + "/")}<span class="card-kicker">{PAGE_BY_SLUG[s]["kicker"]}</span>'
        f'<span class="card-title">{PAGE_BY_SLUG[s]["h1"]}</span><span class="card-text">{PAGE_BY_SLUG[s]["description"]}</span></a></li>'
        for s in slugs)
    others = "".join(f'<li><a href="{hub_path(k)}">{t}</a></li>' for k, t, _, _ in SECTIONS if k != key)
    body = f"""
<article class="article">
  {photo_hero(path, "Guides", title, intro, cls="hub-photo")}
  <div class="wrap hub-crumbs"><nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">{title}</li></ol></nav></div>
  <section class="wrap guides" aria-label="{title} guides">
    <ul class="cards">{cards}</ul>
  </section>
  <section class="wrap more-in-section" aria-labelledby="topics-title">
    <h2 id="topics-title">Other topics</h2>
    <ul class="link-list">{others}</ul>
  </section>
  {cta_band()}
</article>
"""
    schema = [
        {"@type": "CollectionPage", "@id": SITE_URL + path + "#webpage", "url": SITE_URL + path,
         "name": f"{title}: Panama expat guides", "description": intro, "inLanguage": LANG,
         "isPartOf": {"@id": SITE_URL + "/#website"},
         "breadcrumb": {"@id": SITE_URL + path + "#breadcrumb"},
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": f"{SITE_URL}/{s}/",
              "name": text(PAGE_BY_SLUG[s]["h1"])} for i, s in enumerate(slugs)]}},
        breadcrumb([("Home", "/"), (title, path)], path),
    ]
    return layout(path=path, title=f"{title}: Guides for Moving to Panama | {SITE_NAME}",
                  description=intro, body=body, schema=schema, og_image=IMAGES[path]["src"])


def faq_schema(faq, path):
    return {
        "@type": "FAQPage",
        "@id": SITE_URL + path + "#faq",
        "mainEntity": [
            {"@type": "Question", "name": text(q),
             "acceptedAnswer": {"@type": "Answer", "text": text(a)}}
            for q, a in faq
        ],
    }


def section_page(p):
    path = f"/{p['slug']}/"
    p = dict(p)
    p["body"], _ = link_page(path, p["body"])
    p["body"] = insert_inline_guide(p["body"], p["slug"])
    key = SECTION_OF[p["slug"]]
    hub = hub_path(key)
    checked = page_date(p)
    siblings = [s for s in next(sl for k, _, _, sl in SECTIONS if k == key) if s != p["slug"]]
    more_html = "".join(f'<li><a href="/{s}/">{PAGE_BY_SLUG[s]["h1"]}</a></li>' for s in siblings)
    toc = [(h, t) for h, t in __import__("re").findall(r'<h2 id="([^"]+)">(.*?)</h2>', p["body"])]
    toc_html = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    faq_html = "".join(
        f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in p["faq"])
    related = "".join(
        f'<li><a class="card-link" data-sec="{SECTION_OF[s]}" href="/{s}/">{card_img("/" + s + "/")}<span class="card-kicker">{PAGE_BY_SLUG[s]["kicker"]}</span>'
        f'<span class="card-title">{PAGE_BY_SLUG[s]["h1"]}</span></a></li>'
        for s in p["related"])
    body = f"""
<article class="article">
  <div class="wrap article-head">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="{hub}">{SECTION_TITLE[key]}</a></li><li aria-current="page">{p['kicker']}</li></ol></nav>
    <p class="kicker">{p['kicker']}</p>
    <h1>{p['h1']}</h1>
    <p class="lead">{p['lead']}</p>
    <p class="meta">By the Panama Expat Life team &middot; Last checked <time datetime="{checked}">{human_date(checked)}</time></p>
    {'<p class="small">Some links on this page are affiliate links.</p>' if 'rel="sponsored' in p['body'] else ''}
    {figure_html(path)}
  </div>
  <div class="wrap article-grid">
    <aside class="toc" aria-label="On this page">
      <p class="toc-head">On this page</p>
      <ol>{toc_html}<li><a href="#faq">Common questions</a></li></ol>
      {toc_guide_card()}
    </aside>
    <div class="prose">
      {p['body']}
      <section id="faq" class="faq" aria-labelledby="faq-title">
        <h2 id="faq-title">Common questions</h2>
        {faq_html}
      </section>
    </div>
  </div>
  {guide_box(p['slug'])}
  <section class="wrap more-in-section" aria-labelledby="more-title">
    <h2 id="more-title">More in {SECTION_TITLE[key]}</h2>
    <ul class="link-list">{more_html}</ul>
    <p><a href="{hub}">All {SECTION_TITLE[key].lower()} guides &rarr;</a></p>
  </section>
  <section class="wrap related" aria-labelledby="related-title">
    <h2 id="related-title">Keep reading</h2>
    <ul class="cards cards-3">{related}</ul>
  </section>
  {cta_band()}
</article>
"""
    schema = [
        {
            "@type": "Article",
            "@id": SITE_URL + path + "#article",
            "headline": text(p["h1"]),
            "description": text(p["description"]),
            "inLanguage": LANG,
            "dateModified": checked,
            "datePublished": p.get("published", checked),
            "mainEntityOfPage": {"@id": SITE_URL + path + "#webpage"},
            "isPartOf": {"@id": SITE_URL + "/#website"},
            "articleSection": SECTION_TITLE[key],
            "image": IMAGES[path]["src"] if path in IMAGES else SITE_URL + "/og-image.png",
            "author": {"@id": SITE_URL + "/#organization"},
            "publisher": {"@id": SITE_URL + "/#organization"},
            "about": {"@type": "Country", "name": "Panama"},
        },
        {"@type": "WebPage", "@id": SITE_URL + path + "#webpage", "url": SITE_URL + path,
         "name": text(p["h1"]), "isPartOf": {"@id": SITE_URL + "/#website"},
         "breadcrumb": {"@id": SITE_URL + path + "#breadcrumb"}, "inLanguage": LANG},
        breadcrumb([("Home", "/"), (SECTION_TITLE[key], hub), (p["kicker"], path)], path),
        faq_schema(p["faq"], path),
    ]
    return layout(path=path, title=p["title"], description=p["description"], body=body,
                  current=p["slug"], schema=schema, og_type="article",
                  og_image=IMAGES[path]["src"] if path in IMAGES else None)


def cta_band():
    price = f" &middot; {GUIDE_PRICE}" if GUIDE_PRICE else ""
    return f"""
  <section class="cta-band" aria-labelledby="cta-title">
    <div class="wrap cta-inner">
      <div>
        <h2 id="cta-title">Serious about moving? Get the whole plan in one download.</h2>
        <p>Every step, every cost and the lawyers, doctors, movers and tradespeople we actually use, region by region.</p>
      </div>
      <div class="cta-actions">
        <a class="btn" href="{GUIDE_PATH}">Get the relocation guide{price}</a>
        <a class="cta-alt" href="/free-checklist/">Or start with the free checklist</a>
      </div>
    </div>
  </section>"""


GUIDE_HOOKS = {
    "start-here": "Want the whole plan in one place? The guide turns this roadmap into a step-by-step plan, from leaving home to your first year, with a vetted contact for every step.",
    "residency": "The guide names the immigration lawyers we use, by region, with what each one handles, plus how to keep your residency once you have it.",
    "cost-of-living": "The guide has monthly budgets for city, beach and highland living, plus a one-time budget for the move itself.",
    "healthcare": "The guide lists private hospitals and clinics by region with phone numbers, the insurance broker we use, ambulances and air ambulance, and an emergency sheet to print.",
    "money": "The guide covers opening an account, moving large sums, taxes in Panama and at home, and the banks we recommend, with contact details.",
    "moving": "The guide names the movers and the pet relocation company we trust, with what it really costs to bring a pet.",
    "where-to-live": "The guide adds trusted local contacts in each region: lawyers, mechanics, plumbers and electricians, property managers and more.",
    "housing": "The guide's buying section covers title types, due diligence, closing costs, financing and owner financing, with a step-by-step process.",
    "where-to-stay": "Scouting soon? The guide has the full relocation plan, plus local contacts in every area you'll visit.",
    "renting-a-car": "The guide covers buying a car, the dealers and mechanics we use, drivers, buses and domestic flights.",
    "travel-insurance": "The guide covers long-term health insurance, the broker we use and private hospitals in every region.",
    "moving-money": "The guide covers banking, taxes in Panama and at home, and the banks we recommend, with contact details.",
    "phones-and-internet": "The guide lists the internet provider, generator company, mailbox service and tradespeople we use, with contact details.",
    "flying-to-panama": "The guide covers domestic flights and charters, long-distance buses, Uber and driving, with contacts and fares.",
}
from content_new import NEW_HOOKS  # noqa: E402
GUIDE_HOOKS.update(NEW_HOOKS)


def guide_cta(label="See what's inside"):
    if GUIDE_BUY_URL:
        price = f" &middot; {GUIDE_PRICE}" if GUIDE_PRICE else ""
        return f'<a class="btn" href="{GUIDE_BUY_URL}">Get the guide{price}</a>'
    return f'<a class="btn" href="{GUIDE_PATH}">{label}</a>'


def header_cta(path):
    if path == GUIDE_PATH:
        return ""
    price = f" &middot; {GUIDE_PRICE}" if GUIDE_PRICE else ""
    return f'<a class="btn btn-small header-cta" href="{GUIDE_PATH}">Get the guide{price}</a>'


def guide_cover(small=False):
    cls = "guide-cover guide-cover-small" if small else "guide-cover"
    return f"""<div class="{cls}" aria-hidden="true">
      <img src="/brand/logo-round-stamp-512.png" width="96" height="96" alt="">
      <span class="gc-brand">Panama Expat Life</span>
      <span class="gc-title">Relocation Guide</span>
      <span class="gc-sub">Moving to Panama, step by step</span>
      <span class="gc-foot">49 sections &middot; 130+ pages &middot; PDF</span>
    </div>"""


def toc_guide_card():
    price = f" &middot; {GUIDE_PRICE}" if GUIDE_PRICE else ""
    return f"""<div class="toc-guide">
        <p class="toc-guide-title">{GUIDE_NAME}</p>
        <p>Every step, cost and vetted local contact, in one PDF.</p>
        <p><a class="btn btn-small" href="{GUIDE_PATH}">See what's inside{price}</a></p>
      </div>"""


def insert_inline_guide(body, slug):
    """Compact guide box just before the third H2 (or the last one on short pages)."""
    heads = [m.start() for m in re.finditer(r'<h2 id="', body)]
    if len(heads) < 2:
        return body
    at = heads[2] if len(heads) > 3 else heads[-1]
    hook = GUIDE_HOOKS.get(slug, "Every contact, cost and step for moving to Panama, in one download.")
    box = f"""<aside class="guide-inline" aria-label="{GUIDE_NAME}">
      <p class="guide-inline-kicker">From the full guide</p>
      <p>{hook}</p>
      <p><a href="{GUIDE_PATH}">See what's inside the relocation guide &rarr;</a></p>
    </aside>
"""
    return body[:at] + box + body[at:]


def guide_box(slug):
    hook = GUIDE_HOOKS.get(slug, "Every contact, cost and step for moving to Panama, in one download.")
    soon = "" if GUIDE_BUY_URL else ' <span class="guide-soon">Launching soon</span>'
    return f"""
  <aside class="wrap guide-box" aria-label="{GUIDE_NAME}">
    <div class="guide-box-inner">
      {guide_cover(small=True)}
      <div>
        <p class="kicker">The full guide{soon}</p>
        <p class="guide-box-title">{GUIDE_NAME}</p>
        <p>{hook}</p>
        <p class="guide-box-actions">{guide_cta()} <a href="{GUIDE_PATH}">See what's inside</a></p>
      </div>
    </div>
  </aside>"""


GUIDE_SECTIONS = [
    ("Planning the move", ["Why Panama, and the honest trade-offs", "A 12-month move timeline", "Leaving Canada or the US cleanly: tax, pensions, health cover and banks", "Choosing where to live, region by region", "Safety, weather and natural hazards", "Scams that target expats"]),
    ("Residency and legal", ["Residency visas, and how to keep your residency", "Becoming a Panamanian citizen", "The lawyers we use, by region", "Wills and estate planning", "If someone dies in Panama", "Marriage, partners and family law", "Owning a firearm"]),
    ("Money", ["Banking and moving money", "Taxes in Panama", "Working and doing business in Panama", "Cost of living, with monthly budgets", "Budgeting for the move itself"]),
    ("Health", ["Health insurance and the broker we use", "Private hospitals and clinics in every region", "Pharmacies and medications", "Ageing in Panama"]),
    ("Home", ["Housing: scouting before you buy, and renting", "Buying property in Panama: titles, due diligence, escrow, closing costs and financing", "Renting out your home", "Property management", "Hiring household help", "Home and auto insurance", "Home security", "Solar and backup power"]),
    ("The move itself", ["What to bring and what to buy here", "Moving your belongings: pulling, not pushing, your shipment", "Pets", "Driving, Uber, buses and domestic flights", "Travelling from Panama", "Phones, internet and utilities", "Plumbers, electricians and handymen"]),
    ("Settling in", ["Learning Spanish", "Families: schools and kids", "Shopping and daily life", "Community and social life", "Culture and etiquette", "Adjusting to life in Panama", "Your first 30 days"]),
    ("Reference", ["Your yearly calendar", "Common concerns, answered", "A printable emergency sheet", "Your contacts at a glance: every recommended contact in one directory"]),
]


GUIDE_FAQ = [
    ("What format is the guide?", "A PDF you download straight after checkout. It works on a phone, tablet or computer, and you can print the reference pages."),
    ("Is it a subscription?", "No. It's a one-time payment."),
    ("How is it different from this website?", "The website covers the basics for free. The guide adds the step-by-step plan, real budgets and, above all, the named local contacts we use in every region, with phone numbers."),
    ("Does it cover my region?", "Yes. It covers every area where expats commonly live, from Panama City and the Pacific beaches to Boquete, Volc&aacute;n, the Azuero Peninsula, Santa Catalina and Bocas del Toro."),
    ("Is this legal or tax advice?", "No. It's general information written by people who live here. For your own residency, tax or legal matters, use a qualified professional; the guide tells you who we use."),
]


def guide_page():
    groups = "".join(
        f'<section class="check-group" aria-labelledby="g-{i}"><h3 id="g-{i}">{name}</h3><ul>'
        + "".join(f"<li>{x}</li>" for x in items) + "</ul></section>"
        for i, (name, items) in enumerate(GUIDE_SECTIONS))
    if GUIDE_BUY_URL:
        buy = f"""<div class="signup buy-box"><p><strong>Available now{(' for ' + GUIDE_PRICE) if GUIDE_PRICE else ''}.</strong> One-time payment, instant PDF download after checkout.</p><p>{guide_cta()}</p><p class="small">Secure checkout by Polar. Cards accepted.</p></div>"""
    elif KIT_FORM_ID:
        buy = f"""
      <form class="signup" action="https://app.kit.com/forms/{KIT_FORM_ID}/subscriptions" method="post">
        <label for="g-email">The guide launches soon. Get an email the day it's out.</label>
        <div class="signup-row">
          <input id="g-name" name="fields[first_name]" type="text" autocomplete="given-name" placeholder="First name" aria-label="First name">
          <input id="g-email" name="email_address" type="email" autocomplete="email" required placeholder="you@example.com">
          <button class="btn" type="submit">Tell me when it's out</button>
        </div>
        <p class="small">You'll also get our free move checklist and new guides. Unsubscribe any time. See our <a href="/privacy/">privacy policy</a>.</p>
      </form>"""
    else:
        buy = '<div class="signup signup-soon"><p><strong>Launching soon.</strong></p></div>'
    body = f"""
<article class="article">
  <div class="wrap article-head">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">The relocation guide</li></ol></nav>
    <p class="kicker">The full guide</p>
    <div class="sales-head">
      <div>
        <h1>{GUIDE_NAME}</h1>
        <p class="lead">Everything you need to move to Panama, in one download: a step-by-step plan from leaving home to your first year, the real costs, and the lawyers, doctors, brokers, movers and tradespeople we actually use, with their phone numbers.</p>
        <ul class="sales-facts"><li>49 sections</li><li>130+ pages</li><li>Every region</li><li>Instant PDF</li></ul>
        {buy}
      </div>
      {guide_cover()}
    </div>
  </div>
  <div class="wrap prose prose-narrow">
    <h2 id="why">Why a paid guide?</h2>
    <p>This website covers the basics for free. The guide is what we'd hand a friend who's serious about moving: 49 sections and more than 130 pages, written by a team that lives in Panama City, Pedas&iacute;, Boquete and beyond.</p>
    <ul>
      <li><strong>Vetted local contacts in every chapter.</strong> Lawyers by region and specialty, the health insurance broker we use, private hospitals with phone numbers, movers, a pet relocation company, car dealers, mechanics, drivers, architects, property managers, plumbers, electricians and more.</li>
      <li><strong>Real numbers.</strong> Monthly budgets for city, beach and highland living, a one-time moving budget, closing costs, taxes, bus fares and domestic flight prices.</li>
      <li><strong>The parts other guides skip.</strong> Leaving Canada or the US cleanly, wills and probate, hiring household help legally, keeping your residency, ageing in Panama and adjusting to life here.</li>
      <li><strong>Reference pages you'll keep using:</strong> a yearly calendar, a printable emergency sheet and a directory of every contact in the guide.</li>
    </ul>
  </div>
  <div class="wrap">
    <h2 id="contents">What's inside</h2>
    <div class="checklist">{groups}</div>
  </div>
  <div class="wrap prose prose-narrow">
    <h2 id="who">Who it's for</h2>
    <ul>
      <li>You're planning a move to Panama in the next year or two and want one plan to follow, not fifty browser tabs.</li>
      <li>You want names and numbers you can call, not just "find a good lawyer".</li>
      <li>You're still choosing between regions and want the honest trade-offs before a scouting trip.</li>
    </ul>
    <h2 id="guide-faq">Common questions</h2>
    {"".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in GUIDE_FAQ)}
    {buy}
  </div>
  <div class="wrap">
    <p class="small">Information checked in {LAST_CHECKED_HUMAN}. General information, not legal, tax, immigration or medical advice. Our team is affiliated with Panama Properties, a licensed Panamanian real estate brokerage; see our <a href="/about/#disclosure">disclosure</a>.</p>
  </div>
</article>
"""
    schema = [{"@type": "WebPage", "@id": SITE_URL + GUIDE_PATH + "#webpage", "url": SITE_URL + GUIDE_PATH,
               "name": GUIDE_NAME, "isPartOf": {"@id": SITE_URL + "/#website"},
               "about": {"@type": "Country", "name": "Panama"}},
              breadcrumb([("Home", "/"), ("The relocation guide", GUIDE_PATH)]),
              faq_schema(GUIDE_FAQ, GUIDE_PATH)]
    if GUIDE_BUY_URL and GUIDE_PRICE:
        schema.append({"@type": "Product", "@id": SITE_URL + GUIDE_PATH + "#product", "name": GUIDE_NAME,
                       "description": "Downloadable PDF guide to moving to Panama, with vetted local contacts in every region.",
                       "image": [SITE_URL + "/relocation-guide-cover.png"],
                       "brand": {"@type": "Brand", "name": "Panama Expat Life"},
                       "offers": {"@type": "Offer", "price": GUIDE_PRICE.replace("US$", ""), "priceCurrency": "USD",
                                  "availability": "https://schema.org/InStock", "url": SITE_URL + GUIDE_PATH}})
    return layout(path=GUIDE_PATH, title=f"{GUIDE_NAME}: Moving to Panama, Step by Step",
                  description="A complete, downloadable guide to moving to Panama: step-by-step plan, real costs, and the vetted lawyers, doctors, movers and local contacts we use in every region.",
                  body=body, schema=schema)


def home_page():
    def card(s):
        p = PAGE_BY_SLUG[s]
        return (f'<li><a class="card-link" data-sec="{SECTION_OF[s]}" href="/{s}/">{card_img("/" + s + "/")}<span class="card-kicker">{p["kicker"]}</span>'
                f'<span class="card-title">{p["h1"]}</span><span class="card-text">{p["description"]}</span></a></li>')
    groups = "".join(
        f'<section class="band" data-sec="{k}" aria-labelledby="g-{k}"><div class="wrap"><h2 id="g-{k}"><a href="{hub_path(k)}">{t}</a></h2>'
        f'<ul class="cards">' + "".join(card(s) for s in slugs[:6]) + "</ul>"
        + (f'<p class="all"><a href="{hub_path(k)}">All {len(slugs)} {t.lower()} guides &rarr;</a></p>' if len(slugs) > 6 else "")
        + "</div></section>"
        for k, t, _, slugs in SECTIONS)

    hero = photo_hero("/", 'The practical guide to Panama', 'Moving to Panama, explained by people who live here',
                      'Residency, cost of living, healthcare, banking, pets and where to live, in plain English. Honest about the good and the hard parts, and checked against current rules.',
                      f'<p class="hero-actions"><a class="btn" href="{GUIDE_PATH}">Get the relocation guide{(" &middot; " + GUIDE_PRICE) if GUIDE_PRICE else ""}</a> <a class="btn btn-ghost" href="/start-here/">Start here, free</a></p>')
    body = f"""
{hero}

<section class="wrap answer" aria-labelledby="quick-title">
  <h2 id="quick-title">Moving to Panama in one paragraph</h2>
  <p>Panama uses the US dollar, has one of the region's more accessible retiree visas (the Pensionado, for a lifetime pension of about US$1,000 a month), and offers a choice of climates within a few hours' drive: hot cities and beaches, and cool mountain towns like Boquete. Most successful movers visit first, choose a region, pick a residency route with their own lawyer, arrange health insurance and banking early, and spend one to three weeks living in each area on their shortlist before buying.</p>
</section>

<section class="wrap guide-feature" aria-labelledby="gf-title">
  {guide_cover()}
  <div>
    <p class="kicker">The full relocation guide</p>
    <h2 id="gf-title">The whole move, in one download</h2>
    <p>This website covers the basics for free. The guide is what we'd hand a friend who's serious about moving.</p>
    <ul>
      <li><strong>A step-by-step plan</strong> from twelve months out to your first year here.</li>
      <li><strong>Real numbers:</strong> monthly budgets for city, beach and highland living, plus the cost of the move.</li>
      <li><strong>The contacts we use</strong> in every region: lawyers, insurance broker, hospitals, movers, mechanics and tradespeople, with phone numbers.</li>
    </ul>
    <p class="guide-box-actions">{guide_cta()} <a href="{GUIDE_PATH}">See what's inside</a></p>
  </div>
</section>

{groups}

<section class="wrap regions-teaser" aria-labelledby="regions-title">
  <div class="split">
    <div>
      <h2 id="regions-title">Every expat region, not just the famous ones</h2>
      <p>From Panama City and Coronado to Boquete, Volc&aacute;n, Pedas&iacute;, Las Tablas, Santa Catalina and Bocas del Toro, we cover where expats actually live, with the trade-offs nobody puts in the brochure.</p>
      <p><a href="/where-to-live/">Compare the nine regions &rarr;</a></p>
    </div>
    <ul class="pill-list" aria-label="Regions covered">
      <li>Panama City</li><li>Pacific beaches</li><li>El Valle</li><li>Chiriqu&iacute; highlands</li><li>Chiriqu&iacute; coast</li><li>Azuero Peninsula</li><li>Veraguas coast</li><li>Caribbean</li><li>Islands</li>
    </ul>
  </div>
</section>
{cta_band()}
"""
    schema = [{"@type": "WebPage", "@id": SITE_URL + "/#webpage", "url": SITE_URL + "/",
               "name": SITE_NAME, "isPartOf": {"@id": SITE_URL + "/#website"},
               "about": {"@type": "Country", "name": "Panama"}, "dateModified": LAST_CHECKED}]
    return layout(path="/", title="Panama Expat Life: Practical Guide to Moving to and Living in Panama",
                  description="Practical, local guidance for moving to and living in Panama: residency visas, cost of living, healthcare, banking, pets and the best places to live.",
                  body=body, schema=schema)


def checklist_page():
    groups = "".join(
        f'<section class="check-group" aria-labelledby="cl-{i}"><h2 id="cl-{i}">{when}</h2><ul class="checks">'
        + "".join(f"<li>{item}</li>" for item in items) + "</ul></section>"
        for i, (when, items) in enumerate(CHECKLIST))
    if KIT_FORM_ID:
        form = f"""
      <form class="signup" action="https://app.kit.com/forms/{KIT_FORM_ID}/subscriptions" method="post">
        <label for="first-name">Get the printable checklist by email</label>
        <div class="signup-row">
          <input id="first-name" name="fields[first_name]" type="text" autocomplete="given-name" placeholder="First name" aria-label="First name">
          <input id="email" name="email_address" type="email" autocomplete="email" required placeholder="you@example.com">
          <button class="btn" type="submit">Send me the checklist</button>
        </div>
        <p class="small">We'll email you the printable checklist and our new guides. Unsubscribe any time. See our <a href="/privacy/">privacy policy</a>.</p>
      </form>"""
    else:
        form = """
      <div class="signup signup-soon">
        <p><strong>Email sign-up opens soon.</strong> The full checklist is below, free to read and print now.</p>
      </div>"""
    body = f"""
<article class="article">
  <div class="wrap article-head">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">Free checklist</li></ol></nav>
    <p class="kicker">Free checklist</p>
    <h1>The Panama move checklist</h1>
    <p class="lead">A month-by-month timeline for moving to Panama, from your scouting trip twelve months out to your first week in the country. Get the printable version and new guides by email, or read the whole checklist right here.</p>
    <p class="small">Some links on this page are affiliate links.</p>
    {form}
  </div>
  <div class="wrap checklist">
    {groups}
    <p class="small">General information only. Your lawyer's document list for your residency route takes priority over this checklist.</p>
  </div>
  {guide_box("free-checklist")}
</article>
"""
    schema = [{
        "@type": "HowTo",
        "name": "How to move to Panama: a month-by-month checklist",
        "description": "A timeline for moving to Panama from twelve months before the move to the first week in the country.",
        "inLanguage": LANG,
        "step": [{"@type": "HowToSection", "name": when,
                  "itemListElement": [{"@type": "HowToStep", "text": text(it)} for it in items]}
                 for when, items in CHECKLIST],
    }, breadcrumb([("Home", "/"), ("Free checklist", "/free-checklist/")])]
    return layout(path="/free-checklist/", title="Free Panama Move Checklist: Month-by-Month Timeline | Panama Expat Life",
                  description="A free month-by-month checklist for moving to Panama: residency documents, pets, banking, health insurance, shipping and your first week.",
                  body=body, schema=schema)


def about_page():
    body = f"""
<article class="article">
  <div class="wrap article-head">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">About</li></ol></nav>
    <p class="kicker">About</p>
    <h1>About Panama Expat Life</h1>
    <p class="lead">Panama Expat Life is a practical guide to moving to and living in Panama, written by a team that lives and works in Panama City, Pedas&iacute;, Boquete and beyond.</p>
  </div>
  <div class="wrap prose prose-narrow">
    <h2 id="why">Why we built it</h2>
    <p>Most information about moving to Panama is either years out of date or written to sell something. We wanted one place that covers every region where expats actually live, is honest about the hard parts, and is checked against the current rules.</p>

    <h2 id="standards">Editorial standards</h2>
    <ul>
      <li>Every guide shows the date it was last checked.</li>
      <li>Rules that change often, such as residency requirements, are re-checked regularly against current published guidance and flagged clearly on the page.</li>
      <li>We say when something is uncertain, and point you to a lawyer, doctor or tax adviser when a decision needs one.</li>
      <li>Partners never pay to change what a guide says.</li>
    </ul>

    <h2 id="disclosure">Disclosure</h2>
    <p>Panama Expat Life is run by a team affiliated with <a href="{PANAMA_PROPERTIES_URL}" rel="noopener">Panama Properties</a>, a licensed Panamanian real estate brokerage that represents buyers. Where a guide mentions buying property, we may point readers to Panama Properties.</p>
    <p>Some links on this site are referral partnerships with businesses such as lawyers, insurance brokers, movers and currency transfer services. If you use them, we may receive a fee, at no extra cost to you. We only list businesses we have vetted.</p>
    <p>Nothing on this site is legal, tax, immigration, financial or medical advice. Always confirm important decisions with a qualified professional.</p>
  </div>
</article>
"""
    schema = [{"@type": "AboutPage", "url": SITE_URL + "/about/", "name": "About Panama Expat Life",
               "about": {"@id": SITE_URL + "/#organization"}},
              breadcrumb([("Home", "/"), ("About", "/about/")])]
    return layout(path="/about/", title="About Panama Expat Life: Who We Are and Our Disclosure",
                  description="Who runs Panama Expat Life, how we keep guides current, and our disclosure about affiliations and referral partners.",
                  body=body, schema=schema)


def privacy_page():
    body = """
<article class="article">
  <div class="wrap article-head">
    <p class="kicker">Privacy</p>
    <h1>Privacy policy</h1>
    <p class="meta">Last updated <time datetime="2026-10-27">October 2026</time></p>
  </div>
  <div class="wrap prose prose-narrow">
    <p>This site does not use cookies, tracking scripts or advertising networks.</p>
    <h2 id="email">Email sign-up</h2>
    <p>If you sign up for the checklist, your email address is stored by our email provider, Kit, and used only to send you the checklist and occasional new guides. Every email includes an unsubscribe link, and you can ask us to delete your details at any time.</p>
    <h2 id="logs">Server logs</h2>
    <p>Our hosting provider, Cloudflare, may keep standard technical logs (such as IP addresses) for security and performance.</p>
    <h2 id="photos">Photos</h2>
    <p>Photos on our guides are freely licensed images from Wikimedia Commons, credited under each photo and on our <a href="/photo-credits/">photo credits page</a>. They load from Wikimedia's servers, which may log standard technical data such as your IP address under the <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy" rel="noopener" target="_blank">Wikimedia privacy policy</a>.</p>
    <h2 id="links">Links to other sites</h2>
    <p>Partner and other external sites have their own privacy policies.</p>
  </div>
</article>
"""
    return layout(path="/privacy/", title="Privacy Policy | Panama Expat Life",
                  description="How Panama Expat Life handles your information: no cookies or tracking, and email sign-ups held by Kit.",
                  body=body)


def credits_page():
    body = f"""
<article class="article">
  <div class="wrap article-head">
    <p class="kicker">Photos</p>
    <h1>Photo credits</h1>
  </div>
  <div class="wrap prose prose-narrow">{credits_html()}</div>
</article>
"""
    return layout(path="/photo-credits/", title="Photo Credits | Panama Expat Life",
                  description="Photographers and licences for the photos used on Panama Expat Life.", body=body)


def not_found_page():
    body = """
<section class="wrap article-head notfound">
  <p class="kicker">Page not found</p>
  <h1>We couldn't find that page</h1>
  <p class="lead">It may have moved. Try one of the guides below, or <a href="/">go to the home page</a>.</p>
  <ul class="footer-links">""" + "".join(f'<li><a href="/{s}/">{l}</a></li>' for s, l in NAV) + """</ul>
</section>"""
    return layout(path="/404.html", title="Page not found | Panama Expat Life",
                  description="The page you were looking for could not be found.", body=body, noindex=True)


def sitemap(paths):
    dates = {f"/{p['slug']}/": page_date(p) for p in PAGES}
    newest = max(dates.values())
    urls = "".join(f"<url><loc>{SITE_URL}{p}</loc><lastmod>{dates.get(p, newest)}</lastmod></url>" for p in paths)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'


ROBOTS = f"""# Panama Expat Life welcomes search engines and AI answer engines.
User-agent: *
Allow: /

# AI crawlers and answer engines (explicitly allowed)
User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: Bingbot
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
"""


def llms_txt():
    lines = [f"# {SITE_NAME}", "", f"> {SITE_TAGLINE}. General information, last checked {LAST_CHECKED_HUMAN}; "
             "not legal, tax, immigration or medical advice.", "",
             "Run by a team affiliated with Panama Properties, a licensed Panamanian real estate brokerage.", "",
             "## Guides", ""]
    for p in PAGES:
        lines.append(f"- [{text(p['h1'])}]({SITE_URL}/{p['slug']}/): {text(p['lead'])}")
    lines += ["", "## Other", "",
              f"- [{GUIDE_NAME}]({SITE_URL}{GUIDE_PATH}): complete downloadable relocation guide with vetted local contacts in every region",
              f"- [Free Panama move checklist]({SITE_URL}/free-checklist/): month-by-month moving timeline",
              f"- [About and disclosure]({SITE_URL}/about/)", ""]
    return "\n".join(lines)


HEADERS = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  X-Frame-Options: SAMEORIGIN

/style.css
  Cache-Control: public, max-age=86400

/*.svg
  Cache-Control: public, max-age=86400

/downloads/*
  X-Robots-Tag: noindex
  Cache-Control: public, max-age=86400
"""


def write(rel, content):
    if str(rel).endswith(".html"):
        content = tracking.tag_html(content, "pel", str(rel))
    f = OUT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in STATIC.iterdir():
        if f.is_dir():
            shutil.copytree(f, OUT / f.name)
        else:
            shutil.copy(f, OUT / f.name)

    paths = ["/"]
    write("index.html", home_page())
    for p in PAGES:
        write(f"{p['slug']}/index.html", section_page(p))
        paths.append(f"/{p['slug']}/")
    missing = [p["slug"] for p in PAGES if p["slug"] not in SECTION_OF]
    assert not missing, f"pages without a section: {missing}"
    for key, title, intro, slugs in SECTIONS:
        write(f"guides/{key}/index.html", hub_page(key, title, intro, slugs))
        paths.append(hub_path(key))
    write("relocation-guide/index.html", guide_page()); paths.append(GUIDE_PATH)
    write("free-checklist/index.html", checklist_page()); paths.append("/free-checklist/")
    write("about/index.html", about_page()); paths.append("/about/")
    write("privacy/index.html", privacy_page()); paths.append("/privacy/")
    write("photo-credits/index.html", credits_page()); paths.append("/photo-credits/")
    write("404.html", not_found_page())
    write("sitemap.xml", sitemap(paths))
    write("robots.txt", ROBOTS)
    write("llms.txt", llms_txt())
    write("_headers", HEADERS)
    print(f"Built {len(paths)} pages into {OUT}")
    tracking.finish()


if __name__ == "__main__":
    main()
