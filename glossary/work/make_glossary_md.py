import json, glob
E = [json.load(open(p)) for p in sorted(glob.glob('entries/*.json'))]
L = []
L.append("# glossary")
L.append("")
L.append("30 film and design words in Jose's list order. Built 2026-12-15 from " + chr(96) + "glossary-30-terms.md" + chr(96) + ". Each word has one json file in " + chr(96) + "entries/" + chr(96) + " and one picture in " + chr(96) + "pictures/" + chr(96) + ". The phone page is " + chr(96) + "page/glossary.html" + chr(96) + ".")
L.append("")
L.append("Pictures come from existing After the Quiet frames or from labeled local mockups drawn with PIL. No AI generation.")
L.append("")
q = chr(96)
L.append("Briefs cite a word by its term or an alias, as a fixed field: " + q + "focus: rack, clock (near) to rocket (far), 1.5 s" + q + ". " + q + "glossary-lint.py brief <file>" + q + " checks those fields. Lines after a " + q + "---" + q + " line are free prose and are not checked.")
L.append("Approval: Jose approved the list as is. His pick on the Dec 9 card was " + q + "OK the 30 as is" + q + ", 2026-12-09, America/New_York, relayed via MOMO.")
L.append("")
L.append("")
cat = None
for e in E:
    if e["category"] != cat:
        cat = e["category"]; L.append("## " + cat.lower()); L.append("")
    L.append("### %d. %s" % (e["n"], e["term"].lower()))
    L.append("")
    L.append("![%s](%s)" % (e["term"], e["picture"]))
    L.append("")
    L.append("- meaning: " + e["meaning"])
    L.append("- when to use: " + e["when_to_use"])
    L.append("- good: " + e["good"])
    L.append("- bad: " + e["bad"])
    L.append("- brief phrase: " + q + e["brief_phrase"] + q)
    if e["aliases"]: L.append("- aliases: " + ", ".join(e["aliases"]))
    L.append("- related: " + ", ".join(e["related"]))
    L.append("- picture: %s. %s" % (e["picture_kind"], e["picture_note"]))
    L.append("- id: " + q + e["id"] + q)
    a = e.get("approval") or {}
    L.append("- status: %s. " % e["status"] + q + a.get("quote", "") + q + ", %s, %s, %s" % (a.get("date", ""), a.get("timezone", ""), a.get("relayed", "")))
    L.append("")
open("glossary.md","w").write("\n".join(L))
print(len(E), "entries written to glossary.md")
