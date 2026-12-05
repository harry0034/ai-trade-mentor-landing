"""Builds the static blog pages for ai-trade-mentor-landing.
Run: python3 blog/_build.py  (from repo root). Articles live in blog/_articles.py"""
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _articles import ARTICLES

SITE = "https://ai-trade-mentor-landing.vercel.app"
IOS = "https://apps.apple.com/app/id6759502708?pt=128578447&ct=blog&mt=8"
AND = "https://play.google.com/store/apps/details?id=app.rork.trademarkor_stock_and_crypto_trading_assistant&referrer=utm_source%3Dblog%26utm_medium%3Darticle"
DATE = "2026-12-05"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#06061a;color:#fff;font-family:'Outfit',system-ui,-apple-system,sans-serif;-webkit-font-smoothing:antialiased;line-height:1.7}
a{color:#c084fc}
.wrap{max-width:760px;margin:0 auto;padding:0 1.25rem}
nav{position:sticky;top:0;background:rgba(6,6,26,.92);backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,.08);z-index:5}
nav .wrap{display:flex;justify-content:space-between;align-items:center;height:62px}
.brand{font-weight:700;letter-spacing:.12em;font-size:.85rem;text-decoration:none;color:#fff}
.brand span{background:linear-gradient(90deg,#ff2d9b,#c026d3,#7c3aed,#06b6d4);-webkit-background-clip:text;color:transparent}
.navcta{background:linear-gradient(90deg,#ec4899,#7c3aed);color:#fff;text-decoration:none;padding:.55rem 1.1rem;border-radius:999px;font-weight:600;font-size:.9rem}
header.hero{padding:3.2rem 0 1.6rem}
.crumbs{font-size:.85rem;color:rgba(255,255,255,.55);margin-bottom:1rem}
.crumbs a{color:rgba(255,255,255,.7);text-decoration:none}
h1{font-family:'Playfair Display',Georgia,serif;font-size:clamp(2rem,6vw,3rem);line-height:1.15;margin-bottom:1rem}
.lede{font-size:1.2rem;color:rgba(255,255,255,.8)}
.meta{margin-top:1rem;font-size:.85rem;color:rgba(255,255,255,.5)}
article h2{font-family:'Playfair Display',Georgia,serif;font-size:1.65rem;margin:2.4rem 0 .8rem;line-height:1.25}
article h3{font-size:1.15rem;margin:1.6rem 0 .5rem}
article p{margin:.9rem 0;color:rgba(255,255,255,.82);font-size:1.06rem}
article ul,article ol{margin:.9rem 0 .9rem 1.3rem;color:rgba(255,255,255,.82);font-size:1.06rem}
article li{margin:.4rem 0}
article strong{color:#fff}
.tldr{background:rgba(124,58,237,.12);border:1px solid rgba(124,58,237,.35);border-radius:18px;padding:1.2rem 1.4rem;margin:1.6rem 0}
.tldr b{display:block;margin-bottom:.4rem;color:#facc15;letter-spacing:.05em;font-size:.85rem}
.tldr ul{margin:0 0 0 1.1rem}
.cta{background:linear-gradient(135deg,rgba(236,72,153,.18),rgba(124,58,237,.18));border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:1.6rem;margin:2.6rem 0;text-align:center}
.cta h2{margin:0 0 .5rem;font-size:1.5rem}
.cta p{margin:.3rem 0 1.1rem}
.btns{display:flex;gap:.8rem;justify-content:center;flex-wrap:wrap}
.btns a{display:inline-block;padding:.85rem 1.4rem;border-radius:14px;text-decoration:none;font-weight:700;color:#0a0f2c;background:#facc15}
.btns a.alt{background:#fff}
.faq details{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);border-radius:16px;padding:1rem 1.2rem;margin:.7rem 0}
.faq summary{cursor:pointer;font-weight:600}
.faq details p{margin:.6rem 0 0}
.related{margin:2.4rem 0 3rem}
.related a{display:block;padding:.9rem 1.1rem;border:1px solid rgba(255,255,255,.1);border-radius:14px;margin:.6rem 0;text-decoration:none;color:#fff;background:rgba(255,255,255,.03)}
.disclaimer{font-size:.85rem;color:rgba(255,255,255,.45);border-top:1px solid rgba(255,255,255,.08);padding:1.4rem 0 3rem}
.cards a{display:block;padding:1.3rem 1.4rem;border:1px solid rgba(255,255,255,.1);border-radius:18px;margin:1rem 0;text-decoration:none;color:#fff;background:rgba(255,255,255,.03)}
.cards h2{font-family:'Playfair Display',Georgia,serif;font-size:1.4rem;margin-bottom:.3rem}
.cards p{color:rgba(255,255,255,.7)}
"""

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.png">
<meta property="og:type" content="{ogtype}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/favicon.png">
<meta name="twitter:card" content="summary">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Outfit:wght@400;600;700&display=swap" rel="stylesheet">
<style>{css}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<nav><div class="wrap"><a class="brand" href="/"><span>AI</span> TRADE MENTOR</a><a class="navcta" href="/#available-now">Get the app</a></div></nav>
"""

CTA = """<div class="cta"><h2>{h}</h2><p>{p}</p>
<div class="btns"><a href="{IOS}">Download on the App Store</a><a class="alt" href="{AND}">Get it on Google Play</a></div></div>"""

FOOT = """<div class="wrap disclaimer">AI Trade Mentor is an educational tool. Nothing on this page is financial advice, and trading involves risk of loss.
&nbsp;·&nbsp; <a href="/blog/">Blog</a> &nbsp;·&nbsp; <a href="/">Home</a> &nbsp;·&nbsp; <a href="/privacy.html">Privacy</a> &nbsp;·&nbsp; <a href="/terms.html">Terms</a></div>
</body></html>"""

def page(a):
    url = f"{SITE}/blog/{a['slug']}/"
    faq = a["faq"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": a["h1"], "description": a["desc"], "datePublished": DATE, "dateModified": DATE,
         "mainEntityOfPage": url, "image": SITE + "/favicon.png",
         "author": {"@type": "Organization", "name": "AI Trade Mentor", "url": SITE + "/"},
         "publisher": {"@type": "Organization", "name": "AI Trade Mentor", "logo": {"@type": "ImageObject", "url": SITE + "/favicon.png"}},
         "about": a["about"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": a["h1"], "item": url}]}]}
    out = HEAD.format(title=html.escape(a["title"]), desc=html.escape(a["desc"]), url=url, ogtype="article", SITE=SITE, css=CSS,
                      ld=json.dumps(ld, ensure_ascii=False))
    out += f"""<div class="wrap"><header class="hero"><div class="crumbs"><a href="/">Home</a> › <a href="/blog/">Blog</a></div>
<h1>{a['h1']}</h1><p class="lede">{a['lede']}</p><p class="meta">AI Trade Mentor team · 5 December 2026 · {a['mins']} min read</p></header>
<article>
<div class="tldr"><b>QUICK ANSWER</b><ul>{''.join(f'<li>{x}</li>' for x in a['tldr'])}</ul></div>
{a['body']}
{CTA.format(h=a['cta'][0], p=a['cta'][1], IOS=html.escape(IOS), AND=html.escape(AND))}
<h2>Frequently asked questions</h2>
<div class="faq">{''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(ans)}</p></details>' for q, ans in faq)}</div>
</article>
<div class="related"><h3>Keep reading</h3>{''.join(f'<a href="/blog/{b["slug"]}/">{b["h1"]}</a>' for b in ARTICLES if b is not a)}</div>
</div>""" + FOOT
    os.makedirs(f"blog/{a['slug']}", exist_ok=True)
    open(f"blog/{a['slug']}/index.html", "w").write(out)

def index():
    url = SITE + "/blog/"
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "AI Trade Mentor Blog", "url": url,
          "description": "Practical trading psychology: FOMO, revenge trading, loss aversion and discipline.",
          "blogPost": [{"@type": "BlogPosting", "headline": a["h1"], "url": f"{url}{a['slug']}/", "datePublished": DATE} for a in ARTICLES]}
    out = HEAD.format(title="Trading Psychology Blog | AI Trade Mentor", desc="Practical guides on FOMO, revenge trading, loss aversion and trading discipline from the AI Trade Mentor team.",
                      url=url, ogtype="website", SITE=SITE, css=CSS, ld=json.dumps(ld, ensure_ascii=False))
    out += """<div class="wrap"><header class="hero"><div class="crumbs"><a href="/">Home</a> › Blog</div>
<h1>Trading psychology, explained plainly.</h1><p class="lede">Short, practical guides for traders who know their strategy but keep breaking their own rules.</p></header>
<div class="cards">""" + "".join(f'<a href="/blog/{a["slug"]}/"><h2>{a["h1"]}</h2><p>{a["desc"]}</p></a>' for a in ARTICLES) + "</div>"
    out += CTA.format(h="Train the habit, not just the theory", p="AI Trade Mentor coaches you through FOMO and revenge trading in real time. Free on iPhone and Android.",
                      IOS=html.escape(IOS), AND=html.escape(AND)) + "</div>" + FOOT
    open("blog/index.html", "w").write(out)

for a in ARTICLES:
    page(a)
index()
print("built", len(ARTICLES), "articles")
