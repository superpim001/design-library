#!/usr/bin/env python3
"""glossary-lint: checks the glossaries and the fixed fields of a brief against the core glossary.

why it exists: briefs to Athena or Director cite glossary words. The lint flags a fixed field
that is empty, names a word from a different entry, or uses a word the glossary does not have.
Free prose (everything after a line that is only ---) is never checked.

usage:
  python3 glossary-lint.py check [--dir GLOSSARY_DIR] [--json]
  python3 glossary-lint.py brief BRIEF.txt [--dir GLOSSARY_DIR] [--json]
  python3 glossary-lint.py BRIEF.txt            (same as brief)

Since 2026-12-25 (Jose: glossaries grow freely) there is no count cap and no fixed list of
entries. The lint checks structure only.

core glossary (entries/*.json, glossary.md, page/glossary.html)
  G1 valid numbering and ids: entries numbered 1, 2, 3 ... with no gaps or repeats, each id a
     lowercase slug, each file named NN-id.json to match its number and id
  G2 every entry has every required field, non-empty
  G3 every entry's picture file exists, and picture_kind is 'existing frame' or 'labeled local mockup'
  G4 no alias or term is shared by two entries
  G5 glossary.md lists every entry as '### n. term' in number order, each with its brief phrase
  G6 page/glossary.html exists, links every entry picture, and has a card for every entry
markdown glossaries (ui-ux-craft.md and every domains/*.md)
  M1 every term heading is '### n. term', numbered 1, 2, 3 ... with no gaps or repeats
  M2 every term has a non-empty definition that does not just repeat the term, plus when to use
  M3 no term is listed twice in the same glossary
  M4 no placeholder text in a term or its fields
  M5 every term sits under a category heading (## ...)
  M6 clean formatting: no trailing spaces, no tabs
index
  R1 README.md exists and links glossary.md, ui-ux-craft.md and every domains/*.md
brief checks
  B1 every known fixed field has a value
  B2 a value whose first term names a different entry than the field
  B3 a fixed-field line whose key is not a glossary term, alias or field key
exit 0 when nothing failed, 1 otherwise.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REQUIRED = ["n","id","term","category","meaning","when_to_use","good","bad","brief_phrase","aliases","picture","picture_kind","picture_sources","picture_note","status"]
KINDS = ["existing frame", "labeled local mockup"]
# field keys that name a group, not one entry. A value may name any entry in the group.
GROUPS = {
 "camera move": {"push-in","tilt","tracking-shot","locked-off-shot"},
 "camera": {"push-in","tilt","tracking-shot","locked-off-shot","camera-angle"},
 "edit": {"montage","match-cut","cutaway","pacing"},
 "sound": {"sound-design","ducking"},
 "type": {"type-hierarchy","kerning","tabular-figures"},
 "layout": {"grid","whitespace"},
 "color": {"accent-color","contrast-ratio","color-grading","white-balance"},
 "composition": {"rule-of-thirds"},
 "light": {"lighting-direction","golden-hour"},
 "lighting": {"lighting-direction","golden-hour"},
 "time": {"golden-hour"},
}

def norm(s):
    s = s.lower().strip()
    s = s.replace("\u2019", "'")
    s = re.sub(r"\s+", " ", s)
    return s

def load_entries(d):
    out = []
    for p in sorted(glob.glob(os.path.join(d, "entries", "*.json"))):
        try:
            e = json.load(open(p)); e["_file"] = os.path.basename(p); out.append(e)
        except Exception as ex:
            out.append({"_file": os.path.basename(p), "_error": str(ex)})
    return out

SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PLACEHOLDERS = re.compile(r"\b(todo|tbd|placeholder|lorem ipsum|fixme)\b|\?\?\?", re.I)

def check_glossary(d):
    failed = {}; det = {}
    E = load_entries(d)
    def fail(c, msg):
        failed[c] = True; det.setdefault(c, []).append(msg)
    if not E:
        fail("G1", "no entries found in entries/")
    ids = set()
    for i, e in enumerate(E, 1):
        n, eid = e.get("n"), e.get("id")
        if n != i:
            fail("G1", "%s has number %r, expected %d (numbers run 1, 2, 3 ... with no gaps)" % (e.get("_file"), n, i))
        if not isinstance(eid, str) or not SLUG.match(eid):
            fail("G1", "%s has an invalid id %r" % (e.get("_file"), eid))
        elif e.get("_file") != "%02d-%s.json" % (i, eid):
            fail("G1", "%s does not match its number and id (expected %02d-%s.json)" % (e.get("_file"), i, eid))
        if eid in ids:
            fail("G1", "id %r used twice" % eid)
        ids.add(eid)
    for e in E:
        miss = [k for k in REQUIRED if k not in e or (e[k] in ("", None) and k not in ("aliases", "picture_sources"))]
        if "_error" in e: miss = ["unreadable json"]
        if "aliases" in e and not isinstance(e["aliases"], list): miss.append("aliases not a list")
        if miss: fail("G2", "%s missing %s" % (e.get("_file"), ", ".join(miss)))
    for e in E:
        pic = e.get("picture")
        if not pic or not os.path.isfile(os.path.join(d, pic)):
            fail("G3", "%s picture missing: %s" % (e.get("_file"), pic))
        if e.get("picture_kind") not in KINDS:
            fail("G3", "%s picture_kind %r not allowed" % (e.get("_file"), e.get("picture_kind")))
    seen = {}
    for e in E:
        names = [e.get("term", ""), e.get("id", "")] + list(e.get("aliases") or [])
        for a in names:
            k = norm(str(a)).replace("-", " ")
            if k in seen and seen[k] != e.get("id"):
                fail("G4", "%r used by %s and %s" % (a, seen[k], e.get("id")))
            seen.setdefault(k, e.get("id"))
    mdp = os.path.join(d, "glossary.md")
    if not os.path.isfile(mdp):
        fail("G5", "glossary.md missing")
    else:
        md = open(mdp, encoding="utf-8").read().lower()
        pos = -1
        for e in E:
            h = "### %s. %s" % (e.get("n"), str(e.get("term", "")).lower())
            q = md.find(h)
            if q < 0: fail("G5", "glossary.md has no heading %r" % h); continue
            if q < pos: fail("G5", "%r out of number order" % h)
            pos = q
        for e in E:
            bp = e.get("brief_phrase")
            if bp and bp.lower() not in md:
                fail("G5", "glossary.md lacks brief phrase of %s" % e.get("id"))
    pp = os.path.join(d, "page", "glossary.html")
    if not os.path.isfile(pp):
        fail("G6", "page/glossary.html missing")
    else:
        pg = open(pp, encoding="utf-8").read()
        for e in E:
            if e.get("picture") and ("../" + e["picture"]) not in pg:
                fail("G6", "page does not link %s" % e["picture"])
            if ('id="%s"' % e.get("id")) not in pg:
                fail("G6", "page has no card for %s" % e.get("id"))
    md_files = []
    if os.path.isfile(os.path.join(d, "ui-ux-craft.md")):
        md_files.append("ui-ux-craft.md")
    else:
        fail("M1", "ui-ux-craft.md missing")
    md_files += [os.path.relpath(x, d) for x in sorted(glob.glob(os.path.join(d, "domains", "*.md")))]
    for rel in md_files:
        check_markdown_glossary(d, rel, fail)
    rp = os.path.join(d, "README.md")
    if not os.path.isfile(rp):
        fail("R1", "README.md index missing")
    else:
        r = open(rp, encoding="utf-8").read()
        for link in ["glossary.md", "ui-ux-craft.md"] + [x.replace(os.sep, "/") for x in md_files if x.startswith("domains")]:
            if ("(%s)" % link) not in r and ("(./%s)" % link) not in r:
                fail("R1", "README.md does not link %s" % link)
    return sorted(failed), det

def check_markdown_glossary(d, rel, fail):
    lines = open(os.path.join(d, rel), encoding="utf-8").read().splitlines()
    terms = []; cat = None; cur = None
    for ln, line in enumerate(lines, 1):
        if line.startswith("## "):
            cat = line[3:].strip(); cur = None; continue
        if line.startswith("# "):
            cur = None; continue
        if line.startswith("### "):
            m = re.match(r"^### (\d+)\. (\S.*?)\s*$", line)
            if not m:
                fail("M1", "%s line %d: term heading is not '### n. term': %s" % (rel, ln, line.strip()))
                cur = None; continue
            cur = {"n": int(m.group(1)), "term": m.group(2).strip(), "cat": cat, "fields": {}, "line": ln}
            terms.append(cur); continue
        if cur is not None:
            f = re.match(r"^- ([^:]+):\s*(.*)$", line)
            if f: cur["fields"][f.group(1).strip().lower()] = f.group(2).strip()
        if line.rstrip("\n") != line.rstrip() or "\t" in line:
            fail("M6", "%s line %d: trailing space or tab" % (rel, ln))
    if not terms:
        fail("M1", "%s has no term headings" % rel)
    for i, t in enumerate(terms, 1):
        if t["n"] != i:
            fail("M1", "%s line %d: %r is numbered %d, expected %d" % (rel, t["line"], t["term"], t["n"], i))
    for t in terms:
        f = t["fields"]
        dv = f.get("definition", "")
        if not dv:
            fail("M2", "%s term %d %s has no definition" % (rel, t["n"], t["term"]))
        elif norm(dv).strip(" .-—") in ("", norm(t["term"])):
            fail("M2", "%s term %d %s: definition is empty or only repeats the term" % (rel, t["n"], t["term"]))
        if not f.get("when to use"):
            fail("M2", "%s term %d %s has no 'when to use'" % (rel, t["n"], t["term"]))
    seen = {}
    for t in terms:
        k = norm(t["term"])
        if k in seen:
            fail("M3", "%s: %r listed twice (terms %d and %d)" % (rel, t["term"], seen[k], t["n"]))
        seen.setdefault(k, t["n"])
    for t in terms:
        vals = [t["term"]] + list(t["fields"].values())
        for v in vals:
            if PLACEHOLDERS.search(v):
                fail("M4", "%s term %d %s has placeholder text" % (rel, t["n"], t["term"]))
        if t["cat"] is None or t["cat"].lower() == "contents":
            fail("M5", "%s term %d %s is not under a category heading" % (rel, t["n"], t["term"]))

def term_index(d):
    idx = {}
    for e in load_entries(d):
        if "_error" in e: continue
        for a in [e.get("term", ""), e.get("id", "")] + list(e.get("aliases") or []):
            idx[norm(str(a)).replace("-", " ")] = e.get("id")
    return idx

def first_term(value, idx):
    v = norm(value).replace("-", " ")
    # longest known phrase that the value starts with, or that appears as the first comma part
    head = v.split(",")[0].strip()
    best = None
    for k, eid in idx.items():
        if re.search(r"(^|\s)%s($|\s|,)" % re.escape(k), head):
            if best is None or len(k) > len(best[0]): best = (k, eid)
    return best[1] if best else None

def check_brief(d, path):
    failed = {}; det = {}
    def fail(c, msg):
        failed[c] = True; det.setdefault(c, []).append(msg)
    idx = term_index(d)
    lines = open(path, encoding="utf-8").read().splitlines()
    for ln, line in enumerate(lines, 1):
        s = line.strip()
        if s == "---": break
        if not s or s.startswith("#") or ":" not in s: continue
        key, value = s.split(":", 1)
        k = norm(key).replace("-", " ")
        value = value.strip()
        if k in GROUPS:
            allowed = GROUPS[k]
        elif k in idx:
            allowed = {idx[k]}
        else:
            fail("B3", "line %d: unknown term %r" % (ln, key.strip())); continue
        if not value:
            fail("B1", "line %d: %r has no value" % (ln, key.strip())); continue
        t = first_term(value, idx)
        if t and t not in allowed:
            fail("B2", "line %d: %r names %s, a different entry" % (ln, key.strip(), t))
    return sorted(failed), det

def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    d = HERE
    if "--dir" in argv:
        d = argv[argv.index("--dir") + 1]
        args = [a for a in args if a != d]
    mode = "check"; target = None
    if args and args[0] in ("check", "brief"):
        mode = args[0]
        if mode == "brief": target = args[1] if len(args) > 1 else None
    elif args:
        mode = "brief"; target = args[0]
    if mode == "brief":
        if not target or not os.path.isfile(target):
            print(json.dumps({"error": "brief file missing"}) if "--json" in argv else "brief file missing")
            return 2
        failed, det = check_brief(d, target)
    else:
        failed, det = check_glossary(d)
    if "--json" in argv:
        print(json.dumps({"mode": mode, "failed_checks": failed, "details": det}))
    else:
        for c in failed:
            for m in det[c]: print("FAIL %s %s" % (c, m))
        print("RESULT: %d checks failed" % len(failed))
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
