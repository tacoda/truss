#!/usr/bin/env python3
"""Build the Truss documentation website (this gh-pages branch) from the
sources on the main branch.

Reads docs/language (the language manual), the repo README, docs/compiler,
library/**/*.md (standard library docs), and programs/ (example projects)
from `main` via git, and writes a static site to the output directory.

Usage:  python3 tools/build_site.py            # build into repo root
        python3 tools/build_site.py --out DIR  # build elsewhere
"""

import argparse
import html
import json
import os
import re
import subprocess

REPO = "finiteloop/truss"
GITHUB = "https://github.com/" + REPO
MAIN = "main"


def origin_github():
    """Web URL of the origin remote (where the built commit lives)."""
    url = git("remote", "get-url", "origin").strip()
    m = re.match(r"(?:https://github\.com/|[^@]+@github\.com:|[^:]+:)([^/]+/[^/]+?)(?:\.git)?$", url)
    return "https://github.com/" + m.group(1) if m else GITHUB

LANG_DIR = "docs/language"
COMPILER_DIR = "docs/compiler"

# Manual chapter order, grouped into sidebar sections.
MANUAL_SECTIONS = [
    ("I. Getting started", ["01-getting-started", "02-binary-frame"]),
    ("II. The core language", ["03-values-and-control-flow", "04-records-and-enums",
                                "05-ownership-and-borrowing", "06-errors-and-cleanup"]),
    ("III. Packages and guarantees", ["07-packages-and-providers", "08-effects-and-host-interfaces",
                                      "09-writing-contracts", "10-proving-a-contract",
                                      "11-generics-storage-collections", "12-testing", "13-reusing-proofs"]),
    ("IV. Building real programs", ["14-bytes-text-streams", "15-directory-manifest",
                                    "16-concurrency", "17-http-service"]),
    ("Reference", ["reference-language", "reference-toolchain", "compatibility", "reference-library"]),
]

EXAMPLES = ["checked-store", "directory-manifest", "frame-check", "http-client",
            "parallel-pipeline", "sqlite-tool", "web-database"]

EXAMPLE_FALLBACK_BLURB = {
    "checked-store": "Publish and check package proofs with direct provider publication and pinned imports in both compilers.",
    "frame-check": "Check a binary frame length through a public contract and conforming providers.",
}

# Extensions eligible for source-viewer pages when linked; mapped to a pandoc lexer.
LEXERS = {
    ".truss": "rust", ".rs": "rust", ".sh": "bash", ".py": "python", ".sql": "sql",
    ".go": "go", ".lean": "haskell", ".lock": "text", ".tests": "text",
}

LINK_RE = re.compile(r"\]\(([^)\s]+)([^)]*)\)")


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def read_main(path):
    return git("show", f"{MAIN}:{path}")


def list_main(*paths):
    out = git("ls-tree", "-r", "--name-only", MAIN, "--", *paths)
    return [l for l in out.splitlines() if l]


def pandoc_fragment(text):
    r = subprocess.run(
        ["pandoc", "-f", "gfm", "-t", "html", "--highlight-style=pygments", "--wrap=none"],
        input=text, capture_output=True, text=True, check=True)
    return r.stdout


# ---------------------------------------------------------------- site paths

def site_path_for_md(repo_path):
    """Map a rendered markdown file to its site path (root-relative), or None."""
    if not repo_path.endswith(".md"):
        return None
    if repo_path == "README.md":
        return "about.html"
    if repo_path == f"{LANG_DIR}/README.md":
        return "index.html"
    if repo_path.startswith(LANG_DIR + "/"):
        return os.path.splitext(os.path.basename(repo_path))[0] + ".html"
    if repo_path == f"{COMPILER_DIR}/README.md":
        return "compiler/index.html"
    if repo_path.startswith(COMPILER_DIR + "/"):
        return "compiler/" + os.path.splitext(os.path.basename(repo_path))[0] + ".html"
    if repo_path.startswith("programs/"):
        rest = repo_path[len("programs/"):]
        prog, _, tail = rest.partition("/")
        if tail in ("", "README.md"):
            return f"examples/{prog}/index.html"
        return f"examples/{prog}/files/{tail}.html"
    if repo_path.startswith("library/"):
        rest = repo_path[len("library/"):]
        if os.path.basename(rest) == "README.md":
            d = os.path.dirname(rest)
            return "library/index.html" if d == "" else f"library/{d}/index.html"
        return f"library/{os.path.splitext(rest)[0]}.html"
    return None


