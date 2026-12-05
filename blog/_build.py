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
.btns{display:flex;gap:.9rem;justify-content:center;flex-wrap:wrap}
.store-btn{display:inline-flex;align-items:center;gap:.85rem;background:#000;color:#fff;border-radius:18px;padding:1rem 1.8rem;text-decoration:none;border:1.5px solid rgba(255,255,255,.22);min-width:230px;transition:transform .25s,border-color .25s,background .25s}
.store-btn:hover{transform:translateY(-3px);background:#111;border-color:rgba(255,255,255,.4)}
.store-btn .gp-icon{width:34px;height:34px;flex-shrink:0}
.store-btn .ap-icon{width:29px;height:34px;flex-shrink:0;fill:#fff}
.store-btn-text{display:flex;flex-direction:column;gap:.1rem;text-align:left}
.store-btn-small{font-size:.72rem;color:rgba(255,255,255,.7);letter-spacing:.04em;line-height:1}
.store-btn-big{font-size:1.3rem;font-weight:700;line-height:1.1}
.navr{display:flex;gap:.6rem;align-items:center}
.navcta,.navhome{white-space:nowrap}
@media(max-width:420px){.brand{font-size:.72rem;letter-spacing:.08em}.navcta,.navhome{padding:.45rem .8rem;font-size:.82rem}}
.navhome{color:#fff;text-decoration:none;font-weight:600;font-size:.9rem;padding:.5rem 1rem;border:1px solid rgba(255,255,255,.25);border-radius:999px}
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
<nav><div class="wrap"><a class="brand" href="/"><span>AI</span> TRADE MENTOR</a><span class="navr"><a class="navhome" href="/">Home</a><a class="navcta" href="/#available-now">Get the app</a></span></div></nav>
"""

CTA = """<div class="cta"><h2>{h}</h2><p>{p}</p>
<div class="btns"><a class="store-btn" href="{IOS}"><svg class="ap-icon" viewBox="0 0 814 1000" xmlns="http://www.w3.org/2000/svg"><path fill="#fff" d="M788.1 340.9c-5.8 4.5-108.2 62.2-108.2 190.5 0 148.4 130.3 200.9 134.2 202.2-.6 3.2-20.7 71.9-68.7 141.9-42.8 61.6-87.5 123.1-155.5 123.1s-85.5-39.5-164-39.5c-76 0-103.7 40.8-165.9 40.8s-105-37.5-155.5-127.4C46 790.4 0 663.8 0 541.8 0 347.9 108.2 244.4 214.5 244.4c66.6 0 121.1 43.9 162.9 43.9 39.8 0 102.6-46.1 176.3-46.1 28.5 0 130.9 2.6 198.3 99.2zm-234-181.5c31.1-36.9 53.1-88.1 53.1-139.3 0-7.1-.6-14.3-1.9-20.1-50.6 1.9-110.8 33.7-147.1 75.8-28.5 32.4-55.1 83.6-55.1 135.5 0 7.8 1.3 15.6 1.9 18.1 3.2.6 8.4 1.3 13.6 1.3 45.4 0 102.5-30.4 135.5-71.3z"/></svg><span class="store-btn-text"><span class="store-btn-small">Download on the</span><span class="store-btn-big">App Store</span></span></a><a class="store-btn" href="{AND}"><svg class="gp-icon" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="b1" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="#00c6ff"/><stop offset="100%" stop-color="#0078d7"/></linearGradient><linearGradient id="b2" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#ffda00"/><stop offset="100%" stop-color="#ff6d00"/></linearGradient><linearGradient id="b3" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#ff3a44"/><stop offset="100%" stop-color="#c31162"/></linearGradient><linearGradient id="b4" x1="0%" y1="100%" x2="100%" y2="0%"><stop offset="0%" stop-color="#32a071"/><stop offset="100%" stop-color="#00e676"/></linearGradient></defs><path fill="url(#b1)" d="M28 8.7C18.5 18.7 13 34.2 13 54.2v403.6c0 20 5.5 35.5 15.2 45.4L30.5 505l226.1-226.1v-5.4L28.2 47.2z"/><path fill="url(#b2)" d="M332.5 355.7l-75.4-75.4v-5.4l75.4-75.4 1.7 1 89.3 50.7c25.5 14.5 25.5 38.2 0 52.7l-89.3 50.7z"/><path fill="url(#b3)" d="M334.2 354.7L256.6 277 28 505.4c8.4 8.9 22.3 9.9 37.9 1.1l268.3-151.8"/><path fill="url(#b4)" d="M334.2 157.3L65.9 5.5C50.3-3.3 36.4-2.3 28 6.6L256.6 235z"/></svg><span class="store-btn-text"><span class="store-btn-small">GET IT ON</span><span class="store-btn-big">Google Play</span></span></a></div><p style="margin-top:1rem"><a href="/" style="color:rgba(255,255,255,.75)">← Back to AI Trade Mentor home</a></p></div>"""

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
