#!/usr/bin/env python3
"""Builds the static site from src/ into docs/. Standard library only."""
import hashlib, html, shutil, sys
from pathlib import Path

ROOT = Path(__file__).parent
SRC, OUT = ROOT / "src", ROOT / "docs"
sys.dont_write_bytecode = True
sys.path.insert(0, str(SRC))
import content as C

STATUS = {"planned": "Planned", "development": "In Development", "released": "Released"}

ICONS = {
    "chat": "M4 5h16v11H9l-5 4z",
    "friends": "M9 11a3 3 0 100-6 3 3 0 000 6zM3 20c0-4 3-6 6-6s6 2 6 6M16 11a3 3 0 000-6M17 14c3 .5 4 3 4 6",
    "communities": "M3 11l9-7 9 7M5 10v10h14V10M10 20v-6h4v6",
    "channels": "M4 7h16M4 12h11M4 17h14",
    "discover": "M12 21a9 9 0 100-18 9 9 0 000 18zM15.5 8.5l-2 5-5 2 2-5z",
    "profile": "M12 12a4 4 0 100-8 4 4 0 000 8zM4 21c0-4 4-6 8-6s8 2 8 6",
    "events": "M4 6h16v14H4zM4 10h16M8 3v5M16 3v5",
    "activities": "M12 3l2.6 5.6 6 .7-4.5 4.2 1.2 6-5.3-3-5.3 3 1.2-6L3.400 9.300l6-.7z",
    "brush": "M12 3a9 9 0 100 18c2 0 2-1.500 1.500-2.500s0-2.500 1.500-2.500h3c2 0 3-1.500 3-4 0-5-4-9-9-9zM7.500 11h.01M11 7.500h.01M15.500 8.500h.01",
    "bell": "M6 16V10a6 6 0 0112 0v6l2 2H4zM10 21h4",
    "tools": "M4 7h10M18 7h2M4 17h4M12 17h8M16 5v4M10 15v4",
    "shield": "M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6zM8.500 12l2.500 2.500 4.500-5",
}

def icon(name):
    return f'<span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="{ICONS[name]}"/></svg></span>'

def badge(status):
    return f'<span class="badge badge-{status}">{STATUS[status]}</span>'

def feature_cards(level):
    return '<ul class="cards">' + "".join(
        f'<li class="card">{icon(i)}<h{level}>{html.escape(n)}</h{level}><p>{html.escape(d)}</p>{badge(s)}</li>'
        for i, n, d, s in C.FEATURES) + "</ul>"

def roadmap(level, limit=None):
    empty = {"development": "Nothing has been announced as in development yet.",
             "released": "Nothing has been released yet.",
             "planned": "No planned items are listed."}
    cols = []
    for key, label in STATUS.items():
        items = [f[1] for f in C.FEATURES if f[3] == key]
        shown = items[:limit]
        body = "<ul>" + "".join(f"<li>{html.escape(n)}</li>" for n in shown) + "</ul>" if shown else f'<p class="empty">{empty[key]}</p>'
        if len(items) > len(shown):
            body += f'<p class="more">and {len(items) - len(shown)} more</p>'
        cols.append(f'<section class="column column-{key}"><h{level}>{label}</h{level}>{body}</section>')
    return f'<div class="roadmap">{"".join(cols)}</div>'

def external(url, live, label, cls=""):
    note = "" if live else ' <span class="soon">(coming soon)</span>'
    c = f' class="{cls}"' if cls else ""
    if live:
        return f'<a{c} href="{url}">{label}</a>'
    # Not online yet: don't send visitors to a dead address.
    return f'<span{c or " class=pending"}>{label}{note}</span>'

def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SRC / "assets", OUT / "assets")
    layout = (SRC / "layout.html").read_text()
    urls = []
    for page in sorted((SRC / "pages").glob("*.html")):
        head, body = page.read_text().split("\n---\n", 1)
        meta = dict(line.split(": ", 1) for line in head.splitlines())
        slug = page.name
        canonical = C.SITE_URL + "/" + ("" if slug == "index.html" else slug)
        noindex = slug in ("404.html", "get-started.html", "terms.html", "privacy-policy.html")
        if not noindex:
            urls.append(canonical)
        # The 404 page can be served from any path, so its links must be root-relative.
        base = "/" if slug == "404.html" else ""
        tokens = {
            "content": body,
            "title": meta["title"], "description": meta["description"], "canonical": canonical,
            "robots": '<meta name="robots" content="noindex">' if noindex else "",
            "features_h2": feature_cards(2), "features_h3": feature_cards(3),
            "roadmap_preview": roadmap(3, 4), "roadmap_full": roadmap(2),
            "sign_in": C.APP_SIGN_IN_URL or base + "get-started.html",
            "sign_up": C.APP_SIGN_UP_URL or base + "get-started.html",
            "support_nav": C.SUPPORT_URL if C.SUPPORT_LIVE else base + "contact.html#support",
            "support_footer": external(C.SUPPORT_URL, C.SUPPORT_LIVE, "Support"),
            "support_button": external(C.SUPPORT_URL, C.SUPPORT_LIVE, "Support and Safety resources", "button button-ghost"),
            "social": "".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in C.SOCIAL),
            "community_footer": external(C.COMMUNITY_URL, C.COMMUNITY_LIVE, "Community and Blogs"),
            "community_button": external(C.COMMUNITY_URL, C.COMMUNITY_LIVE, "Community and Blogs", "button button-ghost"),
            "support_url": C.SUPPORT_URL.removeprefix("https://"),
            "community_url": C.COMMUNITY_URL.removeprefix("https://"),
            "year": C.YEAR,
            # changes whenever the styles or script change, so browsers refetch them
            "v": hashlib.sha256((SRC / "assets/styles.css").read_bytes() + (SRC / "assets/site.js").read_bytes()).hexdigest()[:8], "base": base,
        }
        out = layout
        for _ in range(2):  # second pass fills tokens inside page content
            for k, v in tokens.items():
                out = out.replace("{{%s}}" % k, v)
        assert "{{" not in out, f"unfilled token in {slug}"
        current = "" if slug == "index.html" else slug
        href = base + (current or "index.html")
        out = out.replace(f'data-nav href="{href}"', f'data-nav href="{href}" aria-current="page"')
        (OUT / slug).write_text(out)
    (OUT / "CNAME").write_text(C.SITE_URL.removeprefix("https://") + "\n")
    (OUT / ".nojekyll").write_text("")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {C.SITE_URL}/sitemap.xml\n")
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print("Built", len(list(OUT.glob("*.html"))), "pages into docs/")

if __name__ == "__main__":
    build()
