#!/usr/bin/env python3
"""RealOnlineTools SEO/growth build step.  Idempotent — safe to re-run.

  python3 scripts/build_seo.py            # apply to all pages
  python3 scripts/build_seo.py --check    # report what would change, write nothing

What it does (all data from scripts/site_data.py):
  1. Rewrites internal links  ../../x/index.html  ->  /x/   (no 308 redirect hops)
  2. Applies optimised <title>, meta description, OG/Twitter text and H1
  3. Injects WebApplication JSON-LD on tool pages, CollectionPage+ItemList+
     BreadcrumbList on category pages, optional search-console verification
  4. Injects the in-depth guide section and a related-tools row on tool pages
  5. Injects the homepage search trigger, "recently used" slot and A-Z directory
  6. Generates long-tail landing pages from the Image Compressor template
  7. Writes assets/js/tools-data.js (search index) and sitemap.xml
Every injected region is wrapped in <!-- ROT:name:start/end --> markers.
"""
import html
import json
import os
import posixpath
import re
import subprocess
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import site_data as D  # noqa: E402

CHECK = "--check" in sys.argv
TODAY = date.today().isoformat()
changed = []

STATIC_PAGES = ["/", "/image-tools/", "/pdf-tools/", "/text-tools/", "/calculators/",
                "/about/", "/contact/", "/privacy-policy/", "/terms-of-service/"]
CATEGORY_INTRO = {
    "image": """
<h2>Free image tools that never upload your photos</h2>
<p>Every image tool on RealOnlineTools runs entirely inside your browser using the HTML5 Canvas API. Your photos are decoded, edited and re-encoded on your own device, so personal pictures, ID scans and client work are never sent to a server. That also makes the tools fast: there is no upload or download queue, even for large batches.</p>
<h2>Which image tool do you need?</h2>
<ul>
<li><strong>File too large for a form or email?</strong> Use the <a href="/image-tools/image-compressor/">Image Compressor</a> and set an exact target such as <a href="/image-tools/compress-image-to-20kb/">20KB</a>, <a href="/image-tools/compress-image-to-50kb/">50KB</a>, <a href="/image-tools/compress-image-to-100kb/">100KB</a> or <a href="/image-tools/compress-image-to-200kb/">200KB</a> — or a range like <a href="/image-tools/compress-image-50kb-to-100kb/">50–100KB</a> or <a href="/image-tools/compress-image-50kb-to-200kb/">50–200KB</a> for forms with a minimum size.</li>
<li><strong>Need specific pixel dimensions?</strong> The <a href="/image-tools/image-resizer/">Image Resizer</a> sets exact width and height, with one-click presets such as <a href="/image-tools/resize-image-to-512x512/">512×512</a>.</li>
<li><strong>Wrong shape?</strong> The <a href="/image-tools/image-cropper/">Image Cropper</a> handles 1:1, 16:9, 4:5, 9:16, circle and free-form crops.</li>
<li><strong>Wrong file type?</strong> The <a href="/image-tools/image-format-converter/">Format Converter</a> switches between JPG, PNG and WebP.</li>
<li><strong>Sharing photos publicly?</strong> The <a href="/image-tools/exif-remover/">EXIF Remover</a> strips hidden GPS location and camera data.</li>
<li><strong>Building a website?</strong> The <a href="/image-tools/favicon-generator/">Favicon Generator</a> turns a logo into a multi-size <code>.ico</code>.</li>
</ul>
<h2>JPG vs PNG vs WebP</h2>
<p><strong>JPG</strong> is best for photographs and is accepted everywhere. <strong>PNG</strong> is lossless and supports transparency, which makes it ideal for logos, screenshots and graphics with sharp edges, but photos saved as PNG are large. <strong>WebP</strong> typically produces files 25–35% smaller than JPG at similar quality and supports transparency, making it the best choice for websites. All modern browsers support WebP, though some older upload forms still only accept JPG.</p>
""",
    "text": """
<h2>Free online text tools for writers, students and developers</h2>
<p>These text utilities process everything locally in your browser — nothing you paste is uploaded, logged or stored. That makes them safe for unpublished essays, client copy, contracts and source code.</p>
<h2>Which text tool do you need?</h2>
<ul>
<li><strong>Checking an essay or meta description length?</strong> The <a href="/text-tools/word-counter/">Word Counter</a> shows words, characters, sentences, paragraphs and reading time live.</li>
<li><strong>Text in the wrong case?</strong> The <a href="/text-tools/case-converter/">Case Converter</a> switches between UPPERCASE, lowercase, Title Case, camelCase, PascalCase and snake_case.</li>
<li><strong>Messy text pasted from a PDF or email?</strong> The <a href="/text-tools/text-cleaner/">Text Cleaner</a> collapses stray spaces and line breaks.</li>
<li><strong>Comparing two versions?</strong> The <a href="/text-tools/text-diff/">Diff Checker</a> highlights every insertion and deletion.</li>
<li><strong>Want to listen instead of read, or dictate instead of type?</strong> Try <a href="/text-tools/speech-tools/">Text to Speech &amp; Speech to Text</a>.</li>
<li><strong>Designing a layout?</strong> The <a href="/text-tools/lorem-ipsum/">Lorem Ipsum Generator</a> creates placeholder paragraphs.</li>
</ul>
<p>Need to turn your text into a document? The <a href="/pdf-tools/text-to-pdf/">Text to PDF editor</a> exports formatted PDFs, and <a href="/pdf-tools/pdf-to-text/">PDF to Text</a> does the reverse.</p>
""",
}