def site_path_for_file(repo_path):
    """Source-viewer page for a linked non-md file (root-relative site path)."""
    if repo_path.startswith("programs/"):
        rest = repo_path[len("programs/"):]
        prog, _, tail = rest.partition("/")
        return f"examples/{prog}/files/{tail}.html"
    return repo_path + ".html"


def site_path_for_dir(repo_path):
    repo_path = repo_path.strip("/")
    if repo_path.startswith("programs/"):
        return f"examples/{repo_path[len('programs/'):]}/index.html"
    if repo_path in ("docs/language", "docs"):
        return "index.html"
    if repo_path == COMPILER_DIR:
        return "compiler/index.html"
    return repo_path + "/index.html"


# ---------------------------------------------------------------- link rewrite

def md_variant(site_html_path):
    """Markdown twin of a generated HTML page."""
    if site_html_path.endswith(".html"):
        return site_html_path[:-5] + ".md"
    return site_html_path + ".md"


def rewrite_links(md_text, base_dir, md=False):
    """Rewrite markdown link targets to {{SITE}}/... tokens or GitHub URLs.

    With md=True, in-site links point at the markdown twins (.md) instead of
    the HTML pages. Returns (text, set_of_repo_paths_referenced)."""
    referenced = set()

    def site_link(sp, anchor):
        if md:
            sp = md_variant(sp)
        return f"]({{{{SITE}}}}/{sp}{anchor})"

    def repl(m):
        target = m.group(1) + m.group(2)
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            return m.group(0)
        path, _, anchor = target.partition("#")
        anchor = ("#" + anchor) if anchor else ""
        if not path:
            return m.group(0)
        repo_rel = os.path.normpath(os.path.join(base_dir, path))
        referenced.add(repo_rel)
        # test trees under library/ and programs/ are not rendered; link out
        if repo_rel.split("/")[0] in ("library", "programs") and \
                re.search(r"/(tests?)(/|$)", repo_rel):
            kind = "tree" if path.endswith("/") else "blob"
            return f"]({GITHUB}/{kind}/{MAIN}/{repo_rel}{anchor})"
        sp = site_path_for_md(repo_rel)
        if sp:
            return site_link(sp, anchor)
        if os.path.splitext(repo_rel)[1] in LEXERS:
            return site_link(site_path_for_file(repo_rel), anchor)
        if repo_rel in DIR_PAGES:
            return site_link(site_path_for_dir(repo_rel), anchor)
        kind = "tree" if path.endswith("/") else "blob"
        return f"]({GITHUB}/{kind}/{MAIN}/{repo_rel}{anchor})"

    return LINK_RE.sub(repl, md_text), referenced


# ---------------------------------------------------------------- templates

PAGE_TMPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Truss</title>
<link rel="stylesheet" href="{p}assets/highlight.css">
<link rel="stylesheet" href="{p}assets/style.css">
</head>
<body>
<header class="topbar">
  <button id="nav-toggle" aria-label="Toggle navigation">☰</button>
  <a class="brand" href="{p}index.html">Truss <span>Language Manual</span></a>
  <nav class="topnav">
    <a href="{p}about.html">About</a>
    <a href="{p}examples/index.html">Examples</a>
    <a href="{p}library/index.html">Standard library</a>
    <a href="{p}compiler/index.html">Compiler</a>
    <a href="{p}agents.html">Agents</a>
    <a href="{GITHUB}">GitHub ↗</a>
  </nav>
