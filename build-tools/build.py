#!/usr/bin/env python3
"""Build the AOMIT static site from content/*.md into dist/ (Cloudflare static assets)."""
import html, pathlib, re, shutil, sys, datetime, math, hashlib
import markdown

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SRC, DIST, ASSETS = ROOT / "content", ROOT / "dist", pathlib.Path(__file__).parent / "assets"
SITE = "https://www.aomit.tech"
NAV = [("Home", "/home"), ("Blogs", "/blogs"), ("Guides", "/guides"), ("IT Consulting", "/it-consulting"), ("Bio", "/bio")]
PODCAST = ("Insights into Advanced Wireless Network Planning", "https://www.buzzsprout.com/2127872/episodes/15829564")
TOPICS = {  # slug -> topic (drives colour, filter chips)
    "migration-to-6ghz": "Wireless", "navigating-the-landscape-of-licensing": "Strategy",
    "enterprise-wireless-security-concerns": "Security", "Evolving-into-a-Proactive-NOC": "Operations",
    "the-art-of-wireless-design": "Wireless", "wifi-6e-advancement": "Wireless", "wifi-for-beginners": "Wireless",
    "wireless-location-services": "Wireless", "networking-as-a-career": "Career",
    "enterprise-rf-settings": "Wireless", "fortigate-ssl-vpn-configuration": "Security",
    "fortigate-saml-ssl-vpn-setup": "Security", "palo-alto-software-upgrade-stand-alone": "Security",
    "palo-alto-software-upgrade-ha": "Security",
}
e = html.escape
VER = hashlib.sha1(b"".join(f.read_bytes() for f in sorted((pathlib.Path(__file__).parent / "assets").iterdir()))).hexdigest()[:10]

def load(path):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", path.read_text(), re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":"); meta[k.strip()] = v.strip()
    meta["order"] = int(meta.get("order", 99))
    meta["slug"] = meta.get("slug_alias") or path.stem
    meta["body"] = m.group(2)
    meta["topic"] = TOPICS.get(meta["slug"], "Strategy")
    words = len(re.findall(r"\w+", meta["body"]))
    meta["mins"] = max(1, math.ceil(words / 230))
    return meta

def render(text):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
    out = md.convert(text)
    flat = []
    def walk(ts):
        for t in ts:
            if t["level"] <= 3: flat.append((t["id"], t["name"]))
            walk(t.get("children", []))
    walk(md.toc_tokens)
    return out, flat

LOGO = f'<img src="/assets/logo-mark.png?v={VER}" width="26" height="26" alt="">'
ARROW = '<span class="go" aria-hidden="true">→</span>'

def page(title, desc, path, body):
    links = "".join(
        f'<a href="{u}"{" aria-current=page" if path == u or (u != "/home" and path.startswith(u + "/")) else ""}>{n}</a>' for n, u in NAV)
    canon = SITE + path
    return f"""<!doctype html>
<html lang="en" class="no-js"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)} | AOMIT</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#fbfbfd" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:type" content="website"><meta property="og:site_name" content="AOMIT">
<link rel="icon" href="/assets/favicon.png?v={VER}" type="image/png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v={VER}"><meta property="og:image" content="https://www.aomit.tech/assets/logo-full.png">
<link rel="stylesheet" href="/assets/site.css?v={VER}">
<script defer src="/assets/site.js?v={VER}"></script>
</head><body>
<a class="skip" href="#content">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<header class="nav"><div class="nav-in">
<a class="brand" href="/home" aria-label="AOMIT home">{LOGO}<span>AOMIT</span></a>
<button class="menu-btn" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
<nav class="links" aria-label="Main">{links}</nav></div></header>
<main id="content">{body}</main>
<footer class="foot"><div class="foot-in">
<picture class="foot-logo"><source srcset="/assets/logo-full-dark.png?v={VER}" media="(prefers-color-scheme: dark)"><img src="/assets/logo-full.png?v={VER}" width="911" height="227" alt="AOMIT: No BS to it"></picture>
<div><a href="https://www.linkedin.com/in/aomarquedant/" rel="noopener">LinkedIn</a><a href="https://www.buymeacoffee.com/0AK13Y" rel="noopener">Buy me a coffee</a><a href="mailto:oakley@aomit.tech">oakley@aomit.tech</a></div>
<div class="copy-line">© {datetime.date.today().year} AOMIT · Advance &amp; OptiMize IT</div>
</div></footer></body></html>
"""

def tile(href, m, extra="", label=None):
    t = m["topic"]
    return (f'<a class="tile t-{t.lower()} reveal {extra}" href="{href}" data-topic="{t.lower()}"><span class="glow"></span><span class="art"></span>'
            f'<span class="tag">{label or t}</span><h3>{e(m.get("nav_title") or m["title"])}</h3><p>{e(m["summary"])}</p>'
            f'<span class="meta"><span>{m["mins"]} min read</span>{ARROW}</span></a>')

