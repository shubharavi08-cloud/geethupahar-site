#!/usr/bin/env python3
"""Build Geeth Upahar SEO pages into <site>/public/songs/, plus sitemap.xml and robots.txt.
Usage: python3 gu_build.py /path/to/geethupahar-site
Prices come from config.json so static HTML, schema and the live JS stay in step. Re-run after changing prices."""
import sys, json, html, pathlib, datetime
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from gu_pages_a import A
from gu_pages_b import B

ROOT = pathlib.Path(sys.argv[1]); PUB = ROOT / "public"; OUT = PUB / "songs"; OUT.mkdir(exist_ok=True)
CFG = json.loads((ROOT / "config.json").read_text())
BASE = "https://" + CFG["domain"] + "/"
TODAY = datetime.date.today().isoformat()
OFFER = CFG.get("offer") if CFG.get("offer", {}).get("active") else None
LIST_A, LIST_V = CFG["prices"]["audio"], CFG["prices"]["video"]
NOW_A, NOW_V = (OFFER["prices"]["audio"], OFFER["prices"]["video"]) if OFFER else (LIST_A, LIST_V)
PAGES = A + B
BY = {p["slug"]: p for p in PAGES}
E = html.escape
KIND_LABEL = {"occasion": "Songs for occasions", "use": "Songs for Reels and business", "devotional": "Devotional and festival songs",
              "language": "Songs by language", "guide": "Guides"}
LOGO = BASE + "logo-header.png"
ORG = {"@type": "Organization", "@id": BASE + "#org", "name": CFG["brand"], "alternateName": "ಗೀತ ಉಪಹಾರ", "url": BASE,
       "logo": LOGO, "slogan": "Don't Just Gift Something. Gift a Song.",
       "email": "hello@geethupahar.com", "areaServed": "IN",
       "knowsLanguage": ["hi", "kn", "ta", "te", "en"]}
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Kannada:wght@600;700'
         '&family=Pacifico&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
CSS = """<style>
.sp-h{padding:54px 0 38px;text-align:center}.sp-h .em{font-size:54px;line-height:1}.sp-h h1{font-family:Poppins,sans-serif;font-size:clamp(28px,5vw,44px);line-height:1.15;margin:12px auto 12px;max-width:900px}
.sp-h .lede{max-width:760px;margin:0 auto 22px;color:var(--cream);font-size:18px;line-height:1.6}.crumb{font-size:13px;color:var(--mut);margin:0 0 8px}.crumb a{color:var(--gold2)}
.sp-b h2{font-family:Poppins,sans-serif;font-size:26px;margin:0 0 14px}.sp-b{max-width:860px;margin:0 auto;font-size:17px;line-height:1.7}
.sp-b ul{padding-left:0;list-style:none;margin:0 0 6px}.sp-b li{padding:8px 0 8px 30px;position:relative}.sp-b li:before{content:"♪";position:absolute;left:0;color:var(--gold)}
.sp-pr{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;max-width:720px;margin:0 auto}.sp-pr .c{border:1px solid rgba(246,201,107,.5);border-radius:18px;padding:18px;text-align:center;background:rgba(255,255,255,.05)}
.sp-pr b{display:block;font-size:18px}.sp-pr .a{font-size:34px;font-weight:700;color:var(--gold)}.sp-pr s{opacity:.55;font-size:18px}
.sp-rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;max-width:1000px;margin:0 auto}.sp-rel a{display:block;padding:14px 16px;border:1px solid rgba(246,201,107,.35);border-radius:14px;color:#fff;text-decoration:none;background:rgba(255,255,255,.05)}.sp-rel a:hover{border-color:var(--gold)}.sp-rel small{display:block;color:var(--mut);margin-top:4px}
.sp-faq details{border-bottom:1px solid rgba(255,255,255,.14);padding:12px 0}.sp-faq summary{cursor:pointer;font-weight:600}.sp-faq p{margin:8px 0 0;color:var(--cream)}
.sp-cta{text-align:center;padding:10px 0}.sp-hub h2{margin-top:30px}
</style>"""