</header>
<div class="layout">
  <aside class="sidebar" id="sidebar">
    <input id="search" type="search" placeholder="Search the docs…" autocomplete="off">
    <div id="search-results" class="hidden"></div>
    <nav class="sidenav">
{sidebar}
    </nav>
  </aside>
  <main class="content">
{content}
{prevnext}
<footer class="site-footer">Built from <code>main</code> @ <a href="{origin}/commit/{commit_sha}">{commit_short}</a></footer>
  </main>
</div>
<script src="{p}assets/search-index.js"></script>
<script src="{p}assets/site.js"></script>
</body>
</html>
"""

SOURCE_TMPL = """<div class="src-head">
  <div class="breadcrumb">{breadcrumb}</div>
  <a class="gh-link" href="{gh_url}">View on GitHub ↗</a>
</div>
<h1 class="src-title">{fname}</h1>
{code}
"""


def esc(s):
    return html.escape(s, quote=True)


def first_heading(md_text):
    for line in md_text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def blurb(md_text, maxlen=220):
    paras = [p.strip() for p in md_text.split("\n\n") if p.strip()]
    for p in paras[1:] if paras and paras[0].startswith("#") else paras:
        text = re.sub(r"[`*_\[\]()]", "", p)
        text = re.sub(r"<[^>]+>", "", text)
        if len(text) > 40:
            return (text[:maxlen] + "…") if len(text) > maxlen else text
    return ""


# ---------------------------------------------------------------- globals filled in main

titles = {}
titles_by_site = {}
SOURCE_FILES = set()
DIR_PAGES = set()
COMMIT_SHA = ""
ORIGIN = GITHUB


def sidebar_html():
    parts = ['<div class="nav-section"><div class="nav-title">Language manual</div><ul>']
    for sec, chapters in MANUAL_SECTIONS:
        parts.append(f'<li class="nav-group"><span>{esc(sec)}</span><ul>')
        for ch in chapters:
            sp = site_path_for_md(f"{LANG_DIR}/{ch}.md")
            parts.append(f'<li><a href="{{{{SITE}}}}/{sp}" data-page="{sp}">{esc(titles[ch])}</a></li>')
        parts.append("</ul></li>")
    parts.append("</ul></div>")
    parts.append('<div class="nav-section"><div class="nav-title">More</div><ul>'
                 '<li><a href="{{SITE}}/about.html" data-page="about.html">About Truss</a></li>'
                 '<li><a href="{{SITE}}/examples/index.html" data-page="examples/index.html">Example programs</a></li>'
                 '<li><a href="{{SITE}}/library/index.html" data-page="library/index.html">Standard library</a></li>'
                 '<li><a href="{{SITE}}/compiler/index.html" data-page="compiler/index.html">Compiler docs</a></li>'
                 "</ul></div>")
    return "\n".join(parts)


def render_page(out_root, site_path, title, content, prevnext=""):
    depth = site_path.count("/")
    p = "../" * depth
    sb = sidebar_html().replace("{{SITE}}/", p)
    doc = PAGE_TMPL.format(title=esc(title), p=p, GITHUB=GITHUB, sidebar=sb,
                           content=content, prevnext=prevnext, origin=ORIGIN,
                           commit_sha=COMMIT_SHA, commit_short=COMMIT_SHA[:12])
    path = os.path.join(out_root, site_path)
    os.makedirs(os.path.dirname(path) or out_root, exist_ok=True)
    with open(path, "w") as f:
        f.write(doc)


def prevnext_html(site_path, ordered):
    if site_path not in ordered:
        return ""
    i = ordered.index(site_path)
    here = os.path.dirname(site_path) or "."
    links = []
    if i > 0:
        links.append(f'<a class="prev" href="{os.path.relpath(ordered[i-1], here)}">← {esc(titles_by_site[ordered[i-1]])}</a>')
    if i < len(ordered) - 1:
        links.append(f'<a class="next" href="{os.path.relpath(ordered[i+1], here)}">{esc(titles_by_site[ordered[i+1]])} →</a>')
    return '<nav class="prevnext">' + "".join(links) + "</nav>"


# ---------------------------------------------------------------- main build

def main():
    global SOURCE_FILES, DIR_PAGES, titles, titles_by_site
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=".")
    ap.add_argument("--base-url", default="",
                    help="Absolute base URL for llms.txt links (default: relative links)")
    args = ap.parse_args()
    out = os.path.abspath(args.out)
    base_url = args.base_url.rstrip("/") + "/" if args.base_url else ""
    global COMMIT_SHA, ORIGIN
    COMMIT_SHA = git("rev-parse", MAIN).strip()
    ORIGIN = origin_github()
    os.makedirs(os.path.join(out, "assets"), exist_ok=True)

    # 1. collect markdown sources from main
    md_files = [f for f in list_main(LANG_DIR, COMPILER_DIR, "library", "programs")
                if f.endswith(".md")]
    md_files = [f for f in md_files if "/tests/" not in f and "/test/" not in f]
    md_files = sorted(set(md_files + ["README.md"]))

    contents = {f: read_main(f) for f in md_files}
    for f in md_files:
        key = os.path.splitext(os.path.basename(f))[0]
        titles[key] = first_heading(contents[f]) or key

    # 2. scan link targets to learn which source files and directories need pages
    all_refs = set()
    for f in md_files:
        _, refs = rewrite_links(contents[f], os.path.dirname(f))
        all_refs |= refs
    SOURCE_FILES = {r for r in all_refs
                    if os.path.splitext(r)[1] in LEXERS and not r.endswith(".md")}
    DIR_PAGES = {r for r in all_refs if r not in SOURCE_FILES and not site_path_for_md(r)}
    for f in list(md_files) + sorted(SOURCE_FILES):  # dirs holding pages get an index
        d = os.path.dirname(f)
        while d:
            DIR_PAGES.add(d)
            d = os.path.dirname(d)
    DIR_PAGES.add("docs")
    DIR_PAGES = {d for d in DIR_PAGES if d.split("/")[0] in ("library", "programs", "docs")}

    # 3. render markdown pages (links still contain {{SITE}} tokens);
    #    each page also gets a markdown twin for agent consumption
    search_index = []
    for f in md_files:
        sp = site_path_for_md(f)
        if not sp:
            continue
        text, _ = rewrite_links(contents[f], os.path.dirname(f))
        text_md, _ = rewrite_links(contents[f], os.path.dirname(f), md=True)
        frag = pandoc_fragment(text)
        title = first_heading(contents[f]) or os.path.basename(f)
        titles_by_site[sp] = title
        render_page(out, sp, title, frag)
        md_path = os.path.join(out, md_variant(sp))
        os.makedirs(os.path.dirname(md_path) or out, exist_ok=True)
        with open(md_path, "w") as fh:
            fh.write(f"<!-- source: {f} · built from main @ {COMMIT_SHA} -->\n\n"
                     + text_md.replace("{{SITE}}/", "../" * md_variant(sp).count("/")))
        stripped = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", frag)).strip()
        search_index.append({"t": title, "u": sp, "d": stripped[:400]})

    # 4. resolve {{SITE}} tokens per page depth
    for f in md_files:
        sp = site_path_for_md(f)
        if not sp:
            continue
        path = os.path.join(out, sp)
        with open(path) as fh:
            doc = fh.read()
        doc = doc.replace("{{SITE}}/", "../" * sp.count("/"))
        with open(path, "w") as fh:
            fh.write(doc)

    # 5. prev/next pagination across the manual
    manual_order = [site_path_for_md(f"{LANG_DIR}/{c}.md")
                    for _, chs in MANUAL_SECTIONS for c in chs]
    for sp in manual_order:
        path = os.path.join(out, sp)
        with open(path) as fh:
            doc = fh.read()
        doc = doc.replace("\n  </main>", prevnext_html(sp, manual_order) + "\n  </main>")
        with open(path, "w") as fh:
            fh.write(doc)

    # 6. source-viewer pages for linked non-md files
    for r in sorted(SOURCE_FILES):
        try:
            content = read_main(r)
        except subprocess.CalledProcessError:
            continue
        lexer = LEXERS.get(os.path.splitext(r)[1], "text")
        body = content if content.endswith("\n") else content + "\n"
        code = pandoc_fragment(f"```{lexer}\n{body}```\n")
        sp = site_path_for_file(r)
        breadcrumb = " / ".join(esc(x) for x in r.split("/"))
        page_body = SOURCE_TMPL.format(breadcrumb=breadcrumb, gh_url=f"{GITHUB}/blob/{MAIN}/{r}",
                                       fname=esc(os.path.basename(r)), code=code)
        render_page(out, sp, f"{os.path.basename(r)} · {r}", page_body)
        # markdown twin: the raw source, consumable directly by agents
        md_path = os.path.join(out, md_variant(sp))
        os.makedirs(os.path.dirname(md_path) or out, exist_ok=True)
        with open(md_path, "w") as fh:
            fh.write(f"<!-- source: {r} · built from main @ {COMMIT_SHA} -->\n\n```{lexer}\n{body}```\n")

    # 7. directory index pages for dirs that have no README page of their own
    rendered = {site_path_for_md(f) for f in md_files}
    for d in sorted(DIR_PAGES, key=len, reverse=True):
        sp = site_path_for_dir(d)
        if sp in rendered:
            continue
        here = os.path.dirname(sp) or "."
        kids, subs = set(), set()
        for f in md_files:
            if f.startswith(d + "/"):
                rest = f[len(d) + 1:]
                if "/" in rest:
                    subs.add(rest.split("/")[0])
                else:
                    kids.add(site_path_for_md(f))
        for s in SOURCE_FILES:
            if s.startswith(d + "/"):
                rest = s[len(d) + 1:]
                if "/" in rest:
                    subs.add(rest.split("/")[0])
                else:
                    kids.add(site_path_for_file(s))
        items = "".join(
            f'<li><a href="{esc(os.path.relpath(k, here))}">{esc(os.path.basename(k))}</a></li>'
            for k in sorted(kids))
        subitems = "".join(
            f'<li><a href="{esc(os.path.relpath(site_path_for_dir(d + "/" + s), here))}">{esc(s)}/</a></li>'
            for s in sorted(subs))
        body = (f'<h1><code>{esc(d)}/</code></h1>'
                f'<p><a href="{GITHUB}/tree/{MAIN}/{d}">View this directory on GitHub ↗</a></p>'
                + (f'<h2>Pages</h2><ul>{items}</ul>' if items else "")
                + (f'<h2>Subdirectories</h2><ul>{subitems}</ul>' if subitems else ""))
        render_page(out, sp, d, body)
        md_lines = [f"# `{d}/`", "", f"View on GitHub: {GITHUB}/tree/{MAIN}/{d}", ""]
        if kids:
            md_lines.append("## Pages")
            md_lines += [f"- [{os.path.basename(k)}]({os.path.relpath(md_variant(k), os.path.dirname(md_variant(sp)) or '.')})"
                         for k in sorted(kids)]
        if subs:
            md_lines.append("## Subdirectories")
            md_lines += [f"- [{s}/]({os.path.relpath(md_variant(site_path_for_dir(d + '/' + s)), os.path.dirname(md_variant(sp)) or '.')})"
                         for s in sorted(subs)]
        md_path = os.path.join(out, md_variant(sp))
        with open(md_path, "w") as fh:
            fh.write("\n".join(md_lines) + "\n")

    # 8. examples landing page
    cards = []
    for prog in EXAMPLES:
        readme = f"programs/{prog}/README.md"
        if readme in contents:
            t = first_heading(contents[readme]) or prog
            b = blurb(contents[readme])
        else:
            t, b = prog, EXAMPLE_FALLBACK_BLURB.get(prog, "")
        cards.append(f'<a class="card" href="{prog}/index.html"><h3>{esc(t)}</h3><p>{esc(b)}</p></a>')
    body = ('<h1>Example programs</h1><p>Complete Truss projects that the manual builds step by step.</p>'
            '<div class="cards">' + "".join(cards) + "</div>")
    render_page(out, "examples/index.html", "Example programs", body)
    search_index.append({"t": "Example programs", "u": "examples/index.html",
                         "d": "Example Truss projects: " + ", ".join(EXAMPLES)})
    md_path = os.path.join(out, "examples/index.md")
    with open(md_path, "w") as fh:
        fh.write("# Example programs\n\n" + "\n".join(
            f"- [{t}]({prog}/index.md)" for prog, t in
            [(p, (first_heading(contents[f'programs/{p}/README.md']) if f'programs/{p}/README.md' in contents else p))
             for p in EXAMPLES]) + "\n")

    # 8.5 agents view: agents.md/agents.html + llms.txt index
    agents_md = """# Agents: consuming this site as markdown