def podcast_tile(extra=""):
    return (f'<a class="tile t-podcast reveal {extra}" href="{PODCAST[1]}" rel="noopener"><span class="glow"></span><span class="art"></span>'
            f'<span class="tag">Podcast</span><h3>{e(PODCAST[0])}</h3><p>A conversation on planning advanced wireless networks, from survey to design.</p>'
            f'<span class="meta"><span>Listen on Buzzsprout</span>{ARROW}</span></a>')

def write(path, content):
    out = DIST / "404.html" if path == "/404" else DIST / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(content)

def article(sec, m, prev, nxt):
    body, toc = render(m["body"])
    toc_html = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in toc)
    kind = "Guide" if sec == "guides" else "Blog"
    pager = ""
    if prev: pager += f'<a class="prev" href="/{sec}/{prev["slug"]}"><small>← Previous</small><b>{e(prev.get("nav_title") or prev["title"])}</b></a>'
    if nxt: pager += f'<a class="next" href="/{sec}/{nxt["slug"]}"><small>Next →</small><b>{e(nxt.get("nav_title") or nxt["title"])}</b></a>'
    return f"""
<header class="art-hero"><span class="orb a"></span><span class="orb b"></span>
<span class="eyebrow reveal">{kind} · {m["topic"]}</span>
<h1 class="reveal d1">{e(m["title"])}</h1>
<p class="reveal d2">{e(m["summary"])}</p>
<div class="art-meta reveal d3"><span>{m["mins"]} min read</span><span>·</span><span>Oakley Marquedant</span></div>
</header>
<div class="art-layout">
<article class="prose" data-article>{body}<nav class="pager" aria-label="More">{pager}</nav></article>
{f'<aside class="toc" aria-label="On this page"><b>On this page</b>{toc_html}</aside>' if len(toc) > 1 else ''}
</div>"""

def index_page(sec, label, intro, items, extra_first=""):
    topics = sorted({m["topic"] for m in items})
    chips = '<button class="chip" data-topic="all" aria-pressed="true">All</button>' + "".join(
        f'<button class="chip" data-topic="{t.lower()}" aria-pressed="false">{t}</button>' for t in topics)
    tiles = extra_first + "".join(tile(f"/{sec}/{m['slug']}", m, f"d{i % 3}") for i, m in enumerate(items))
    return f"""
<header class="page-hero"><h1 class="reveal"><span class="grad">{label}.</span></h1><p class="reveal d1">{intro}</p>
<div class="filters reveal d2" role="group" aria-label="Filter by topic">{chips}</div>
<input class="search reveal d2" type="search" placeholder="Search {label.lower()}" aria-label="Search {label.lower()}">
</header>
<section class="block" style="padding-top:30px"><div class="wrap"><div class="grid" data-filter-grid>{tiles}</div>
<p class="empty">Nothing matches that yet.</p></div></section>"""

def home(blogs, guides):
    by = {m["slug"]: m for m in blogs}
    featured = [podcast_tile()] + [tile(f"/blogs/{s}", by[s]) for s in
        ("migration-to-6ghz", "Evolving-into-a-Proactive-NOC", "wifi-6e-advancement", "enterprise-wireless-security-concerns", "the-art-of-wireless-design", "networking-as-a-career")]
    statement = "Real-world networking, written by an engineer who deploys it. Wireless, security and operations, explained plainly. No hype. No filler. No BS to IT."
    words = " ".join(f'<span class="w">{e(w)}</span>' for w in statement.split())
    gtiles = "".join(tile(f"/guides/{m['slug']}", m, f"d{i % 3}", "Guide") for i, m in enumerate(guides[:3]))
    return f"""
<section class="hero"><span class="orb a"></span><span class="orb b"></span><span class="orb c"></span>
<div class="hero-inner">
<picture class="hero-logo reveal"><source srcset="/assets/logo-full-dark.png?v={VER}" media="(prefers-color-scheme: dark)"><img src="/assets/logo-full.png?v={VER}" width="911" height="227" alt="AOMIT: No BS to it"></picture>
<h1 class="display reveal d1">Advance &amp; <span class="grad">OptiMize</span> IT.</h1>
<p class="sub reveal d2">Enterprise wireless, network security and operations, explained by someone who builds it.</p>
<div class="btns reveal d3"><a class="btn primary" href="/blogs">Read the blog</a><a class="btn ghost" href="/guides">Browse guides ›</a></div>
</div><span class="cue" aria-hidden="true"></span></section>

<section class="block"><p class="statement">{words}</p></section>

<section class="block tint" style="padding-left:0;padding-right:0">
<div data-rail>
<div class="rail-head"><div><h2 class="headline reveal">Latest thinking.</h2><p class="lede reveal d1">Articles and a podcast on where enterprise networking is going.</p></div>
<div class="rail-ctrl"><button type="button" aria-label="Previous">‹</button><button type="button" aria-label="Next">›</button></div></div>
<div class="rail">{"".join(featured)}</div></div></section>

<section class="block dark"><div class="wrap center">
<h2 class="headline reveal">Built from the field.</h2>
<p class="lede muted reveal d1">Everything here comes from real deployments, upgrades and troubleshooting, not vendor slideware.</p>
<div class="stats">
<div class="stat reveal"><b data-count="{len(blogs)}">{len(blogs)}</b><span>in-depth articles</span></div>
<div class="stat reveal d1"><b data-count="{len(guides)}">{len(guides)}</b><span>step-by-step guides</span></div>
<div class="stat reveal d2"><b>2.4 · 5 · 6</b><span>GHz bands covered</span></div>
</div></div></section>

<section class="block"><div class="wrap">
<h2 class="headline reveal">Guides that just work.</h2>
<p class="lede reveal d1" style="margin-bottom:44px">Copy-ready configs and upgrade runbooks for FortiGate, Palo Alto and enterprise RF.</p>
<div class="grid">{gtiles}</div>
<p class="reveal" style="margin-top:34px"><a class="btn ghost" href="/guides">See all guides ›</a></p>
</div></section>

<section class="block tint"><div class="wrap split">
<div><h2 class="headline reveal">Need a hand?</h2>
<p class="lede reveal d1">Network design, wireless and security consulting, tailored to what your business actually needs.</p>
<div class="btns reveal d2" style="justify-content:flex-start"><a class="btn primary" href="/it-consulting">IT consulting</a><a class="btn ghost" href="mailto:oakley@aomit.tech">Email me ›</a></div></div>
<div class="panel reveal d2"><ol><li>Align infrastructure with business goals</li><li>Design and optimize secure networks</li><li>Deliver reliable, high-performance wireless</li></ol></div>
</div></section>"""

