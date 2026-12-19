# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown-it-py>=3.0", "mdit-py-plugins>=0.4"]
# ///
"""Build the HTML artifact page from a chapter summary .md (the single source).

Usage:  uv run <this file> path/to/chN_summary.md [--force]
Writes chN_summary.html next to the .md. Nothing is written when a check fails.

If an .html is already there and holds more figures than this build, the script stops and leaves
it alone: that page is probably ahead of the .md. --force overwrites it.

If the .md's folder has a make_figures.py, its main(out_dir) is called first with
<folder>/figures, so the SVGs are always redrawn from code before the page is built.
make_figures.py can `from figkit import ...` (this script's folder is put on sys.path).

Conventions read from the .md:
  <!-- artifact-title: ... -->     page <title>
  <!-- artifact-search: ... -->    <meta name="claude:search">
  ![alt](figures/x.svg), alone in its paragraph   -> <figure> with the SVG inlined
  ![alt](figures/x.png), also jpg/jpeg/gif/webp   -> <figure> with the image inlined as a data URI
  ```html figure block                            -> <figure> holding the block's HTML as written
  ```mermaid block                                -> <figure> rendered by Mermaid
  An italic paragraph right after any of these is its caption. An image without one takes its alt
  text as the caption. An image or html figure with neither stops the build.
  A ```mermaid block with NO caption is the chapter map: shown wide, in a scroll box.
  $...$ and $$...$$                               -> KaTeX
"""
import base64
import html
import importlib.util
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin

KATEX = "https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9"
MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.min.js"
FONTS = ("https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@500;600;700"
         "&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap")
IMG = "svg|png|jpe?g|gif|webp"  # image files that become figures
MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "gif": "image/gif", "webp": "image/webp"}