# ----------------------------------------------------------------- helpers
def esc(s):
    return html.escape(s, quote=True)


def url_to_file(path):
    return os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")


def file_to_url(fpath):
    rel = os.path.relpath(os.path.dirname(fpath), ROOT).replace(os.sep, "/")
    return "/" if rel == "." else "/" + rel + "/"


def set_block(s, name, content, anchor, before=True):
    """Insert/replace a <!-- ROT:name --> region. anchor is a literal string."""
    start, end = f"<!-- ROT:{name}:start -->", f"<!-- ROT:{name}:end -->"
    block = f"{start}\n{content}\n{end}"
    if start in s:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda m: block, s, count=1, flags=re.S)
    if anchor not in s:
        raise RuntimeError(f"anchor {anchor!r} not found for block {name}")
    i = s.index(anchor) if before else s.index(anchor) + len(anchor)
    return s[:i] + block + "\n" + s[i:]


def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + "\n</script>"


def fix_links(s, page_url):
    """../../calculators/index.html -> /calculators/ ; index.html#x -> /#x"""
    base = posixpath.dirname(page_url.rstrip("/") + "/x")

    def repl(m):
        attr, target, frag = m.group(1), m.group(2), m.group(3) or ""
        if re.match(r"^[a-z]+:|^//|^/", target):  # absolute or external, leave dir part
            resolved = target
        else:
            resolved = posixpath.normpath(posixpath.join(base, target)) if target else base
        resolved = "/" + resolved.strip("/") + "/" if resolved.strip("/") else "/"
        return f'{attr}="{resolved}{frag}"'

    return re.sub(r'(href)="((?:\.\./|\./)*[\w\-/]*?)index\.html(#[^"]*)?"', repl, s)


def set_meta(s, title=None, desc=None):
    if title:
        t = esc(title)
        s = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", s, count=1, flags=re.S)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + t + m.group(2), s)
        s = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")', lambda m: m.group(1) + t + m.group(2), s)
    if desc:
        d = esc(desc)
        # tolerate a broken (unterminated) description line
        s = re.sub(r'<meta name="description" content="[^\n]*', f'<meta name="description" content="{d}">', s, count=1)
        s = re.sub(r'(<meta property="og:description" content=")[^\n]*', lambda m: m.group(1) + d + '">', s)
        s = re.sub(r'(<meta name="twitter:description" content=")[^\n]*', lambda m: m.group(1) + d + '">', s)
    return s


def set_h1(s, text):
    return re.sub(r"(<h1\b[^>]*>).*?(</h1>)", lambda m: m.group(1) + esc(text) + m.group(2), s, count=1, flags=re.S)


def get_meta(s, pat):
    m = re.search(pat, s, re.S)
    return html.unescape(m.group(1).strip()) if m else ""


