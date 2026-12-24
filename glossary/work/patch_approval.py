p = "work/make_glossary_md.py"; s = open(p).read()
anchor = 'L.append("")\ncat = None\n'
assert s.count(anchor) == 1
add = 'L.append("Approval: Jose approved the list as is. His pick on the Dec 9 card was " + q + "OK the 30 as is" + q + ", 2026-12-09, America/New_York, relayed via MOMO.")\nL.append("")\n'
s = s.replace(anchor, add + anchor)
anchor2 = '    L.append("- id: " + q + e["id"] + q)\n'
assert s.count(anchor2) == 1
s = s.replace(anchor2, anchor2 + '    a = e.get("approval") or {}\n    L.append("- status: %s. " % e["status"] + q + a.get("quote", "") + q + ", %s, %s, %s" % (a.get("date", ""), a.get("timezone", ""), a.get("relayed", "")))\n')
open(p, "w").write(s)

p = "work/make_page.py"; s = open(p).read()
anchor = 'out.append("</nav>")\n'
assert s.count(anchor) == 1
s = s.replace(anchor, '<p class=appr>approved: Jose picked &quot;OK the 30 as is&quot; on the Dec 9 card, 2026-12-09, America/New_York, relayed via MOMO.</p>\n' + anchor)
anchor2 = "    out.append('<div class=chips><span class=chip>%d of 30</span><span class=chip>%s</span></div>' % (e[\"n\"], esc(e[\"category\"].lower())))\n"
assert s.count(anchor2) == 1, "anchor2"
s = s.replace(anchor2, anchor2 + "    if e.get(\"status\") == \"approved\":\n        out.append('<div class=chips><span class=\"chip ok\">approved</span></div>')\n")
anchor3 = '    out.append("</article>")\n'
assert s.count(anchor3) == 1
s = s.replace(anchor3, "    a = e.get(\"approval\") or {}\n    if a:\n        out.append('<p class=rel>status: %s. &quot;%s&quot;, %s, %s, %s</p>' % (esc(e[\"status\"]), esc(a.get(\"quote\", \"\")), esc(a.get(\"date\", \"\")), esc(a.get(\"timezone\", \"\")), esc(a.get(\"relayed\", \"\"))))\n" + anchor3)
s = s.replace(".chip{font-size:13px;", ".chip.ok{background:#0b3b27;color:#9be7bf}\n.appr{font-size:15px;color:#9be7bf;margin:0 0 12px}\n.chip{font-size:13px;", 1)
open(p, "w").write(s)
print("generators patched")
