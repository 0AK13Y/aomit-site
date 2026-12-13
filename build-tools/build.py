#!/usr/bin/env python3
"""Build the AOMIT static site from content/*.md into dist/ (Cloudflare Pages ready)."""
import html, pathlib, re, shutil, sys, datetime
import markdown

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SRC, DIST = ROOT / "content", ROOT / "dist"
SITE = "https://www.aomit.tech"
NAV = [("Home", "/home"), ("Blogs", "/blogs"), ("Guides", "/guides"), ("IT Consulting", "/it-consulting"), ("Bio", "/bio")]
PODCAST = ("Insights into Advanced Wireless Network Planning", "https://www.buzzsprout.com/2127872/episodes/15829564")

def load(path):
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    meta["order"] = int(meta.get("order", 99))
    meta["slug"] = meta.get("slug_alias") or path.stem
    meta["body"] = m.group(2)
    return meta

def md(text):
    return markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "sane_lists"])

CSS = """
:root{--bg:#f6f6f4;--card:#fff;--ink:#16181d;--muted:#5b616e;--line:#e3e3df;--accent:#e8453c;--accent2:#f2a33a;--code:#0f1115;--codeink:#e6e6e6;--max:760px}
@media (prefers-color-scheme:dark){:root{--bg:#0f1115;--card:#171a21;--ink:#ececec;--muted:#a3a9b6;--line:#2a2e38;--code:#0a0c10}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--accent)}a:hover{text-decoration:none}
.skip{position:absolute;left:-999px}.skip:focus{left:8px;top:8px;background:var(--card);padding:6px 10px;z-index:9}
header.top{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar{max-width:1100px;margin:0 auto;display:flex;align-items:center;gap:16px;padding:10px 16px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink)}
.brand b{font:800 22px/1 "Oswald","Arial Narrow",system-ui,sans-serif;letter-spacing:.04em}
.brand small{display:block;font-size:10px;letter-spacing:.18em;color:var(--muted)}
nav.main{margin-left:auto;display:flex;gap:4px;flex-wrap:wrap}
nav.main a{color:var(--ink);text-decoration:none;padding:6px 10px;border-radius:6px;font-size:15px}
nav.main a[aria-current]{background:var(--ink);color:var(--bg)}
.hero{background:linear-gradient(135deg,#1b1e26,#2b2f3a);color:#fff;text-align:center;padding:72px 16px 64px}
.hero h1{font:700 clamp(36px,7vw,64px)/1.05 "Oswald","Arial Narrow",system-ui,sans-serif;text-transform:uppercase;margin:0}
.hero .rule{width:min(560px,80%);height:8px;background:var(--accent);margin:18px auto}
.hero p{font:500 clamp(18px,3vw,26px)/1.2 "Oswald","Arial Narrow",system-ui,sans-serif;text-transform:uppercase;letter-spacing:.06em;margin:0;opacity:.9}
main{max-width:1100px;margin:0 auto;padding:32px 16px 56px}
.page-head{max-width:var(--max);margin:0 auto 8px}
.page-head h1{font:700 clamp(30px,5vw,44px)/1.1 "Oswald","Arial Narrow",system-ui,sans-serif;margin:0 0 6px}
.page-head p{color:var(--muted);margin:0}
.kicker{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:700}
article.prose{max-width:var(--max);margin:24px auto 0}
.prose h2{font:600 26px/1.25 "Oswald","Arial Narrow",system-ui,sans-serif;margin:2em 0 .5em}
.prose h3{font-size:19px;margin:1.6em 0 .4em}
.prose img{max-width:100%;height:auto;border-radius:8px}
.prose blockquote{margin:1.4em 0;padding:12px 16px;border-left:4px solid var(--accent2);background:var(--card);border-radius:0 8px 8px 0}
.prose blockquote p{margin:.3em 0}
.prose pre{background:var(--code);color:var(--codeink);padding:14px 16px;border-radius:8px;overflow-x:auto;font-size:14px;line-height:1.5}
.prose code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.9em}
.prose :not(pre)>code{background:var(--card);border:1px solid var(--line);padding:1px 5px;border-radius:4px}
.prose table{width:100%;border-collapse:collapse;display:block;overflow-x:auto;font-size:15px}
.prose th,.prose td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
.prose th{background:var(--card)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px;margin-top:24px}
.card{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px;text-decoration:none;color:var(--ink);transition:transform .15s,border-color .15s}
.card:hover{transform:translateY(-2px);border-color:var(--accent)}
.card h3{font:600 21px/1.25 "Oswald","Arial Narrow",system-ui,sans-serif;margin:6px 0 8px}
.card p{color:var(--muted);margin:0;font-size:15px}
.card .more{margin-top:auto;padding-top:14px;color:var(--accent);font-weight:600;font-size:14px}
h2.section{font:700 28px/1.2 "Oswald","Arial Narrow",system-ui,sans-serif;text-transform:uppercase;margin:40px 0 0}
.cta{display:inline-block;background:var(--accent);color:#fff;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:600}
footer.site{border-top:1px solid var(--line);padding:28px 16px;text-align:center;color:var(--muted);font-size:14px}
footer.site .tag{font:700 16px/1 "Oswald","Arial Narrow",system-ui,sans-serif;letter-spacing:.2em;color:var(--ink);margin:10px 0}
footer.site a{margin:0 8px}
.back{display:inline-block;margin-top:40px}
@media (max-width:640px){body{font-size:16px}.bar{gap:8px}nav.main{margin-left:0;width:100%}}
"""