CSS = r"""
/* Layout idea: a reading column with a sticky section list; figures sit on their own chart surface. */
:root{
  --plane:#f5f6f8; --surface:#ffffff; --ink:#191b1f; --ink-2:#5a6270; --rule:#dde0e6; --accent:#1b5fbf;
  --font-display:"Be Vietnam Pro",system-ui,-apple-system,"Segoe UI",sans-serif;
  --font-body:"Source Serif 4","Iowan Old Style",Georgia,serif;
  --c-surface:#ffffff; --c-ink:#191919; --c-ink2:#666666; --c-grid:#e7e7e7; --c-axis:#c2c2c2;
  --s1:#257de0; --s2:#f47230; --s3:#00b894; --neg:#ec4647; --wash:#f1f3f6;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    color-scheme:dark;
    --plane:#0e0f11; --surface:#17181b; --ink:#ecedef; --ink-2:#a2a9b4; --rule:#2c2f36; --accent:#8ab8ff;
    --c-surface:#191919; --c-ink:#efefef; --c-ink2:#9c9c9c; --c-grid:#303030; --c-axis:#474747;
    --s1:#338ced; --s2:#e76624; --s3:#00a888; --neg:#eb6263; --wash:#22252b;
  }
}
:root[data-theme="dark"]{
  color-scheme:dark;
  --plane:#0e0f11; --surface:#17181b; --ink:#ecedef; --ink-2:#a2a9b4; --rule:#2c2f36; --accent:#8ab8ff;
  --c-surface:#191919; --c-ink:#efefef; --c-ink2:#9c9c9c; --c-grid:#303030; --c-axis:#474747;
  --s1:#338ced; --s2:#e76624; --s3:#00a888; --neg:#eb6263; --wash:#22252b;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--plane);color:var(--ink);font-family:var(--font-body);font-size:17px;line-height:1.62}
.layout{display:grid;grid-template-columns:minmax(0,1fr);gap:32px;max-width:1180px;margin:0 auto;padding:28px 20px 80px}
@media (min-width:1080px){.layout{grid-template-columns:250px minmax(0,1fr)}}
nav.toc{font-family:var(--font-display);font-size:13.5px;line-height:1.35}
nav.toc summary{cursor:pointer;font-weight:600;padding:6px 0;color:var(--ink)}
nav.toc ol{list-style:none;margin:6px 0 0;padding:0;display:flex;flex-direction:column;gap:2px}
nav.toc a{display:block;padding:4px 8px;border-left:2px solid transparent;color:var(--ink-2);text-decoration:none;border-radius:0 4px 4px 0}
nav.toc a:hover{color:var(--ink);background:var(--wash)}
nav.toc a:focus-visible, a:focus-visible, summary:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
nav.toc a.active{color:var(--accent);border-left-color:var(--accent);font-weight:600}
nav.toc li.l4 a{padding-left:20px;font-size:13px}
@media (min-width:1080px){
  nav.toc{position:sticky;top:20px;align-self:start;max-height:calc(100vh - 40px);overflow-y:auto;padding-right:4px}
  nav.toc summary{list-style:none;cursor:default}
  nav.toc summary::-webkit-details-marker{display:none}
}
main{min-width:0}
main>*{max-width:72ch}
h1,h2,h3,h4{font-family:var(--font-display);line-height:1.25;text-wrap:balance;color:var(--ink)}
h1{font-size:30px;font-weight:700;margin:0 0 14px}
h2{font-size:23px;font-weight:700;margin:52px 0 14px;padding-top:18px;border-top:1px solid var(--rule)}
h3{font-size:19px;font-weight:600;margin:40px 0 10px}
h4{font-size:16.5px;font-weight:600;margin:30px 0 8px;color:var(--accent)}
p{margin:0 0 14px}
ul,ol{margin:0 0 14px;padding-left:22px;display:flex;flex-direction:column;gap:8px}
li>ul,li>ol{margin:8px 0 0}
li>p{margin:0}
main li>strong:first-child{font-weight:600}
a{color:var(--accent)}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.86em;background:var(--wash);padding:1px 5px;border-radius:4px}
pre:not(.mermaid){overflow-x:auto;margin:6px 0 18px;padding:12px 14px;background:var(--wash);border-radius:8px;font-size:14px;line-height:1.5}
pre:not(.mermaid) code{background:none;padding:0;font-size:inherit}
.table-wrap{overflow-x:auto;margin:6px 0 18px}
table{border-collapse:collapse;font-family:var(--font-display);font-size:14px;font-variant-numeric:tabular-nums;min-width:60%}
th,td{padding:7px 12px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:top}
th{font-weight:600;color:var(--ink-2);border-bottom-color:var(--ink-2)}
td[style*="right"],th[style*="right"]{text-align:right}
figure.fig{margin:20px 0 26px;max-width:860px}
figure.fig .fig-body{background:var(--c-surface);border:1px solid var(--rule);border-radius:10px;padding:12px;overflow-x:auto}
/* KaTeX draws radicals and wide accents as SVGs sized by height:inherit; height:auto would collapse them */
figure.fig svg:not(.katex svg),figure.fig img{display:block;max-width:100%;height:auto;margin:0 auto}
figure.fig .fig-body.html{font-family:var(--font-display);font-size:14px;line-height:1.45;color:var(--c-ink)}
figure.fig figcaption{font-family:var(--font-display);font-size:13.5px;line-height:1.5;color:var(--ink-2);margin-top:8px;max-width:72ch}
figure.fig figcaption em{font-style:normal}
figure.fig.big{max-width:none}
pre.mermaid{margin:0;font-family:ui-monospace,Menlo,monospace;font-size:12px;white-space:pre;color:var(--c-ink2);background:transparent}
pre.mermaid[data-processed]{white-space:normal}
.math.block{overflow-x:auto;margin:10px 0 16px;padding:2px 0}
.math.inline{white-space:nowrap}
/* chart classes: the SVG files carry light-theme attributes; these rules re-theme them inside the page */
.fig svg .bg{fill:var(--c-surface)}
.fig svg .t{fill:var(--c-ink)} .fig svg .t2{fill:var(--c-ink2)}
.fig svg .gr{stroke:var(--c-grid)} .fig svg .ax{stroke:var(--c-axis)}
.fig svg .l1{stroke:var(--s1)} .fig svg .l2{stroke:var(--s2)} .fig svg .l3{stroke:var(--s3)}
.fig svg .f1{fill:var(--s1)} .fig svg .f2{fill:var(--s2)} .fig svg .f3{fill:var(--s3)}
.fig svg .lc{stroke:var(--neg)} .fig svg .fc{fill:var(--neg)}
.fig svg .ln{stroke:var(--c-ink2)} .fig svg .fn{fill:var(--c-ink2)}
.fig svg .li{stroke:var(--c-ink)} .fig svg .fi{fill:var(--c-ink)}
.fig svg .ring,.fig svg .halo{stroke:var(--c-surface)} .fig svg .fw{fill:var(--wash)}
"""

