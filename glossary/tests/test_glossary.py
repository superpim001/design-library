#!/usr/bin/env python3
"""glossary-lint tests.
expected-glossary.json was written and sha256-hashed before glossary-lint.py existed (tests/expected/hashed-at.txt).
env GLOSSARY_LINT swaps the tool for both suites (the always-pass stub must fail).
Bad glossary cases are copies of the live glossary, changed one way each, in tests/scratch/run-<stamp>/.
Run: python3 tests/test_glossary.py"""
import hashlib, json, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
TOOL = os.environ.get("GLOSSARY_LINT") or os.path.join(ROOT, "glossary-lint.py")
E = os.path.join(HERE, "expected")
STAMP = time.strftime("%Y%m%d-%H%M%S") + "-%d" % os.getpid() + ("-stub" if os.environ.get("GLOSSARY_LINT") else "-real")
SCR = os.path.join(HERE, "scratch", "run-" + STAMP)
R = []
def ok(name, cond, detail=""):
    R.append(bool(cond)); print("%s %s%s" % ("PASS" if cond else "FAIL", name, (" (%s)" % detail) if detail else ""))
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def run(args):
    r = subprocess.run([sys.executable, TOOL] + args + ["--json"], capture_output=True, text=True)
    try: return r.returncode, json.loads(r.stdout.strip().splitlines()[-1]).get("failed_checks")
    except Exception: return r.returncode, None

ok("expected-glossary.json is the pre-registered file", sha(os.path.join(E, "expected-glossary.json")) == open(os.path.join(E, "expected-glossary.sha256")).read().split()[0])
for line in open(os.path.join(E, "fixtures.sha256")):
    h, f = line.split(); ok("fixture %s unchanged since hashing" % f, sha(os.path.join(HERE, "fixtures", f)) == h)
lj = open(os.path.join(E, "jose-list.sha256")).read().split()
ok("Jose's 30-term list unchanged since hashing", sha(lj[1]) == lj[0])
EXP = json.load(open(os.path.join(E, "expected-glossary.json")))

def copy_live(name):
    d = os.path.join(SCR, name)
    shutil.copytree(ROOT, d, ignore=shutil.ignore_patterns("tests", "work", "sources", "__pycache__"))
    return d
def edit_entry(d, fn, f):
    p = os.path.join(d, "entries", fn); e = json.load(open(p)); f(e); json.dump(e, open(p, "w"), indent=2)

os.makedirs(SCR, exist_ok=True)
cases = {}
cases["good-glossary"] = ROOT
# 29 entries: move the last entry out of entries/ into the case folder (no delete)
d = copy_live("bad-29-entries"); os.rename(os.path.join(d, "entries", "30-contrast-ratio.json"), os.path.join(d, "30-contrast-ratio.moved.json")); cases["bad-29-entries"] = d
# order swapped: swap contents of 07 and 08 but keep file names
d = copy_live("bad-order-swapped")
p7 = os.path.join(d, "entries", "07-tilt.json"); p8 = os.path.join(d, "entries", "08-tracking-shot.json")
a = open(p7).read(); b = open(p8).read(); open(p7, "w").write(b); open(p8, "w").write(a); cases["bad-order-swapped"] = d
d = copy_live("bad-missing-brief-phrase"); edit_entry(d, "21-pacing.json", lambda e: e.update({"brief_phrase": ""})); cases["bad-missing-brief-phrase"] = d
# picture missing: move the picture file out of pictures/ (no delete); the entry still names it
d = copy_live("bad-picture-missing"); os.rename(os.path.join(d, "pictures", "13-bokeh.jpg"), os.path.join(d, "13-bokeh.moved.jpg")); cases["bad-picture-missing"] = d
d = copy_live("bad-generated-picture-kind"); edit_entry(d, "03-camera-angle.json", lambda e: e.update({"picture_kind": "AI generated"})); cases["bad-generated-picture-kind"] = d
d = copy_live("bad-duplicate-alias"); edit_entry(d, "20-cutaway.json", lambda e: e["aliases"].append("insert")); cases["bad-duplicate-alias"] = d
d = copy_live("bad-md-missing-term")
p = os.path.join(d, "glossary.md"); s = open(p).read(); open(p, "w").write(s.replace("### 26. tabular figures", "### 26. tabular nums")); cases["bad-md-missing-term"] = d
d = copy_live("bad-page-missing-picture")
p = os.path.join(d, "page", "glossary.html"); s = open(p).read(); open(p, "w").write(s.replace("../pictures/09-locked-off-shot.jpg", "../pictures/none.jpg")); cases["bad-page-missing-picture"] = d

print("-- suite 1: glossary checks")
for name, want in EXP["glossary_cases"].items():
    rc, got = run(["check", "--dir", cases[name]])
    ok("%s: exit %d, failed checks %s" % (name, want["exit"], want["failed_checks"] or "none"),
       rc == want["exit"] and got is not None and sorted(got) == sorted(want["failed_checks"]),
       "got exit %s, failed checks %s" % (rc, got if got else "none"))
print("-- suite 2: brief checks")
for name, want in EXP["brief_cases"].items():
    rc, got = run(["brief", os.path.join(HERE, "fixtures", name + ".txt")])
    ok("%s: exit %d, flagged %s" % (name, want["exit"], want["flagged"] or "none"),
       rc == want["exit"] and got is not None and sorted(got) == sorted(want["flagged"]),
       "got exit %s, flagged %s" % (rc, got if got else "none"))
print("RESULT: %d passed, %d failed, %d total" % (sum(R), len(R) - sum(R), len(R)))
sys.exit(0 if all(R) else 1)
