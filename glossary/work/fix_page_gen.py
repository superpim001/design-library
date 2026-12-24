p = "work/make_page.py"; s = open(p).read()
bad = '<p class=appr>approved: Jose picked &quot;OK the 30 as is&quot; on the Dec 9 card, 2026-12-09, America/New_York, relayed via MOMO.</p>\n'
assert s.count(bad) == 1
s = s.replace(bad, 'out.append(' + repr(bad.strip()) + ')\n')
open(p, "w").write(s)
print("fixed")