LOGO = """<svg width="34" height="34" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#e5306f"/><stop offset="1" stop-color="#f2a33a"/></linearGradient></defs><circle cx="32" cy="32" r="30" fill="url(#g)"/><path d="M14 34 50 16 38 50 31 37Z" fill="#fff"/><path d="M31 37 50 16" stroke="#e5306f" stroke-width="2"/></svg>"""

def page(title, desc, path, body, hero=None):
    navh = "".join(f'<a href="{u}"{" aria-current=\"page\"" if path==u or (u!="/home" and path.startswith(u+"/")) else ""}>{n}</a>' for n, u in NAV)
    canon = SITE + path
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | AOMIT</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:type" content="website"><meta property="og:site_name" content="AOMIT">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
</head><body>
<a class="skip" href="#content">Skip to content</a>
<header class="top"><div class="bar">
<a class="brand" href="/home" aria-label="AOMIT home">{LOGO}<span><b>AOMIT</b><small>NO BS TO IT</small></span></a>
<nav class="main" aria-label="Main">{navh}</nav></div></header>
{hero or ""}
<main id="content">{body}</main>
<footer class="site">
<div class="tag">NO BS TO IT</div>
<div><a href="https://www.buymeacoffee.com/0AK13Y" rel="noopener">Buy me a coffee</a> · <a href="https://www.linkedin.com/in/aomarquedant/" rel="noopener">LinkedIn</a> · <a href="mailto:oakley@aomit.tech">oakley@aomit.tech</a></div>
<p>© {datetime.date.today().year} AOMIT · Advance &amp; OptiMize IT</p>
</footer></body></html>
"""

def card(href, kicker, title, summary, more="Read more"):
    return f'<a class="card" href="{href}"><span class="kicker">{kicker}</span><h3>{html.escape(title)}</h3><p>{html.escape(summary)}</p><span class="more">{more} →</span></a>'

def write(path, content):
    out = DIST / path.strip("/") / "index.html" if path != "/404" else DIST / "404.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content)

def main():
    if DIST.exists(): shutil.rmtree(DIST)
    (DIST / "assets").mkdir(parents=True)
    (DIST / "assets/site.css").write_text(CSS.strip() + "\n")
    (DIST / "favicon.svg").write_text(LOGO.replace('width="34" height="34" ', 'xmlns="http://www.w3.org/2000/svg" '))
    urls = []
    sections = {"blogs": ("Blog", "Blogs", "Field notes on wireless, security and running networks."),
                "guides": ("Guide", "Guides", "Step-by-step configuration and upgrade guides.")}
    items = {}
    for sec in sections:
        items[sec] = sorted((load(p) for p in (SRC / sec).glob("*.md")), key=lambda m: m["order"])
        kick, label, intro = sections[sec]
        for m in items[sec]:
            path = f"/{sec}/{m['slug']}"
            body = (f'<div class="page-head"><span class="kicker">{kick}</span><h1>{html.escape(m["title"])}</h1><p>{html.escape(m["summary"])}</p></div>'
                    f'<article class="prose">{md(m["body"])}<a class="back" href="/{sec}">← All {label.lower()}</a></article>')
            write(path, page(m["title"], m["summary"], path, body)); urls.append(path)
        cards = "".join(card(f"/{sec}/{m['slug']}", kick, m.get("nav_title") or m["title"], m["summary"]) for m in items[sec])
        write(f"/{sec}", page(label, intro, f"/{sec}", f'<div class="page-head"><h1>{label}</h1><p>{intro}</p></div><div class="grid">{cards}</div>')); urls.append(f"/{sec}")
    for p in (SRC / "pages").glob("*.md"):
        m = load(p); path = f"/{m['slug']}"
        body = f'<div class="page-head"><h1>{html.escape(m["title"])}</h1></div><article class="prose">{md(m["body"])}</article>'
        write(path, page(m["title"], m["summary"], path, body)); urls.append(path)
    blogs = {m["slug"]: m for m in items["blogs"]}
    recent = [card(PODCAST[1], "Podcast", PODCAST[0], "A conversation on planning advanced wireless networks.", "Listen")]
    for s in ("migration-to-6ghz", "Evolving-into-a-Proactive-NOC"):
        m = blogs[s]; recent.append(card(f"/blogs/{s}", "Blog", m["title"], m["summary"]))
    guides = "".join(card(f"/guides/{m['slug']}", "Guide", m["title"], m["summary"]) for m in items["guides"][:3])
    hero = '<section class="hero"><h1>Welcome to AOMIT</h1><div class="rule"></div><p>Advance &amp; OptiMize IT</p></section>'
    home = (f'<h2 class="section">Recent articles</h2><div class="grid">{"".join(recent)}</div>'
            f'<h2 class="section">Guides</h2><div class="grid">{guides}</div>'
            f'<p style="margin-top:32px"><a class="cta" href="/it-consulting">Need help? IT consulting</a></p>')
    write("/home", page("Home", "AOMIT: practical writing on enterprise wireless, network security and IT operations. No BS to IT.", "/home", home, hero)); urls.insert(0, "/home")
    write("/404", page("Page not found", "Page not found", "/404", '<div class="page-head"><h1>Page not found</h1><p>That page moved or never existed. Try the <a href="/home">home page</a>, <a href="/blogs">blogs</a> or <a href="/guides">guides</a>.</p></div>'))
    (DIST / "_redirects").write_text("/ /home 301\n/index.html /home 301\n")
    (DIST / "_headers").write_text("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n/assets/*\n  Cache-Control: public, max-age=86400\n")
    today = datetime.date.today().isoformat()
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print(f"built {len(urls)} pages into {DIST}")

main()