Every HTML page on this site has a markdown twin: replace the `.html`
extension with `.md` (directory pages use `index.md`). Markdown twins of
source files contain the raw file contents in a fenced code block.

- [llms.txt]({{SITE}}/llms.txt) — machine-readable index of this site (llms.txt format)

Every page footer shows the `main` commit the site was built from, and each
markdown twin carries it in a `<!-- built from main @ … -->` comment.
- [Language manual]({{SITE}}/index.md)
- [Example programs]({{SITE}}/examples/index.md)
- [Standard library]({{SITE}}/library/index.md)
- [Compiler docs]({{SITE}}/compiler/index.md)
"""
    frag = pandoc_fragment(agents_md)
    render_page(out, "agents.html", "Agents: markdown view", frag)
    with open(os.path.join(out, "agents.html")) as fh:
        doc = fh.read()
    with open(os.path.join(out, "agents.html"), "w") as fh:
        fh.write(doc.replace("{{SITE}}/", ""))  # agents.html lives at the root
    with open(os.path.join(out, "agents.md"), "w") as fh:
        fh.write(agents_md.replace("{{SITE}}/", ""))
    search_index.append({"t": "Agents: markdown view", "u": "agents.html",
                         "d": "Consume this site as markdown: every page has a .md twin; see llms.txt."})

    llms = ["# Truss Language Manual", "",
            "> Truss is a systems programming language designed for agent-written software. "
            "Functions declare what they return, what state they can change, and what callers "
            "must establish; the build checks those promises. This site is the language manual, "
            "example programs, standard library docs, and compiler docs.", "",
            "## Language manual"]
    for _, chs in MANUAL_SECTIONS:
        for c in chs:
            f = f"{LANG_DIR}/{c}.md"
            t = first_heading(contents[f])
            llms.append(f"- [{t}]({base_url}{c}.md)")
    llms += ["", "## Reference"]
    for c in ["reference-language", "reference-toolchain", "compatibility", "reference-library"]:
        f = f"{LANG_DIR}/{c}.md"
        llms.append(f"- [{first_heading(contents[f])}]({base_url}{c}.md)")
    llms += ["", "## More",
             f"- [About Truss]({base_url}about.md)",
             f"- [Example programs]({base_url}examples/index.md)",
             f"- [Standard library]({base_url}library/index.md)",
             f"- [Compiler docs]({base_url}compiler/index.md)",
             f"- [Agents: markdown view of this site]({base_url}agents.md)", "",
             "## Optional",
             f"- Source files linked from the docs, e.g. [frame-check main.truss]({base_url}examples/frame-check/files/main.truss.md)"]
    with open(os.path.join(out, "llms.txt"), "w") as fh:
        fh.write("\n".join(llms) + "\n")

    # 9. search index and syntax-highlight theme
    with open(os.path.join(out, "assets/search-index.js"), "w") as fh:
        fh.write("window.TRUSS_SEARCH=" + json.dumps(search_index) + ";\n")
    css = subprocess.run(["pandoc", "--print-highlight-style=pygments"],
                         capture_output=True, text=True, check=True).stdout
    with open(os.path.join(out, "assets/highlight.css"), "w") as fh:
        fh.write(css)

    print(f"Built site into {out}: {len([f for f in md_files if site_path_for_md(f)])} doc pages, "
          f"{len(SOURCE_FILES)} source pages, {len(DIR_PAGES)} directory indexes, "
          f"{len(search_index)} search entries.")


if __name__ == "__main__":
    main()
