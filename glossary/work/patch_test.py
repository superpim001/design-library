p='tests/test_glossary.py'; s=open(p).read()
old='d = copy_live("bad-picture-missing"); edit_entry(d, "13-bokeh.json", lambda e: e.update({"picture": "pictures/13-bokeh-missing.jpg"})); cases["bad-picture-missing"] = d'
new='# picture missing: move the picture file out of pictures/ (no delete); the entry still names it\nd = copy_live("bad-picture-missing"); os.rename(os.path.join(d, "pictures", "13-bokeh.jpg"), os.path.join(d, "13-bokeh.moved.jpg")); cases["bad-picture-missing"] = d'
assert old in s; open(p,'w').write(s.replace(old,new)); print("patched")
