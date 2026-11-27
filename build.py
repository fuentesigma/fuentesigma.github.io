#!/usr/bin/env python3
"""
Build the whole site from the Markdown entries.

Every directory holding an index.md is an entry. Its index.html is generated
from it, and so are the landing page, the 404 page, sitemap.xml, robots.txt
and the Atom feed. Nothing on the site is written by hand except the Markdown,
style.css and the files under assets/.

    python3 build.py            build everything
    python3 build.py --check    write nothing, exit 1 if anything is out of date

Nothing is installed and nothing is imported beyond the standard library.
"""

import datetime
import html as _html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SKIP = {"template", "assets", ".git", ".github"}

SITE = "https://fuentesigma.github.io"
AUTHOR = "J. Fuentes Aguilar"
CONTACT = "j.fuentesaquilar [at] gmail [dot] com"
TAGLINE = "Notes on theoretical physics, cosmology and scientific computing"
PROFILES = ["https://github.com/fuentesigma"]
BANNER_ALT = "A yellow tree in autumn, its leaves covering the ground of a park"


# ---------------------------------------------------------------- front matter

def split_front_matter(text):
    """Return (dict, body). The block is `key: value` lines between --- fences."""
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].strip().split("\n"):
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            text = text[end + 4:]
    return meta, text.lstrip("\n")


def long_date(iso):
    d = datetime.date.fromisoformat(iso)
    return "%d %s %d" % (d.day, d.strftime("%B"), d.year)


# ---------------------------------------------------------------- inline pass

def inline(text, eqnums):
    """Inline Markdown to HTML. Maths is lifted out before anything else runs,
    so that underscores and asterisks inside it are never read as emphasis."""
    math = []

    def lift(m):
        math.append(m.group(1))
        return "\x00M%d\x00" % (len(math) - 1)

    text = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", lift, text, flags=re.S)
    text = re.sub(r"`([^`]+)`", lambda m: "\x00C%s\x00" % _html.escape(m.group(1)), text)
    text = _html.escape(text, quote=False)

    # @eq:label becomes the number that equation carries
    text = re.sub(r"@eq:([A-Za-z0-9_-]+)",
                  lambda m: "eq.&nbsp;%s" % eqnums.get(m.group(1), "?"), text)

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = text.replace("---", "&mdash;").replace("--", "&ndash;")

    text = re.sub(r"\x00C(.*?)\x00", r"<code>\1</code>", text, flags=re.S)
    for i, m in enumerate(math):
        text = text.replace("\x00M%d\x00" % i,
                            "\\(" + m.replace("<", "&lt;").replace(">", "&gt;") + "\\)")
    return " ".join(text.split())