JS = r"""
(function(){
  var root=document.documentElement;
  /* stop Mermaid's own render on page load, which would use the default theme before ours is set */
  if(window.mermaid){mermaid.initialize({startOnLoad:false});}
  function isDark(){var t=root.getAttribute('data-theme');return t==='dark'||(!t&&window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches);}
  if(window.katex){
    document.querySelectorAll('.math').forEach(function(el){
      var tex=el.textContent.trim();
      try{katex.render(tex,el,{displayMode:el.classList.contains('block'),throwOnError:false});}catch(e){}
    });
  }
  function runMermaid(){
    if(!window.mermaid){return;}
    try{
      /* dark: pin subgraph colours, otherwise light edges vanish on pale subgraph fills */
      var dk=isDark();
      mermaid.initialize({startOnLoad:false,theme:dk?'dark':'neutral',securityLevel:'loose',
        themeVariables:dk?{clusterBkg:'#26272c',clusterBorder:'#5d5f68',titleColor:'#e6e6e9'}:{},
        fontFamily:'"Be Vietnam Pro", system-ui, sans-serif',flowchart:{useMaxWidth:true,htmlLabels:true,subGraphTitleMargin:{top:4,bottom:50}}});
      mermaid.run({querySelector:'pre.mermaid'}).then(function(){
        /* the chapter map is wide: show it at 80% of its natural size and let its box scroll */
        document.querySelectorAll('figure.big svg').forEach(function(s){var w=s.viewBox&&s.viewBox.baseVal?s.viewBox.baseVal.width:0;if(w){s.style.maxWidth='none';s.style.width=Math.round(w*0.8)+'px';s.style.height='auto';}
          /* open the scroll box at the first node instead of an empty corner */
          var fb=s.closest('.fig-body'),n=s.querySelector('.node');if(fb&&n){fb.scrollLeft=Math.max(0,n.getBoundingClientRect().left-fb.getBoundingClientRect().left-120);}});
      }).catch(function(){});
    }catch(e){}
  }
  var ready=(document.fonts&&document.fonts.ready)?document.fonts.ready:Promise.resolve();
  ready.then(runMermaid,runMermaid);
  var links=[].slice.call(document.querySelectorAll('nav.toc a'));
  var byId={};links.forEach(function(a){byId[a.getAttribute('href').slice(1)]=a;});
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(e.isIntersecting){links.forEach(function(a){a.classList.remove('active');});var a=byId[e.target.id];if(a){a.classList.add('active');}}
    });},{rootMargin:'0px 0px -75% 0px'});
    document.querySelectorAll('main h2[id],main h3[id],main h4[id]').forEach(function(h){io.observe(h);});
  }
  var toc=document.querySelector('nav.toc details');
  if(toc&&window.matchMedia&&matchMedia('(min-width:1080px)').matches){toc.setAttribute('open','');}
})();
"""


def slug(text: str, used: set) -> str:
    m = re.match(r"\s*(\d+(?:\.\d+)*)", text)
    base = "s-" + m.group(1).replace(".", "-") if m else "s-" + re.sub(r"[^a-z0-9]+", "-", text.lower().encode("ascii", "ignore").decode()).strip("-")[:40]
    s, i = base or "s", 2
    while s in used:
        s, i = f"{base}-{i}", i + 1
    used.add(s)
    return s