def nav():
    return ('<div class="topbar"><div class="wrap nav"><a class="brandlk" href="/"><img src="/logo-header.png" alt="" width="46" height="46"><span class="bt"><b>Geeth <i>Upahar</i></b>'
            '<small lang="kn">ಗೀತ ಉಪಹಾರ</small></span></a><span class="tl">A PERSONAL SONG<br>GIFTING PLATFORM</span>'
            '<nav class="links"><a href="/">Home</a><a href="/songs/">All songs</a><a href="/songs/birthday-song">Birthday</a><a href="/songs/anniversary-song">Anniversary</a>'
            '<a href="/songs/devotional-song-for-pooja">Devotional</a><a href="/songs/reel-song">Reels</a><a href="/#pricing">Pricing</a></nav>'
            '<a class="btn gbtn" href="/order.html">Gift a Song</a></div></div>')


def footer():
    return ('<footer><div class="wrap"><a href="/songs/">All songs</a><a href="/terms.html">Terms</a><a href="/privacy.html">Privacy</a><a href="/refund.html">Refunds</a>'
            '<p style="margin-top:10px">© <span id="yr"></span> Geeth Upahar</p></div></footer>')


SCRIPT = ("<script>fetch('/api/config').then(r=>r.json()).then(c=>{document.querySelectorAll('.pa').forEach(e=>e.textContent=c.prices.audio);"
          "document.querySelectorAll('.pv').forEach(e=>e.textContent=c.prices.video)}).catch(()=>{});"
          "document.getElementById('yr').textContent=new Date().getFullYear()</script>")


def pricing():
    off = (f'<s>₹{LIST_A}</s> ' if OFFER else "")
    offv = (f'<s>₹{LIST_V}</s> ' if OFFER else "")
    note = (f'<p style="text-align:center;margin:16px 0 0;color:var(--cream)">Launch prices for the first {OFFER["spots"]} orders. {E(OFFER["extra"])}: add 3 songs in one order and the third is free.</p>' if OFFER else "")
    return (f'<div class="sp-pr"><div class="c"><b>Audio song</b><div class="a">{off}₹<span class="pa">{NOW_A}</span></div><div>Personalised lyrics, full-length MP3, 1 free correction</div></div>'
            f'<div class="c"><b>Video song</b><div class="a">{offv}₹<span class="pv">{NOW_V}</span></div><div>Everything in audio, plus a designed video with your photos</div></div></div>{note}')


def ld(p, url):
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    svc = {"@type": "Service", "@id": url + "#service", "name": p["h1"], "serviceType": "Personalised song", "description": short(p["desc"]), "url": url,
           "provider": {"@id": BASE + "#org"}, "areaServed": {"@type": "Country", "name": "India"},
           "offers": {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": str(min(NOW_A, NOW_V)), "highPrice": str(max(LIST_A, LIST_V)), "offerCount": "2"}}
    crumbs = [("Home", BASE), ("Songs", BASE + "songs/"), (p["h1"], url)]
    bc = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}
    wp = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": p["title"], "description": short(p["desc"]), "inLanguage": "en-IN",
          "isPartOf": {"@id": BASE + "#site"}, "dateModified": TODAY}
    site = {"@type": "WebSite", "@id": BASE + "#site", "url": BASE, "name": CFG["brand"], "publisher": {"@id": BASE + "#org"}}
    g = [ORG, site, wp, bc, faq] + ([] if p["kind"] == "guide" else [svc])
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + "</script>"


def short(d, n=158):
    if len(d) <= n: return d
    out = ""
    for sent in d.split(". "):
        cand = (out + " " + sent).strip() if out else sent
        cand = cand if cand.endswith(".") else cand + "."
        if len(cand) <= n: out = cand
        else: break
    if out: return out
    cut = d[:n].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "."