def write(fpath, new):
    old = open(fpath, encoding="utf-8").read() if os.path.exists(fpath) else None
    if old == new:
        return
    changed.append(os.path.relpath(fpath, ROOT))
    if not CHECK:
        os.makedirs(os.path.dirname(fpath), exist_ok=True)
        with open(fpath, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)


# --------------------------------------------------------------- builders
TOOL_BY_PATH = {t["path"]: t for t in D.TOOLS}
ALL_ITEMS = D.TOOLS + [dict(l, cat="image", short=l["intro"], kw=f"compress image {l['kb']}kb reduce photo size") for l in D.COMPRESS_LANDINGS] + \
    [dict(l, cat="image", short=l["intro"]) for l in D.RESIZE_LANDINGS]


def webapp_ld(t, s):
    desc = t.get("desc") or get_meta(s, r'<meta name="description" content="([^"]*)"')
    cat = D.CATEGORIES[t["cat"]]
    return ld({
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": t["name"],
        "url": D.SITE + t["path"],
        "description": desc,
        "applicationCategory": t.get("appcat", "UtilitiesApplication"),
        "operatingSystem": "Any (runs in your web browser)",
        "browserRequirements": "Requires JavaScript and a modern web browser",
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "isPartOf": {"@type": "WebSite", "name": "Real Online Tools", "url": D.SITE + "/"},
        "about": {"@type": "Thing", "name": cat["name"]},
    })


def related_html(t):
    paths = t.get("related") or [x["path"] for x in D.TOOLS if x["group"] == t["group"] and x["path"] != t["path"]][:4]
    cards = []
    for p in paths:
        r = TOOL_BY_PATH[p]
        cards.append(f'    <a class="rot-related-card" href="{p}"><span class="rot-rc-name">{esc(r["name"])}</span>'
                     f'<span class="rot-rc-desc">{esc(r["short"])}</span></a>')
    cat = D.CATEGORIES[t["cat"]]
    return ('<section class="rot-related" aria-labelledby="related-tools-h">\n'
            '  <h2 id="related-tools-h">Related free tools</h2>\n  <div class="rot-related-grid">\n'
            + "\n".join(cards) +
            f'\n  </div>\n  <a class="rot-related-all" href="{cat["path"]}">Browse all {esc(cat["name"])} →</a>\n</section>')


def guide_html(inner):
    return f'<section class="glass-card content-section rot-guide" style="margin-top: 24px; text-align: left;">{inner.rstrip()}\n</section>'


SCRIPTS_BLOCK = ('<script src="/assets/js/tools-data.js" defer></script>\n'
                 '<script src="/assets/js/site-search.js" defer></script>')


def common(s, page_url):
    s = fix_links(s, page_url)
    s = set_block(s, "scripts", SCRIPTS_BLOCK, "</body>")
    return s


def process_tool(t):
    f = url_to_file(t["path"])
    s = open(f, encoding="utf-8").read()
    s = common(s, t["path"])
    s = set_meta(s, t.get("title"), t.get("desc"))
    if t.get("h1"):
        s = set_h1(s, t["h1"])
    s = set_block(s, "webapp-ld", webapp_ld(t, s), "</head>")
    if t.get("guide"):
        anchor = "<!-- FAQ Section -->" if "<!-- FAQ Section -->" in s else "</main>"
        if "<!-- ROT:landing-swap:start -->" in s:
            anchor = "<!-- ROT:landing-swap:start -->"
        s = set_block(s, "guide", guide_html(t["guide"]), anchor)
    anchor = "<!-- ROT:landing-swap:end -->" if "<!-- ROT:landing-swap:end -->" in s else "</main>"
    if anchor == "<!-- ROT:landing-swap:end -->":
        s = set_block(s, "related", related_html(t), anchor, before=False)
    else:
        s = set_block(s, "related", related_html(t), "</main>")
    write(f, s)