def simple(m):
    body, _ = render(m["body"])
    return f"""<header class="page-hero"><h1 class="reveal"><span class="grad">{e(m["title"])}.</span></h1><p class="reveal d1">{e(m["summary"])}</p></header>
<div class="simple"><article class="prose reveal d2">{body}</article></div>"""

def consulting():
    cards = [("Strategy", "strategy", "Align IT infrastructure with business goals for scalability and success."),
             ("Networking", "security", "Design, implement and optimize robust, secure networks tailored to your needs."),
             ("Wireless", "wireless", "Reliable, high-performance wireless that supports your operations seamlessly.")]
    t = "".join(f'<div class="tile t-{c} reveal d{i}"><span class="glow"></span><span class="art"></span><span class="tag">{n}</span><p style="margin-top:14px;font-size:19px;color:var(--ink)">{d}</p></div>'
                for i, (n, c, d) in enumerate(cards))
    return f"""<header class="page-hero"><h1 class="reveal"><span class="grad">IT Consulting.</span></h1>
<p class="reveal d1">Need help or have questions? Let's build something that works.</p></header>
<section class="block" style="padding-top:20px"><div class="wrap"><div class="grid">{t}</div>
<div class="center" style="margin-top:70px"><h2 class="headline reveal">Let's talk.</h2>
<div class="btns reveal d1"><a class="btn primary" href="mailto:oakley@aomit.tech">oakley@aomit.tech</a><a class="btn ghost" href="https://www.linkedin.com/in/aomarquedant/" rel="noopener">LinkedIn ›</a></div></div>
</div></section>"""

def main():
    if DIST.exists(): shutil.rmtree(DIST)
    (DIST / "assets").mkdir(parents=True)
    for f in ASSETS.iterdir(): shutil.copy(f, DIST / "assets" / f.name)
    urls = ["/home"]
    secs = {"blogs": ("Blogs", "Field notes on wireless, security and running modern networks."),
            "guides": ("Guides", "Step-by-step configuration and upgrade runbooks.")}
    items = {s: sorted((load(p) for p in (SRC / s).glob("*.md")), key=lambda m: m["order"]) for s in secs}
    for sec, (label, intro) in secs.items():
        lst = items[sec]
        for i, m in enumerate(lst):
            path = f"/{sec}/{m['slug']}"
            write(path, page(m["title"], m["summary"], path,
                             article(sec, m, lst[i - 1] if i else None, lst[i + 1] if i + 1 < len(lst) else None)))
            urls.append(path)
        write(f"/{sec}", page(label, intro, f"/{sec}", index_page(sec, label, intro, lst, podcast_tile() if sec == "blogs" else "")))
        urls.append(f"/{sec}")
    for p in (SRC / "pages").glob("*.md"):
        m = load(p); path = f"/{m['slug']}"
        write(path, page(m["title"], m["summary"], path, consulting() if m["slug"] == "it-consulting" else simple(m)))
        urls.append(path)
    write("/home", page("Home", "AOMIT: practical writing on enterprise wireless, network security and IT operations. No BS to IT.", "/home", home(items["blogs"], items["guides"])))
    write("/404", page("Page not found", "Page not found", "/404",
        '<header class="page-hero" style="min-height:70vh"><h1><span class="grad">Lost signal.</span></h1><p>That page moved or never existed.</p><div class="btns"><a class="btn primary" href="/home">Go home</a><a class="btn ghost" href="/blogs">Read the blog ›</a></div></header>'))
    (DIST / "_redirects").write_text("/ /home 301\n/index.html /home 301\n")
    (DIST / "_headers").write_text("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n")
    today = datetime.date.today().isoformat()
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print(f"built {len(urls)} pages into {DIST}")

main()