def head(title, desc, url, extra=""):
    desc = short(desc)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" href="/logo-header.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
            f'<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}"><meta name="robots" content="index,follow,max-image-preview:large">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="{E(CFG["brand"])}"><meta property="og:title" content="{E(title)}">'
            f'<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}og-logo.png">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}og-logo.png">'
            f'{FONTS}<link rel="stylesheet" href="/style.css?v=5"><link rel="stylesheet" href="/cursor.css?v=6">{CSS}{extra}</head><body class="home">')


def order_href(p):
    return "/order.html" + (f"?occasion={p['param']}" if p["param"] else "")


def page(p):
    url = BASE + "songs/" + p["slug"]
    bullets = lambda L: "<ul>" + "".join(f"<li>{E(x)}</li>" for x in L) + "</ul>"
    kind_h = {"occasion": "What goes into your song", "use": "What goes into your song", "devotional": "What goes into your song",
              "language": "What you get", "guide": "The essentials"}[p["kind"]]
    tell_h = {"guide": "Good habits for your story", "language": "What to tell us"}.get(p["kind"], "What to tell us")
    rel = "".join(f'<a href="/songs/{r}"><b>{BY[r]["emoji"]} {E(BY[r]["h1"].replace("A Personalised ", "").replace("Personalised ", ""))}</b><small>{E(BY[r]["desc"][:92])}…</small></a>' for r in p["related"])
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in p["faq"])
    more = "".join(f"<p>{E(m)}</p>" for m in p["more"])
    cta = "Read the guide first" if p["kind"] == "guide" else "Create my song"
    h = head(p["title"], p["desc"], url, ld(p, url))
    return (h + nav() + '<main>'
            f'<section class="dk"><div class="wrap sp-h"><p class="crumb"><a href="/">Home</a> › <a href="/songs/">Songs</a> › {E(p["h1"])}</p><div class="em">{p["emoji"]}</div>'
            f'<h1>{E(p["h1"])}</h1><p class="lede">{E(p["lede"])}</p><a class="btn big" href="{order_href(p)}">Create my song →</a>'
            '<p style="margin:14px 0 0;color:var(--mut)">Hindi · ಕನ್ನಡ · தமிழ் · తెలుగు · English · delivered within 48 hours</p></div></section>'
            f'<section class="dk2"><div class="wrap sp-b"><h2>{kind_h}</h2>{bullets(p["inside"])}<h2 style="margin-top:28px">{tell_h}</h2>{bullets(p["tell"])}</div></section>'
            f'<section class="dk"><div class="wrap sp-b"><h2>Choosing the style</h2><p>{E(p["feel"])}</p>{more}</div></section>'
            f'<section class="dk2"><div class="wrap"><h2 style="text-align:center;font-family:Poppins,sans-serif">Simple pricing</h2><p class="sub" style="text-align:center">One song, made for one person</p>{pricing()}'
            '<p class="sp-cta" style="margin-top:22px"><a class="btn big" href="' + order_href(p) + '">Create my song →</a></p></div></section>'
            f'<section class="dk"><div class="wrap sp-b sp-faq"><h2>Questions</h2>{faq}</div></section>'
            f'<section class="dk2"><div class="wrap"><h2 style="text-align:center;font-family:Poppins,sans-serif">You may also like</h2><div class="sp-rel" style="margin-top:16px">{rel}</div>'
            '<p style="text-align:center;margin-top:20px"><a href="/songs/">See all song ideas →</a></p></div></section></main>' + footer() + SCRIPT + "</body></html>"), url


