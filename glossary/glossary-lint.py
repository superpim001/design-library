#!/usr/bin/env python3
"""glossary-lint: checks the glossary and the fixed fields of a brief against it.

why it exists: briefs to Athena or Director cite glossary words. The lint flags a fixed field
that is empty, names a word from a different entry, or uses a word the glossary does not have.
Free prose (everything after a line that is only ---) is never checked.

usage:
  python3 glossary-lint.py check [--dir GLOSSARY_DIR] [--json]
  python3 glossary-lint.py brief BRIEF.txt [--dir GLOSSARY_DIR] [--json]
  python3 glossary-lint.py BRIEF.txt            (same as brief)

glossary checks
  G1 exactly 30 entries, numbered 1..30, in Jose's list order, ids and terms as listed
  G2 every entry has every required field, non-empty
  G3 every entry's picture file exists, and picture_kind is 'existing frame' or 'labeled local mockup'
  G4 no alias or term is shared by two entries
  G5 glossary.md lists all 30 terms in list order, each with its brief phrase
  G6 page/glossary.html exists, links every entry picture, and shows all 30 terms
brief checks
  B1 every known fixed field has a value
  B2 a value whose first term names a different entry than the field
  B3 a fixed-field line whose key is not a glossary term, alias or field key
exit 0 when nothing failed, 1 otherwise.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = [(1,"shot","Shot"),(2,"shot-size","Shot size"),(3,"camera-angle","Camera angle"),(4,"insert-shot","Insert shot"),
 (5,"rule-of-thirds","Rule of thirds"),(6,"push-in","Push-in"),(7,"tilt","Tilt"),(8,"tracking-shot","Tracking shot"),
 (9,"locked-off-shot","Locked-off shot"),(10,"aperture","Aperture"),(11,"depth-of-field","Depth of field"),
 (12,"rack-focus","Rack focus"),(13,"bokeh","Bokeh"),(14,"lighting-direction","Lighting direction"),(15,"golden-hour","Golden hour"),
 (16,"white-balance","White balance"),(17,"color-grading","Color grading"),(18,"montage","Montage"),(19,"match-cut","Match cut"),
 (20,"cutaway","Cutaway"),(21,"pacing","Pacing"),(22,"sound-design","Sound design"),(23,"ducking","Ducking"),
 (24,"type-hierarchy","Type hierarchy"),(25,"kerning","Kerning"),(26,"tabular-figures","Tabular figures"),(27,"grid","Grid"),
 (28,"whitespace","Whitespace"),(29,"accent-color","Accent color"),(30,"contrast-ratio","Contrast ratio")]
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

def check_glossary(d):
    failed = {}; det = {}
    E = load_entries(d)
    def fail(c, msg):
        failed[c] = True; det.setdefault(c, []).append(msg)
    got = [(e.get("n"), e.get("id"), e.get("term")) for e in E]
    if got != [tuple(o) for o in ORDER]:
        fail("G1", "entries %d, order or ids differ from Jose's list" % len(E))
    files = [e.get("_file") for e in E]
    want_files = ["%02d-%s.json" % (n, i) for n, i, t in ORDER]
    if files != want_files:
        fail("G1", "entry file names differ from NN-id.json in list order")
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
        for n, i, t in ORDER:
            h = "### %d. %s" % (n, t.lower())
            p = md.find(h)
            if p < 0: fail("G5", "glossary.md has no heading %r" % h); continue
            if p < pos: fail("G5", "%r out of list order" % h)
            pos = p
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
    return sorted(failed), det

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
