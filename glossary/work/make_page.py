import json, glob, html
E = [json.load(open(p)) for p in sorted(glob.glob('entries/*.json'))]
esc = html.escape
cats = []
for e in E:
    if e["category"] not in cats: cats.append(e["category"])
slug = lambda s: s.lower().replace(" ", "-")
out = []
out.append("""<!doctype html><html lang=en><head><meta charset=utf-8>
<meta name=viewport content="width=device-width, initial-scale=1">
<meta name=theme-color content="#10141b">
<title>glossary</title>
<style>
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#10141b;color:#e9edf3;font-family:'Noto Sans','DejaVu Sans',sans-serif;font-size:17px;line-height:1.45}
main{max-width:430px;margin:0 auto;padding:20px 16px 48px}
h1{font-size:34px;line-height:1.1;margin:4px 0 8px}
.lead{color:#b9c3d3;margin:0 0 14px}
nav{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}
nav a{color:#e9edf3;background:#232a36;text-decoration:none;border-radius:999px;padding:6px 12px;font-size:15px;font-weight:700}
h2{font-size:15px;letter-spacing:1.5px;text-transform:uppercase;color:#7f8ca3;margin:30px 0 10px}
article{background:#161c26;border:1px solid #2a3342;border-radius:16px;padding:14px;margin:0 0 16px}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:6px}
.chip.ok{background:#0b3b27;color:#9be7bf}
.appr{font-size:15px;color:#9be7bf;margin:0 0 12px}
.chip{font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px;background:#232a36;color:#b9c3d3}
h3{font-size:27px;line-height:1.15;margin:4px 0 6px}
.mean{font-size:18px;margin:0 0 12px}
img{width:100%;height:auto;display:block;border-radius:10px;background:#0b0e13}
.cap{font-size:14px;color:#a9b4c6;margin:6px 0 10px}
h4{font-size:13px;letter-spacing:1.5px;text-transform:uppercase;color:#7f8ca3;margin:14px 0 4px}
p{margin:0}
.gb{display:grid;grid-template-columns:1fr;gap:8px;margin-top:4px}
.g,.b{border-radius:12px;padding:10px 12px;font-size:16px}
.g{background:#0b3b27;border:2px solid #079455}
.b{background:#4a1612;border:2px solid #D92D20}
.g strong,.b strong{display:block;font-size:13px;letter-spacing:1.5px}
code{display:block;font-family:'DejaVu Sans Mono',monospace;font-size:15px;background:#1c2330;padding:10px 12px;border-radius:10px;overflow-wrap:anywhere}
.rel{font-size:15px;color:#b9c3d3;margin-top:10px}
footer{color:#7f8ca3;font-size:14px;border-top:1px solid #2a3342;margin-top:24px;padding-top:12px}
</style></head><body><main>
<h1>glossary</h1>
<p class=lead>30 film and design words, in list order. Each card has the meaning, when to use it, a picture, good and bad, and a phrase to put in a brief.</p>
<nav>""")
for c in cats:
    out.append('<a href="#%s">%s</a>' % (slug(c), esc(c.lower())))
out.append('<p class=appr>approved: Jose picked &quot;OK the 30 as is&quot; on the Dec 9 card, 2026-12-09, America/New_York, relayed via MOMO.</p>')
out.append("</nav>")
cat = None
for e in E:
    if e["category"] != cat:
        cat = e["category"]
        out.append('<h2 id="%s">%s</h2>' % (slug(cat), esc(cat.lower())))
    out.append('<article id="%s">' % e["id"])
    out.append('<div class=chips><span class=chip>%d of 30</span><span class=chip>%s</span></div>' % (e["n"], esc(e["category"].lower())))
    if e.get("status") == "approved":
        out.append('<div class=chips><span class="chip ok">approved</span></div>')
    out.append("<h3>%s</h3>" % esc(e["term"].lower()))
    out.append('<p class=mean>%s</p>' % esc(e["meaning"]))
    out.append('<img src="../%s" alt="%s picture" loading=lazy>' % (e["picture"], esc(e["term"])))
    out.append('<p class=cap>%s. %s</p>' % (esc(e["picture_kind"]), esc(e["picture_note"])))
    out.append("<h4>when to use it</h4><p>%s</p>" % esc(e["when_to_use"]))
    out.append('<h4>good and bad</h4><div class=gb><div class=g><strong>GOOD</strong>%s</div><div class=b><strong>BAD</strong>%s</div></div>' % (esc(e["good"]), esc(e["bad"])))
    out.append("<h4>say it in a brief</h4><code>%s</code>" % esc(e["brief_phrase"]))
    rel = ", ".join(e["related"])
    al = (", ".join(e["aliases"])) if e["aliases"] else ""
    out.append('<p class=rel>related: %s%s</p>' % (esc(rel), (" &middot; also called: " + esc(al)) if al else ""))
    a = e.get("approval") or {}
    if a:
        out.append('<p class=rel>status: %s. &quot;%s&quot;, %s, %s, %s</p>' % (esc(e["status"]), esc(a.get("quote", "")), esc(a.get("date", "")), esc(a.get("timezone", "")), esc(a.get("relayed", ""))))
    out.append("</article>")
out.append("<footer>Pictures come from existing After the Quiet frames or labeled local mockups drawn on this computer. No AI generation.</footer>")
out.append("</main></body></html>")
open("page/glossary.html", "w").write("\n".join(out))
print("page written", len(E))