def inline_svg(path: Path, n: int) -> str:
    svg = path.read_text(encoding="utf-8")
    svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
    ids = set(re.findall(r'\bid="([^"]+)"', svg))
    for i in ids:  # ids must stay unique once several SVGs share one document
        svg = svg.replace(f'id="{i}"', f'id="f{n}-{i}"').replace(f"url(#{i})", f"url(#f{n}-{i})").replace(f'href="#{i}"', f'href="#f{n}-{i}"')
    return svg


def build(md_path: Path, force: bool = False) -> Path:
    src = md_path.read_text(encoding="utf-8")
    meta = dict(re.findall(r"<!--\s*artifact-(title|search):\s*(.*?)\s*-->", src, re.S))
    title = meta.get("title") or md_path.stem
    search = meta.get("search", "")
    src_body = re.sub(r"<!--.*?-->\n?", "", src, flags=re.S)

    md = MarkdownIt("commonmark", {"html": False}).enable("table").use(dollarmath_plugin, double_inline=True)
    plain_fence = md.renderer.rules["fence"]

    def fence(self, tokens, idx, options, env):
        # ```html figure: the one place where HTML written in the .md reaches the page as it is
        if tokens[idx].info.split() == ["html", "figure"]:
            return f"<!--rawfig-->{tokens[idx].content}<!--/rawfig-->\n"
        return plain_fence(tokens, idx, options, env)

    md.add_render_rule("fence", fence)
    tokens = md.parse(src_body)
    used, toc = set(), []
    for i, t in enumerate(tokens):
        if t.type == "heading_open" and t.tag in ("h2", "h3", "h4"):
            text = tokens[i + 1].content
            hid = slug(text, used)
            t.attrSet("id", hid)
            toc.append((t.tag, hid, re.sub(r"[*`]", "", text)))
    body = md.renderer.render(tokens, md.options, {})

    # figures: an image paragraph, an html figure block or a mermaid block, each followed by an italic caption paragraph
    cap = r'(?:\s*<p><em>(?P<cap>.*?)</em></p>)?'
    counter = {"n": 0}
    raw = []

    def raw_fig(m):  # the block's HTML is set aside until the end, so the rewrites and checks below leave it alone
        if not m.group("cap"):
            raise SystemExit("an html figure has no caption: put an italic paragraph right after the block")
        raw.append(m.group("code"))
        return (f'<figure class="fig"><div class="fig-body html"><!--raw{len(raw) - 1}--></div>'
                f'<figcaption>{m.group("cap")}</figcaption></figure>')

    body, n_raw = re.subn(r'<!--rawfig-->(?P<code>.*?)<!--/rawfig-->' + cap, raw_fig, body, flags=re.S)

    def img_fig(m):
        counter["n"] += 1
        f = md_path.parent / html.unescape(m.group("src"))
        if not f.exists():
            raise SystemExit(f"missing figure file: {f}")
        caption = m.group("cap") or m.group("alt")
        if not caption:
            raise SystemExit(f"figure without a caption: {m.group('src')} (add an italic paragraph after it, or alt text)")
        ext = f.suffix[1:].lower()
        if ext == "svg":
            inner = inline_svg(f, counter["n"])
        else:  # the page is published as one file, so a raster image travels inside it
            inner = f'<img src="data:{MIME[ext]};base64,{base64.b64encode(f.read_bytes()).decode()}" alt="{m.group("alt")}">'
        return f'<figure class="fig"><div class="fig-body">{inner}</div><figcaption>{caption}</figcaption></figure>'

    body, n_img = re.subn(rf'<p><img src="(?P<src>(?!https?:|data:)[^"]+\.(?:{IMG}))" alt="(?P<alt>[^"]*)"\s*/?></p>' + cap,
                          img_fig, body, flags=re.S | re.I)
    left = re.search(r'<img src="(?!data:)([^"]*)"', body)
    if left:
        raise SystemExit(f"image not built into a figure: {left.group(1)} (it must be a local image file, alone in its paragraph)")

    def mer_fig(m):
        c = f"<figcaption>{m.group('cap')}</figcaption>" if m.group("cap") else ""
        big = "" if m.group("cap") else " big"
        return f'<figure class="fig{big}"><div class="fig-body"><pre class="mermaid">{m.group("code")}</pre></div>{c}</figure>'

    body, n_mer = re.subn(r'<pre><code class="language-mermaid">(?P<code>.*?)</code></pre>' + cap, mer_fig, body, flags=re.S)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")

    # consistency checks between the source and the page, before anything is written
    n_img_md = len(re.findall(rf"^!\[[^\]]*\]\([^)]+\.(?:{IMG})\)\s*$", src_body, re.M | re.I))
    n_raw_md = len(re.findall(r"^```html figure\s*$", src_body, re.M))
    n_mer_md = len(re.findall(r"^```mermaid\s*$", src_body, re.M))
    n_math = body.count('class="math inline"') + body.count('class="math block"')
    assert n_img == n_img_md, f"image figures: {n_img} in page vs {n_img_md} in md"
    assert n_raw == n_raw_md, f"html figures: {n_raw} in page vs {n_raw_md} in md"
    assert n_mer == n_mer_md, f"mermaid blocks: {n_mer} in page vs {n_mer_md} in md"
    # a $ inside code or a mermaid block is never read as a formula, so only prose is checked
    rest = re.sub(r'<(span|div) class="math.*?</\1>|<pre.*?</pre>|<code.*?</code>', "", body, flags=re.S)
    if "$" in rest:
        at = rest.find("$")
        near = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", rest[max(0, at - 60):at + 40])).strip()
        raise SystemExit(f"a $ was left unparsed in the page, near: {near}")
    n_items, n_big = body.count("<li>"), body.count('class="fig big"')
    for i, code in enumerate(raw):
        body = body.replace(f"<!--raw{i}-->", code)

    toc_html = "".join(f'<li class="l{tag[1]}"><a href="#{hid}">{html.escape(text)}</a></li>' for tag, hid, text in toc)
    page = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="claude:search" content="{html.escape(search, quote=True)}">
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{KATEX}/katex.min.css">
<style>{CSS}</style>
</head>
<body>
<div class="layout">
<nav class="toc" aria-label="Mục lục"><details><summary>Mục lục</summary><ol>{toc_html}</ol></details></nav>
<main>
{body}
</main>
</div>
<script src="{KATEX}/katex.min.js"></script>
<script src="{MERMAID}"></script>
<script>{JS}</script>
</body>
</html>
"""
    if len(page.encode("utf-8")) > 16 * 1024 * 1024:
        raise SystemExit("the page is over 16 MiB, the artifact limit: make the raster images smaller")
    out = md_path.with_suffix(".html")
    if out.exists() and not force:
        old, new = (len(re.findall(r"<figure\b", p)) for p in (out.read_text(encoding="utf-8"), page))
        if old > new:
            raise SystemExit(f"{out.name} has {old} figures and this build has {new}: the page may be ahead of the .md. "
                             "Left untouched. Bring the missing figures into the .md, or rerun with --force.")
    out.write_text(page, encoding="utf-8")

    print(f"{out.name}: {len(page)//1024} KB, {n_img} image figures, {n_raw} html figures, {n_mer} mermaid blocks, "
          f"{n_math} formulas, {n_items} list items, {len(toc)} headings in the section list")
    if n_big != 1:
        print(f"note: {n_big} mermaid blocks have no caption (expected exactly 1, the chapter map)")
    return out


def make_figures(folder: Path) -> None:
    """Run the chapter's own make_figures.py, if it has one."""
    f = folder / "make_figures.py"
    if not f.exists():
        return
    sys.path.insert(0, str(Path(__file__).resolve().parent))  # lets it import figkit
    spec = importlib.util.spec_from_file_location("make_figures", f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.main(folder / "figures")


if __name__ == "__main__":
    paths = [a for a in sys.argv[1:] if a != "--force"]
    if len(paths) != 1:
        raise SystemExit("usage: uv run build_html.py path/to/summary.md [--force]")
    md_file = Path(paths[0]).resolve()
    make_figures(md_file.parent)
    build(md_file, force="--force" in sys.argv)