def process_category(cat_key):
    cat = D.CATEGORIES[cat_key]
    f = url_to_file(cat["path"])
    s = open(f, encoding="utf-8").read()
    s = common(s, cat["path"])
    items = [x for x in ALL_ITEMS if x["cat"] == cat_key]
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "CollectionPage", "@id": D.SITE + cat["path"] + "#page", "url": D.SITE + cat["path"],
             "name": get_meta(s, r"<title>(.*?)</title>"),
             "description": get_meta(s, r'<meta name="description" content="([^"]*)"'),
             "isPartOf": {"@type": "WebSite", "name": "Real Online Tools", "url": D.SITE + "/"},
             "mainEntity": {"@id": D.SITE + cat["path"] + "#list"}},
            {"@type": "ItemList", "@id": D.SITE + cat["path"] + "#list", "numberOfItems": len(items),
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": D.SITE + x["path"], "name": x["name"]}
                                 for i, x in enumerate(items)]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": D.SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": cat["name"], "item": D.SITE + cat["path"]}]},
        ],
    }
    s = set_block(s, "category-ld", ld(graph), "</head>")
    if cat_key in CATEGORY_INTRO:
        s = set_block(s, "guide", guide_html(CATEGORY_INTRO[cat_key]), "</main>")
    write(f, s)


def process_home():
    f = url_to_file("/")
    s = open(f, encoding="utf-8").read()
    s = common(s, "/")
    trigger = ('<button type="button" class="rot-search-trigger" data-rot-search aria-label="Search all tools">'
               '<svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
               f'<span class="rot-st-text">Search {len(ALL_ITEMS)} free tools…</span><kbd><span class="rot-kbd-mod">Ctrl</span> K</kbd></button>')
    s = set_block(s, "hero-search", trigger, '<div class="hero-links"')
    s = set_block(s, "recent", '<section id="rot-recent" hidden></section>', "<h2 class=\"category-header\" id=\"image-tools\"", )
    cols = []
    for key, cat in D.CATEGORIES.items():
        items = sorted([x for x in ALL_ITEMS if x["cat"] == key], key=lambda x: re.sub(r"\d+", lambda m: m.group().zfill(6), x["name"]))
        lis = "\n".join(f'        <li><a href="{x["path"]}">{esc(x["name"])}</a></li>' for x in items)
        cols.append(f'    <div>\n      <h3><a href="{cat["path"]}">{esc(cat["name"])}</a></h3>\n      <ul>\n{lis}\n      </ul>\n    </div>')
    directory = ('<section aria-labelledby="all-tools-h">\n  <h2 class="category-header" id="all-tools-h">All free tools (A–Z)</h2>\n'
                 '  <div class="rot-directory">\n' + "\n".join(cols) + "\n  </div>\n</section>")
    s = set_block(s, "directory", directory, "</main>")
    # Homepage text: fix an overstated claim on the currency card.
    s = s.replace("<p>Real-time exchange rates fetched instantly to your device. 100% accurate, zero server tracking.</p>",
                  "<p>Daily-updated exchange rates for 150+ currencies, converted instantly on your device.</p>")
    s = s.replace("<h3>Live Currency Converter</h3>", "<h3>Currency Converter</h3>")
    s = set_meta(s, desc="Free online tools that run in your browser: compress images to any KB size, merge PDFs, count words, and use 30+ calculators. Private — no uploads.")
    cfg_path = os.path.join(HERE, "config.json")
    cfg = json.load(open(cfg_path)) if os.path.exists(cfg_path) else {}
    metas = []
    if cfg.get("google_site_verification"):
        metas.append(f'<meta name="google-site-verification" content="{esc(cfg["google_site_verification"])}">')
    if cfg.get("bing_site_verification"):
        metas.append(f'<meta name="msvalidate.01" content="{esc(cfg["bing_site_verification"])}">')
    s = set_block(s, "verification", "\n".join(metas) or "<!-- add tokens in scripts/config.json -->", "</head>")
    write(f, s)


def process_static(path):
    f = url_to_file(path)
    s = open(f, encoding="utf-8").read()
    s = common(s, path)
    write(f, s)