def plain(text):
    """Inline Markdown reduced to plain text, for attributes and metadata."""
    text = re.sub(r"\$(.+?)\$", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[*`]", "", text)


# ---------------------------------------------------------------- blocks

PY_KEYWORDS = {"def", "return", "if", "elif", "else", "for", "while", "in", "is", "not",
               "and", "or", "class", "import", "from", "break", "continue", "with",
               "as", "lambda", "yield", "True", "False", "None", "pass", "raise", "try",
               "except", "finally"}


def highlight(code, lang):
    """Escape a code excerpt and, for Python, mark keywords, strings and
    comments with the spans that style.css colours."""
    if lang != "python":
        return _html.escape(code)
    tok = re.compile(r"(#[^\n]*)|(\"[^\"\n]*\"|'[^'\n]*')|\b([A-Za-z_]\w*)\b")
    out, pos = [], 0
    for m in tok.finditer(code):
        out.append(_html.escape(code[pos:m.start()]))
        word = m.group(0)
        if m.group(1):
            out.append('<span class="c">%s</span>' % _html.escape(word))
        elif m.group(2):
            out.append('<span class="s">%s</span>' % _html.escape(word))
        elif word in PY_KEYWORDS:
            out.append('<span class="k">%s</span>' % word)
        else:
            out.append(_html.escape(word))
        pos = m.end()
    out.append(_html.escape(code[pos:]))
    return "".join(out)


def number_equations(body):
    """Assign numbers to $$...$$ blocks and map {#eq:label} to them."""
    eqnums, n = {}, 0
    for m in re.finditer(r"^\$\$(.*?)\$\$([^\n]*)$", body, re.S | re.M):
        if "{-}" in m.group(2):
            continue
        n += 1
        lab = re.search(r"\{#eq:([A-Za-z0-9_-]+)\}", m.group(2))
        if lab:
            eqnums[lab.group(1)] = n
    return eqnums


class Counters:
    def __init__(self):
        self.eq = 0
        self.fig = 0


def render_blocks(body, eqnums, count, refs=False):
    """Markdown blocks to the markup style.css provides."""
    out = []
    # blank lines inside a code fence belong to the code, not to the paragraphs
    body = re.sub(r"^```.*?^```", lambda m: re.sub(r"\n[ \t]*(?=\n)", "\n\x01", m.group(0)),
                  body, flags=re.S | re.M)
    for b in re.split(r"\n\s*\n", body):
        b = b.strip()
        if not b:
            continue

        # the site uses one level of heading and no subheadings
        if b.startswith("###"):
            sys.exit("subheadings are not used on this site: " + b.split("\n")[0])

        # display equation, numbered unless marked {-}
        m = re.match(r"^\$\$(.*?)\$\$([^\n]*)$", b, re.S)
        if m:
            tex = " ".join(m.group(1).split()).replace("<", "&lt;").replace(">", "&gt;")
            tag = ""
            if "{-}" not in m.group(2):
                count.eq += 1
                tag = '<span class="tag">(%d)</span>' % count.eq
            out.append('<div class="eq">\\[ %s \\]%s</div>' % (tex, tag))
            continue

        # aside
        if b.startswith(">"):
            txt = " ".join(l.lstrip("> ").rstrip() for l in b.split("\n"))
            out.append("<blockquote><p>%s</p></blockquote>" % inline(txt, eqnums))
            continue

        # code excerpt
        if b.startswith("```"):
            first, _, rest = b.partition("\n")
            attrs = dict(re.findall(r'(\w+)="([^"]*)"', first))
            code = rest.rsplit("```", 1)[0].rstrip("\n").replace("\x01", "")
            if attrs.get("file"):
                out.append('<div class="file"><span>%s</span><span>%s</span></div>'
                           % (_html.escape(attrs["file"]), _html.escape(attrs.get("role", ""))))
            out.append("<pre><code>%s</code></pre>" % highlight(code, attrs.get("lang", "")))
            continue

        # figure
        m = re.match(r"^!\[(.*?)\]\((.*?)\)(.*)$", b, re.S)
        if m:
            cap, src, a = m.group(1), m.group(2), dict(re.findall(r'(\w+)="([^"]*)"', m.group(3)))
            count.fig += 1
            out.append(
                '<figure>\n<img src="%s" alt="%s" width="%s" height="%s" loading="lazy" decoding="async">\n'
                '<figcaption><span class="n">Figure %d.</span> %s</figcaption>\n</figure>'
                % (_html.escape(src), _html.escape(a.get("alt") or plain(cap)),
                   a.get("width", "560"), a.get("height", "280"), count.fig, inline(cap, eqnums)))
            continue

        # table
        if b.startswith("|"):
            rows = [r for r in b.split("\n") if r.strip().startswith("|")]
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            t = ['<div class="table-wrap"><table>', "<thead><tr>"]
            t += ["<th>%s</th>" % inline(c, eqnums) for c in cells[0]]
            t += ["</tr></thead>", "<tbody>"]
            for r in cells[2:]:
                t.append("<tr>" + "".join(
                    "<td%s>%s</td>" % (' class="num"' if re.fullmatch(r"[-\u2212\d.,eE+]+", c) else "",
                                       inline(c, eqnums)) for c in r) + "</tr>")
            t += ["</tbody>", "</table></div>"]
            out.append("\n".join(t))
            continue

        # lists
        if re.match(r"^(\d+\.|[-*])\s", b):
            ordered = bool(re.match(r"^\d+\.", b))
            items = re.split(r"\n(?=(?:\d+\.|[-*])\s)", b)
            tag = "ol" if ordered else "ul"
            cls = ' class="refs"' if ordered and refs else ""
            lis = "\n".join("<li>%s</li>" % inline(re.sub(r"^(?:\d+\.|[-*])\s*", "", it.strip()), eqnums)
                            for it in items)
            out.append("<%s%s>\n%s\n</%s>" % (tag, cls, lis, tag))
            continue

        out.append("<p>%s</p>" % inline(b, eqnums))
    return "\n\n".join(out)


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def render_body(body):
    """The lede and the sections of an entry."""
    eqnums = number_equations(body)
    count = Counters()
    parts = re.split(r"^##\s+(.+)$", body, flags=re.M)
    lede = inline(parts[0].strip(), eqnums)
    sections = []
    for i in range(1, len(parts), 2):
        title, content = parts[i], parts[i + 1]
        m = re.search(r"\{#([A-Za-z0-9_-]+)\}", title)
        sid = m.group(1) if m else slugify(title)
        title = re.sub(r"\s*\{#[A-Za-z0-9_-]+\}", "", title).strip()
        refs = title.lower().startswith("reference")
        sections.append('<section id="%s">\n<h2>%s</h2>\n\n%s\n</section>'
                        % (sid, _html.escape(title), render_blocks(content.strip(), eqnums, count, refs)))
    return lede, sections


# ---------------------------------------------------------------- page shell

KATEX = '''<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<script>
document.addEventListener("DOMContentLoaded", function () {
  renderMathInElement(document.body, {
    delimiters: [
      { left: "\\\\[", right: "\\\\]", display: true },
      { left: "\\\\(", right: "\\\\)", display: false }
    ],
    macros: {
      "\\\\dd": "\\\\mathrm{d}",
      "\\\\ii": "\\\\mathrm{i}",
      "\\\\lap": "\\\\nabla^2",
      "\\\\avg": "\\\\langle #1 \\\\rangle",
      "\\\\tr": "\\\\operatorname{Tr}"
    },
    ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"],
    throwOnError: false
  });
});
</script>'''


def head(title, desc, url, kind, image=None, image_alt="", jsonld=None, katex=False, noindex=False):
    e = _html.escape
    lines = [
        "<!doctype html>",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % e(title),
        '<meta name="description" content="%s">' % e(desc),
        '<meta name="author" content="%s">' % AUTHOR,
    ]
    if noindex:
        lines.append('<meta name="robots" content="noindex">')
    else:
        lines += [
            '<link rel="canonical" href="%s">' % url,
            '<meta property="og:type" content="%s">' % kind,
            '<meta property="og:site_name" content="%s">' % AUTHOR,
            '<meta property="og:title" content="%s">' % e(title),
            '<meta property="og:description" content="%s">' % e(desc),
            '<meta property="og:url" content="%s">' % url,
        ]
        if image:
            lines += ['<meta property="og:image" content="%s">' % image,
                      '<meta property="og:image:alt" content="%s">' % e(image_alt),
                      '<meta name="twitter:card" content="summary_large_image">']
        else:
            lines.append('<meta name="twitter:card" content="summary">')
    lines += [
        '<meta name="theme-color" content="#ffffff">',
        '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',
        '<link rel="alternate" type="application/atom+xml" title="%s" href="/feed.xml">' % AUTHOR,
        '<link rel="preload" href="/assets/fonts/SourceSerif4.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="stylesheet" href="/style.css">',
    ]
    if jsonld:
        lines.append('<script type="application/ld+json">\n%s\n</script>'
                     % json.dumps(jsonld, ensure_ascii=False, indent=2).replace("</", "<\\/"))
    if katex:
        lines.append(KATEX)
    lines.append("</head>")
    return "\n".join(lines)


def footer(updated=None):
    tail = " &middot; Updated %s" % long_date(updated) if updated else ""
    return '<footer>%s &middot; %s%s</footer>' % (AUTHOR, CONTACT, tail)


PERSON = {"@type": "Person", "name": AUTHOR, "url": SITE + "/", "sameAs": PROFILES}


# ---------------------------------------------------------------- entries

def build_entry(slug, meta, body):
    url = "%s/%s/" % (SITE, slug)
    title = meta["title"]
    desc = meta["description"]
    image = "%s/%s/%s" % (SITE, slug, meta["image"]) if meta.get("image") else None
    ld = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "headline": title,
        "description": desc,
        "url": url,
        "mainEntityOfPage": url,
        "inLanguage": "en",
        "author": PERSON,
        "datePublished": meta["date"],
        "dateModified": meta.get("updated", meta["date"]),
    }
    if image:
        ld["image"] = image
    if meta.get("doi"):
        ld["sameAs"] = "https://doi.org/" + meta["doi"]

    lede, sections = render_body(body)
    return "\n".join([
        head("%s · %s" % (title, AUTHOR), desc, url, "article", image, meta.get("image_alt", ""), ld, katex=True),
        "<body>",
        '<header class="site"><a href="/">%s</a></header>' % AUTHOR,
        "<main>",
        "<article>",
        "<header>",
        "<h1>%s</h1>" % _html.escape(title),
        '<p class="year">%s</p>' % _html.escape(meta["year"]),
        '<p class="abstract">%s</p>' % lede,
        "</header>",
        "",
        "\n\n".join(sections),
        "</article>",
        "</main>",
        footer(meta.get("updated")),
        "</body>",
        "</html>",
        "",
    ])


# ---------------------------------------------------------------- site pages

def build_index(entries):
    url = SITE + "/"
    desc = "%s, by %s." % (TAGLINE, AUTHOR)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": AUTHOR, "url": url, "description": desc, "inLanguage": "en",
         "author": PERSON},
        PERSON,
    ]}
    items = []
    for slug, meta in entries:
        items.append('<li><a class="entry" href="/%s/">\n<h2>%s</h2>\n<p class="year">%s</p>\n<p>%s</p>\n</a></li>'
                     % (slug, _html.escape(meta["title"]), _html.escape(meta["year"]),
                        _html.escape(meta["summary"])))
    return "\n".join([
        head(AUTHOR, desc, url, "website", SITE + "/assets/banner-1600.jpg", BANNER_ALT, ld),
        '<body class="index">',
        "<main>",
        '<figure class="banner">',
        '<img src="/assets/banner-1000.jpg" srcset="/assets/banner-1000.jpg 1000w, /assets/banner-1600.jpg 1600w"',
        '     sizes="(min-width: 60rem) 52rem, 100vw" width="1600" height="667" fetchpriority="high"',
        '     alt="%s">' % BANNER_ALT,
        "</figure>",
        "<header>",
        "<h1>%s</h1>" % AUTHOR,
        '<p class="tagline">%s</p>' % TAGLINE,
        "</header>",
        '<ul class="entries">',
        "\n".join(items),
        "</ul>",
        "</main>",
        footer(),
        "</body>",
        "</html>",
        "",
    ])