def hub():
    url = BASE + "songs/"
    title = "Personalised Song Ideas for Every Occasion | Geeth Upahar"
    desc = "Browse personalised song gifts: birthday, anniversary, wedding, parents, friends, Reels, business and devotional songs, in Hindi, Kannada, Tamil, Telugu and English."
    secs = ""
    for k in ["occasion", "use", "devotional", "language", "guide"]:
        items = [p for p in PAGES if p["kind"] == k]
        secs += f'<h2>{KIND_LABEL[k]}</h2><div class="sp-rel" style="margin:14px 0 26px">' + "".join(
            f'<a href="/songs/{p["slug"]}"><b>{p["emoji"]} {E(p["h1"].replace("A Personalised ", "").replace("Personalised ", ""))}</b><small>{E(p["desc"][:92])}…</small></a>' for p in items) + "</div>"
    crumbs = [("Home", BASE), ("Songs", url)]
    g = [ORG, {"@type": "WebSite", "@id": BASE + "#site", "url": BASE, "name": CFG["brand"], "publisher": {"@id": BASE + "#org"}},
         {"@type": "CollectionPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": BASE + "#site"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": BASE + "songs/" + p["slug"], "name": p["h1"]} for i, p in enumerate(PAGES)]}},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]
    ldj = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + "</script>"
    return (head(title, desc, url, ldj) + nav() + '<main><section class="dk"><div class="wrap sp-h"><p class="crumb"><a href="/">Home</a> › Songs</p><div class="em">🎁</div>'
            '<h1>Personalised Song Ideas for Every Occasion</h1><p class="lede">Don\'t just gift something. Gift a song. Pick an occasion, a language or a use below to see what goes into your song and what to tell us. Every song is made for one person, with their name in it.</p>'
            '<a class="btn big" href="/order.html">Create my song →</a></div></section>'
            f'<section class="dk2"><div class="wrap sp-b sp-hub" style="max-width:1100px">{secs}</div></section>'
            f'<section class="dk"><div class="wrap"><h2 style="text-align:center;font-family:Poppins,sans-serif">Simple pricing</h2>{pricing()}</div></section></main>' + footer() + SCRIPT + "</body></html>"), url


def main():
    urls = [(BASE, "1.0")]
    h, u = hub(); (OUT / "index.html").write_text(h, encoding="utf-8"); urls.append((u, "0.9"))
    for p in PAGES:
        h, u = page(p); (OUT / (p["slug"] + ".html")).write_text(h, encoding="utf-8"); urls.append((u, "0.8" if p["kind"] != "guide" else "0.6"))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for u, pr in urls) + "\n</urlset>\n"
    (PUB / "sitemap.xml").write_text(sm, encoding="utf-8")
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot"]
    rb = "# Public pages are open to every crawler, including AI assistants. Private pages are closed.\nUser-agent: *\nAllow: /\nDisallow: /admin.html\nDisallow: /o.html\nDisallow: /o/\nDisallow: /api/\nDisallow: /order.html\n\n"
    rb += "".join(f"User-agent: {b}\nAllow: /\nDisallow: /admin.html\nDisallow: /o.html\nDisallow: /api/\nDisallow: /order.html\n\n" for b in bots) + f"Sitemap: {BASE}sitemap.xml\n"
    (PUB / "robots.txt").write_text(rb, encoding="utf-8")
    lines = [f"# {CFG['brand']} (ಗೀತ ಉಪಹಾರ)", "", "> Personalised songs as gifts, made from your story, with your names sung in them. Audio (MP3) or video song, in Hindi, Kannada, Tamil, Telugu and English, delivered within 48 hours by private WhatsApp link. Songs are created with AI music tools and finished by our team; we do not imitate any real singer.", "",
             f"Pricing: audio song ₹{LIST_A}, video song ₹{LIST_V}" + (f"; launch price ₹{NOW_A} and ₹{NOW_V} for the first {OFFER['spots']} orders ({OFFER['extra']})" if OFFER else "") + ". 1 free correction within 7 days of delivery. Personal, non-commercial use; business use needs written permission. Support: hello@geethupahar.com.", ""]
    for k in ["occasion", "use", "devotional", "language", "guide"]:
        lines += [f"## {KIND_LABEL[k]}"] + [f"- [{p['h1']}]({BASE}songs/{p['slug']}): {p['desc']}" for p in PAGES if p["kind"] == k] + [""]
    lines += ["## Policies", f"- [Terms]({BASE}terms.html)", f"- [Privacy]({BASE}privacy.html)", f"- [Refunds and corrections]({BASE}refund.html)", f"- [Order a song]({BASE}order.html)"]
    (PUB / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("built", len(PAGES) + 1, "pages;", len(urls), "sitemap urls")


main()