FAQ_ITEM = """        <div class="faq-item">
          <button type="button" class="faq-question glass-card" aria-expanded="false" aria-controls="faq-ans-{i}" style="width: 100%; text-align: left; background: var(--glass-fill); border: 1px solid var(--glass-border); padding: 16px 20px; border-radius: 12px; cursor: pointer; color: var(--text-primary); display: flex; justify-content: space-between; align-items: center; transition: all 0.2s ease;">
            <span style="font-size: 14px; font-weight: 600;">{q}</span>
            <svg class="faq-icon" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" style="transition: transform 0.2s ease;"><polyline points="6 9 12 15 18 9"/></svg>
          </button>
          <div id="faq-ans-{i}" class="faq-answer" style="max-height: 0; overflow: hidden; transition: max-height 0.2s ease; padding: 0 20px; color: var(--text-secondary); font-size: 14px; line-height: 1.6;">
            <div style="padding: 12px 0;">{a}</div>
          </div>
        </div>"""


def build_landings():
    tpl = open(url_to_file("/image-tools/image-compressor/"), encoding="utf-8").read()
    for l in D.COMPRESS_LANDINGS:
        s = tpl
        for blk in ("guide", "related", "webapp-ld"):  # drop compressor-specific generated blocks
            s = re.sub(rf"<!-- ROT:{blk}:start -->.*?<!-- ROT:{blk}:end -->\n?", "", s, flags=re.S)
        url = D.SITE + l["path"]
        s = s.replace(D.SITE + "/image-tools/image-compressor/", url)
        s = set_meta(s, l["title"], l["desc"])
        s = set_h1(s, l["h1"])
        s = re.sub(r'(<p id="tool-intro"[^>]*>).*?(</p>)', lambda m: m.group(1) + esc(l["intro"]) + m.group(2), s, count=1, flags=re.S)
        min_attr = f' data-min-kb="{l["min_kb"]}"' if l.get("min_kb") else ""
        s = s.replace("<body>", f'<body data-default-kb="{l["kb"]}"{min_attr}>', 1)
        # breadcrumb: Home > Image Tools > Image Compressor > this page
        s = re.sub(r'"name": "Image (?:Compressor|Optimizer)[^"]*",\s*"item": "' + re.escape(url) + '"',
                   f'"name": "Image Compressor",\n      "item": "{D.SITE}/image-tools/image-compressor/"\n    }},\n    {{\n      "@type": "ListItem",\n      "position": 4,\n      "name": "{l["name"]}",\n      "item": "{url}"', s, count=1)
        faq_ld = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in l["faq"]]})
        s = set_block(s, "landing-faqld", faq_ld, "")
        faq_items = "\n".join(FAQ_ITEM.format(i=i + 1, q=esc(q), a=esc(a)) for i, (q, a) in enumerate(l["faq"]))
        swap = (guide_html(l["guide"]) +
                '\n    <div class="glass-card content-section" style="margin-top: 24px; text-align: left;">\n'
                '      <h2>Frequently Asked Questions</h2>\n      <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 16px;">\n'
                + faq_items + "\n      </div>\n    </div>")
        s = set_block(s, "landing-swap", swap, "")
        t = {"path": l["path"], "name": l["name"], "cat": "image", "desc": l["desc"], "appcat": "MultimediaApplication",
             "related": ["/image-tools/image-compressor/", "/image-tools/image-resizer/", "/image-tools/image-cropper/", "/image-tools/image-format-converter/"]}
        s = set_block(s, "webapp-ld", webapp_ld(t, s), "</head>")
        s = set_block(s, "related", related_html(t), "<!-- ROT:landing-swap:end -->", before=False)
        others = " · ".join(f'<a href="{o["path"]}">{o.get("label", str(o["kb"]) + "KB")}</a>' for o in D.COMPRESS_LANDINGS if o is not l)
        s = s.replace('<p class="target-hint" id="target-hint">',
                      f'<p class="target-hint">Other sizes: {others} · <a href="/image-tools/image-compressor/">custom size</a></p>\n        <p class="target-hint" id="target-hint">', 1)
        write(url_to_file(l["path"]), s)