def build_404():
    return "\n".join([
        head("Page not found · " + AUTHOR, "This page does not exist.", SITE + "/404.html", "website",
             noindex=True),
        "<body>",
        '<header class="site"><a href="/">%s</a></header>' % AUTHOR,
        "<main>",
        "<article>",
        "<header><h1>Page not found</h1></header>",
        '<p>This page does not exist. The list of entries is on the <a href="/">index</a>.</p>',
        "</article>",
        "</main>",
        footer(),
        "</body>",
        "</html>",
        "",
    ])


def build_sitemap(entries):
    newest = max(m.get("updated", m["date"]) for _, m in entries)
    urls = [(SITE + "/", newest)] + [("%s/%s/" % (SITE, s), m.get("updated", m["date"])) for s, m in entries]
    body = "\n".join("  <url><loc>%s</loc><lastmod>%s</lastmod></url>" % u for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % body)


def build_robots():
    return "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE


def build_feed(entries):
    e = _html.escape
    newest = max(m.get("updated", m["date"]) for _, m in entries)
    items = []
    for slug, m in entries:
        url = "%s/%s/" % (SITE, slug)
        items.append(
            "  <entry>\n    <title>%s</title>\n    <link href=\"%s\"/>\n    <id>%s</id>\n"
            "    <published>%sT00:00:00Z</published>\n    <updated>%sT00:00:00Z</updated>\n"
            "    <summary>%s</summary>\n  </entry>"
            % (e(m["title"]), url, url, m["date"], m.get("updated", m["date"]), e(m["summary"])))
    return ('<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
            "  <title>%s</title>\n  <subtitle>%s</subtitle>\n  <link href=\"%s/\"/>\n"
            "  <link rel=\"self\" href=\"%s/feed.xml\"/>\n  <id>%s/</id>\n  <updated>%sT00:00:00Z</updated>\n"
            "  <author><name>%s</name></author>\n%s\n</feed>\n"
            % (AUTHOR, TAGLINE, SITE, SITE, SITE, newest, AUTHOR, "\n".join(items)))


