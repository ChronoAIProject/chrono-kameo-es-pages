"""Localize the bundled project homepage and guide, using tbook's published URL map."""

from html import escape, unescape
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import quote

LAYER = Path(__file__).resolve().parent
EDITIONS = {"zh": ("zh-CN", "中文"), "en": ("en", "English")}


def relative(target: str, page: str) -> str:
    """Return a link between two site-relative URLs (directory URLs end with /)."""
    path, separator, query = target.partition("?")
    href = posixpath.relpath(path or ".", posixpath.dirname(page) or ".")
    return quote(href) + ("/" if not path or path.endswith("/") else "") + separator + query


def render(source: Path, page: str, lang: str, explicit: bool, paths: dict, targets: dict) -> str:
    html = source.read_text(encoding="utf-8")
    if not targets["theme"]:
        html = re.sub(r'  <link rel="stylesheet" data-route="theme"[^>]*>\n', "", html)

    # Ordinary hrefs in the standalone sources still work at their neutral URLs.
    # Only the marked links and path examples refer to the site's localized routes.
    def href(match: re.Match) -> str:
        route, fragment = match.groups()
        return f'href="{escape(relative(targets[route], page))}{fragment or ""}"'

    html = re.sub(r'data-route="(\w+)" href="[^"#]*(#[^"]*)?"', href, html)
    html = re.sub(r'<code data-path="(\w+)">[^<]*</code>',
                  lambda m: f'<code>{escape(targets[m[1]] or "./")}</code>', html)
    choices = {code: relative(target, page) for code, target in paths.items()}
    meta = {code: {"bcp47": EDITIONS[code][0]} for code in paths}
    attrs = {"data-langs": " ".join(paths), "data-default-lang": next(iter(paths)),
             "data-lang-meta": json.dumps(meta), "data-page-lang": lang if explicit else "",
             "data-language-paths": json.dumps(choices if explicit or paths[lang] != page else {})}
    head = " ".join(f'{key}="{escape(value)}"' for key, value in attrs.items())
    html = html.replace("<html ", f"<html {head} ", 1)
    html = html.replace("</head>", f'  <script src="{relative("assets/site.js", page)}"></script>\n</head>', 1)
    links = []
    if len(paths) > 1:
        for code, dest in choices.items():
            tag, name = EDITIONS[code]
            current = ' aria-current="page"' if code == lang else ""
            links.append(f'<a lang="{tag}" hreflang="{tag}" href="{escape(dest)}" '
                         f'data-lang-set="{code}"{current}>{name}</a>')
    return html.replace("<!-- language links -->", "\n        ".join(links))


def publish(out: Path, options: dict, languages: list[str]) -> None:
    mounts = {source: route + "/" for route, source in options.get("mounts", {}).items()}
    guide_mount = mounts.get("pages/chrono/public", "")
    sources = {}
    if options.get("homepage") == "pages/chrono/home.html":
        sources["home"] = LAYER / "home.html"
    if guide_mount:
        sources["guide"] = LAYER / "public/guide/index.html"
    if not sources:
        return

    catalogue = "library/" if options.get("homepage") else ""
    index = (out / catalogue / "index.html").read_text(encoding="utf-8")
    match = re.search(r' data-language-paths="([^"]+)"', index)
    prefixes = json.loads(unescape(match[1])) if match else {}
    langs = [lang for lang in languages if lang in EDITIONS] or ["en"]
    neutral = {"home": "", "guide": (guide_mount or "project/") + "guide/"}
    localized = {"home": guide_mount or "home.html", "guide": guide_mount + "guide/"}
    routes = {}
    for lang in langs:
        targets = dict(neutral, catalogue=catalogue, theme=options.get("stylesheet", ""))
        if lang in prefixes:
            targets["catalogue"] = lang + "/"
        elif len(languages) > 1:
            targets["catalogue"] += "?lang=" + lang
        for kind in sources:
            if lang in prefixes:
                targets[kind] = f"{lang}/{localized[kind]}"
            elif len(languages) > 1:
                # A book owns this language prefix. Stay inside the layer's catalogue or mount.
                targets[kind] = f"{catalogue or guide_mount}{lang}/{kind}.html"
        routes[lang] = targets

    for kind, english in sources.items():
        paths = {lang: routes[lang][kind] for lang in langs}
        pages = {neutral[kind]: langs[0], **{page: lang for lang, page in paths.items()}}
        for page, lang in pages.items():
            source = english if lang == "en" else LAYER / "locales" / lang / f"{kind}.html"
            targets = dict(routes[lang], layout=mounts.get("pages/chrono/styles", "styles/") + kind + ".css")
            html = render(source, page, lang, page != neutral[kind], paths, targets)
            destination = out / (page + "index.html" if not page or page.endswith("/") else page)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(html, encoding="utf-8")

    if "home" in sources:
        # tbook links the catalogue logo to the neutral custom homepage. Make the
        # return trip language-specific too, including for readers without JS.
        for lang in langs:
            if lang in prefixes:
                page = out / lang / "index.html"
                html = page.read_text(encoding="utf-8")
                link = relative(routes[lang]["home"], lang + "/")
                html = html.replace('class="logo" href="../"', f'class="logo" href="{escape(link)}"', 1)
                page.write_text(html, encoding="utf-8")