def build_resize_landings():
    tpl = open(url_to_file("/image-tools/image-resizer/"), encoding="utf-8").read()
    for l in D.RESIZE_LANDINGS:
        s = tpl
        for blk in ("guide", "related", "webapp-ld"):
            s = re.sub(rf"<!-- ROT:{blk}:start -->.*?<!-- ROT:{blk}:end -->\n?", "", s, flags=re.S)
        url = D.SITE + l["path"]
        s = s.replace(D.SITE + "/image-tools/image-resizer/", url)
        s = set_meta(s, l["title"], l["desc"])
        s = set_h1(s, l["h1"])
        s = re.sub(r'(<p id="tool-intro"[^>]*>).*?(</p>)', lambda m: m.group(1) + esc(l["intro"]) + m.group(2), s, count=1, flags=re.S)
        s = s.replace("<body>", f'<body data-w="{l["w"]}" data-h="{l["h"]}" data-fit="{l["fit"]}">', 1)
        s = re.sub(r'"name": "Image Resizer[^"]*",\s*"item": "' + re.escape(url) + '"',
                   f'"name": "Image Resizer",\n      "item": "{D.SITE}/image-tools/image-resizer/"\n    }},\n    {{\n      "@type": "ListItem",\n      "position": 4,\n      "name": "{l["name"]}",\n      "item": "{url}"', s, count=1)
        faq_ld = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in l["faq"]]})
        s = set_block(s, "landing-faqld", faq_ld, "")
        faq_items = "\n".join(FAQ_ITEM.format(i=i + 1, q=esc(q), a=esc(a)) for i, (q, a) in enumerate(l["faq"]))
        swap = (guide_html(l["guide"]) +
                '\n    <div class="glass-card content-section" style="margin-top: 24px; text-align: left;">\n'
                '      <h2>Frequently Asked Questions</h2>\n      <div style="display: flex; flex-direction: column; gap: 12px; margin-top: 16px;">\n'
                + faq_items + "\n      </div>\n    </div>")
        s = set_block(s, "landing-swap", swap, "")
        t = {"path": l["path"], "name": l["name"], "cat": "image", "desc": l["desc"], "appcat": "MultimediaApplication",
             "related": ["/image-tools/image-resizer/", "/image-tools/image-cropper/", "/image-tools/favicon-generator/", "/image-tools/image-compressor/"]}
        s = set_block(s, "webapp-ld", webapp_ld(t, s), "</head>")
        s = set_block(s, "related", related_html(t), "<!-- ROT:landing-swap:end -->", before=False)
        write(url_to_file(l["path"]), s)


def build_tools_data():
    data = [{"n": x["name"], "p": x["path"], "d": x["short"], "c": x["cat"], "k": x.get("kw", "")} for x in ALL_ITEMS]
    js = ("/* Generated by scripts/build_seo.py — do not edit by hand. */\n"
          "window.ROT_TOOLS = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
    write(os.path.join(ROOT, "assets/js/tools-data.js"), js)


def lastmod(fpath):
    rel = os.path.relpath(fpath, ROOT)
    try:
        dirty = subprocess.run(["git", "status", "--porcelain", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        if dirty or rel in changed:
            return TODAY
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return out or TODAY
    except OSError:
        return TODAY


def build_sitemap():
    urls = STATIC_PAGES + [t["path"] for t in D.TOOLS] + [l["path"] for l in D.COMPRESS_LANDINGS] + [l["path"] for l in D.RESIZE_LANDINGS]
    seen, rows = set(), []
    for u in urls:
        if u in seen or u in D.NOINDEX_PATHS:
            continue
        seen.add(u)
        f = url_to_file(u)
        if not os.path.exists(f) and not CHECK:
            raise RuntimeError("sitemap url without file: " + u)
        if os.path.exists(f) and 'name="robots" content="noindex' in open(f, encoding="utf-8").read():
            continue
        rows.append(f"  <url>\n    <loc>{D.SITE}{u}</loc>\n    <lastmod>{lastmod(f) if os.path.exists(f) else TODAY}</lastmod>\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    write(os.path.join(ROOT, "sitemap.xml"), xml)
    return len(rows)


def main():
    for t in D.TOOLS:
        process_tool(t)
    build_landings()           # after the compressor itself is processed
    build_resize_landings()    # after the resizer itself is processed
    for key in D.CATEGORIES:
        process_category(key)
    process_home()
    for p in ["/about/", "/contact/", "/privacy-policy/", "/terms-of-service/"]:
        process_static(p)
    build_tools_data()
    n = build_sitemap()
    print(("Would change" if CHECK else "Changed") + f" {len(changed)} files; sitemap has {n} URLs.")
    for c in changed:
        print("  ", c)


if __name__ == "__main__":
    main()