# ---------------------------------------------------------------- main

def main():
    check = "--check" in sys.argv
    entries = []
    for d in sorted(os.listdir(ROOT)):
        src = os.path.join(ROOT, d, "index.md")
        if d in SKIP or not os.path.isfile(src):
            continue
        meta, body = split_front_matter(open(src, encoding="utf-8").read())
        for key in ("title", "year", "description", "summary", "date"):
            if not meta.get(key):
                sys.exit("%s/index.md has no %s in its front matter" % (d, key))
        entries.append((d, meta, body))

    # newest first by the date each entry was published, then alphabetically
    entries.sort(key=lambda x: x[0])
    entries.sort(key=lambda x: x[1]["date"], reverse=True)
    listed = [(s, m) for s, m, _ in entries]

    outputs = {os.path.join(s, "index.html"): build_entry(s, m, b) for s, m, b in entries}
    outputs.update({
        "index.html": build_index(listed),
        "404.html": build_404(),
        "sitemap.xml": build_sitemap(listed),
        "robots.txt": build_robots(),
        "feed.xml": build_feed(listed),
    })

    stale = []
    for rel, text in outputs.items():
        path = os.path.join(ROOT, rel)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old != text:
            stale.append(rel)
            if not check:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
        print("  %-20s %s" % (rel, "unchanged" if old == text else
                               "out of date" if check else "written"))
    if check and stale:
        sys.exit(1)


if __name__ == "__main__":
    main()
