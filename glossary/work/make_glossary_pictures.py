# glossary picture builder. local PIL only, no generators.
# each picture is 1080 px wide: labeled panels from existing After the Quiet frames, or a labeled local mockup.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os, glob, json
G = "/home/box/shared/design-library/glossary"
SRC = G + "/sources"
OUT = G + "/pictures"
FONT = "/usr/share/fonts/truetype/sand-box/google/Noto Sans/NotoSans-VariableFont_wdth,wght.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
def f(sz, bold=True):
    ft = ImageFont.truetype(FONT, sz)
    try: ft.set_variation_by_axes([100, 700 if bold else 400])
    except Exception: pass
    return ft
BG = (16, 20, 27); PANEL = (28, 35, 48); TXT = (233, 237, 243); MUT = (169, 180, 198)
ACC = (249, 115, 22); LINE = (255, 255, 255)
W = 1080; PAD = 28; GAP = 18

def src(n): return Image.open(os.path.join(SRC, n)).convert("RGB")

def fit(im, w, h):
    r = max(w / im.width, h / im.height)
    im2 = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im2.width - w) // 2; y = (im2.height - h) // 2
    return im2.crop((x, y, x + w, y + h))

def tag(d, xy, text, fill=(0, 0, 0), fg=(255, 255, 255), sz=30):
    ft = f(sz)
    x, y = xy
    bb = d.textbbox((x, y), text, font=ft)
    d.rounded_rectangle((bb[0] - 10, bb[1] - 6, bb[2] + 10, bb[3] + 8), 8, fill=fill)
    d.text((x, y), text, font=ft, fill=fg)

def canvas(h):
    im = Image.new("RGB", (W, h), BG)
    return im, ImageDraw.Draw(im)

def caption(im, text):
    d = ImageDraw.Draw(im)
    ft = f(26, False)
    words = text.split(); lines = []; cur = ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=ft) > W - 2 * PAD: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    h2 = 16 + len(lines) * 36 + 14
    out = Image.new("RGB", (W, im.height + h2), BG)
    out.paste(im, (0, 0))
    d = ImageDraw.Draw(out)
    for i, ln in enumerate(lines):
        d.text((PAD, im.height + 12 + i * 36), ln, font=ft, fill=MUT)
    return out

def row(panels, ph=None, arrow=False, header=None):
    # panels: list of (image, label)
    n = len(panels)
    arrows = (n - 1) * 44 if arrow else 0
    pw = (W - 2 * PAD - GAP * (n - 1) - arrows) // n
    ph = ph or round(pw * 9 / 16)
    top = PAD + (56 if header else 0)
    im, d = canvas(top + ph + 8)
    if header:
        d.text((PAD, PAD - 6), header, font=f(34), fill=TXT)
    x = PAD
    for i, (p, lab) in enumerate(panels):
        im.paste(fit(p, pw, ph), (x, top))
        if lab: tag(d, (x + 12, top + 10), lab)
        x += pw
        if i < n - 1:
            if arrow:
                cy = top + ph // 2
                d.line((x + 8, cy, x + 34, cy), fill=MUT, width=5)
                d.polygon([(x + 30, cy - 12), (x + 44, cy), (x + 30, cy + 12)], fill=MUT)
                x += 44
            x += GAP
    return im

def grid(panels, cols=2, header=None):
    rows = [panels[i:i + cols] for i in range(0, len(panels), cols)]
    parts = [row(r, header=header if k == 0 else None) for k, r in enumerate(rows)]
    h = sum(p.height for p in parts) - PAD * (len(parts) - 1) + 8
    out = Image.new("RGB", (W, h), BG)
    y = 0
    for k, p in enumerate(parts):
        out.paste(p, (0, y)); y += p.height - PAD + 8
    return out

def save(n, id_, im, cap):
    im = caption(im, cap)
    p = os.path.join(OUT, "%02d-%s.jpg" % (n, id_))
    im.save(p, quality=88)
    print(os.path.basename(p), im.size, os.path.getsize(p))

def gain(im, r, g, b):
    import numpy as np
    a = np.asarray(im).astype(float); a[..., 0] *= r; a[..., 1] *= g; a[..., 2] *= b
    import numpy as np2
    return Image.fromarray(a.clip(0, 255).astype("uint8"))

# 1 shot
save(1, "shot", row([(src("f-1745f397-0.5.jpg"), "0.5 s"), (src("f-1745f397-3.jpg"), "3 s"), (src("f-1745f397-5.5.jpg"), "5.5 s")]),
     "Existing frames from one After the Quiet clip, opening v4. No cut between them, so all three frames belong to one shot.")
# 2 shot size
save(2, "shot-size", row([(src("f-beb398ff-3.jpg"), "wide"), (src("f-1745f397-0.5.jpg"), "medium"), (src("f-65c4dd9f-5.5.jpg"), "closer")]),
     "Existing After the Quiet frames. Wide shows the whole orbit, medium shows the pad and clock, closer fills the frame with the liftoff.")
# 3 camera angle: diagram
def angles():
    im, d = canvas(560)
    labs = [("eye level", 0), ("low angle", -35), ("high angle", 35), ("overhead", 90)]
    pw = (W - 2 * PAD - 3 * GAP) // 4
    import math
    for i, (lab, deg) in enumerate(labs):
        x0 = PAD + i * (pw + GAP); y0 = PAD
        d.rounded_rectangle((x0, y0, x0 + pw, y0 + 500), 16, fill=PANEL)
        cx = x0 + pw // 2; ground = y0 + 400
        d.line((x0 + 16, ground, x0 + pw - 16, ground), fill=MUT, width=3)
        # subject: rocket
        sx = cx + 40
        d.rounded_rectangle((sx - 12, ground - 150, sx + 12, ground), 8, fill=(230, 230, 235))
        d.polygon([(sx - 12, ground - 150), (sx, ground - 175), (sx + 12, ground - 150)], fill=(230, 230, 235))
        # camera position
        if deg == 0: cpos = (cx - 70, ground - 80)
        elif deg < 0: cpos = (cx - 70, ground - 20)
        elif deg == 90: cpos = (sx, y0 + 60)
        else: cpos = (cx - 70, y0 + 110)
        cxx, cyy = cpos
        d.rounded_rectangle((cxx - 26, cyy - 16, cxx + 14, cyy + 16), 5, fill=ACC)
        d.polygon([(cxx + 14, cyy - 10), (cxx + 30, cyy - 18), (cxx + 30, cyy + 18), (cxx + 14, cyy + 10)], fill=ACC)
        tx, ty = (sx, ground - 90) if deg != 90 else (sx, ground - 150)
        d.line((cxx + 30 if deg != 90 else cxx, cyy if deg != 90 else cyy + 16, tx, ty), fill=ACC, width=3)
        tag(d, (x0 + 14, y0 + 12), lab, sz=28)
    return im
save(3, "camera-angle", angles(), "Labeled local mockup, drawn with PIL. The orange camera shows where it sits against the rocket for each angle.")
# 4 insert shot
base = src("f-1745f397-0.5.jpg")
crop = base.crop((40, 200, 260, 420))
im = row([(base, "wide shot"), (crop, "insert: the clock")])
save(4, "insert-shot", im, "Labeled local mockup. The right panel is a crop of the left frame, an existing After the Quiet frame, onto the countdown clock.")
# 5 rule of thirds
b = src("f-65c4dd9f-0.5.jpg").resize((1024, 576))
d = ImageDraw.Draw(b)
for k in (1, 2):
    d.line((b.width * k // 3, 0, b.width * k // 3, b.height), fill=(255, 255, 255), width=3)
    d.line((0, b.height * k // 3, b.width, b.height * k // 3), fill=(255, 255, 255), width=3)
rx = b.width * 2 // 3
d.ellipse((rx - 22, b.height // 3 - 22, rx + 22, b.height // 3 + 22), outline=ACC, width=6)
save(5, "rule-of-thirds", row([(b, "thirds grid")]), "Labeled local mockup. Thirds grid drawn on an existing frame. The rocket stands near the right third line, marked in orange.")
# 6 push-in
b = src("f-1745f397-0.5.jpg")
z = b.crop((250, 20, 790, 324))
im = row([(b, "start: wide"), (z, "end: closer")], arrow=True)
save(6, "push-in", im, "Labeled local mockup. The end panel is a tighter crop of the same existing frame, standing in for the camera moving closer.")
# 7 tilt
b = src("f-65c4dd9f-5.5.jpg").resize((1024, 576))
d = ImageDraw.Draw(b)
x = 120
d.line((x, 470, x, 110), fill=ACC, width=10)
d.polygon([(x - 24, 130), (x + 24, 130), (x, 90)], fill=ACC)
tag(d, (x + 30, 250), "camera turns up", fill=ACC, fg=(20, 20, 20))
save(7, "tilt", row([(b, "tilt up")]), "Labeled local mockup. The arrow shows the camera turning up to follow the rocket. Frame: existing After the Quiet liftoff.")
# 8 tracking
b = src("f-e56a608a-3.jpg").resize((1024, 576))
d = ImageDraw.Draw(b)
d.line((160, 470, 860, 470), fill=ACC, width=10)
d.polygon([(840, 446), (840, 494), (880, 470)], fill=ACC)
d.line((200, 250, 760, 250), fill=(255, 255, 255), width=6)
d.polygon([(740, 232), (740, 268), (772, 250)], fill=(255, 255, 255))
tag(d, (330, 486), "camera moves with it", fill=ACC, fg=(20, 20, 20))
tag(d, (330, 190), "subject moves", sz=28)
save(8, "tracking-shot", row([(b, "tracking")]), "Labeled local mockup on an existing frame. The drawn look in this frame is the look Jose set aside; it is used here only to show a sideways move.")
# 9 locked-off
a1 = src("f-1745f397-0.5.jpg"); a2 = src("f-1745f397-5.5.jpg")
for a in (a1, a2):
    dd = ImageDraw.Draw(a); dd.rectangle((6, 6, a.width - 7, a.height - 7), outline=ACC, width=12)
save(9, "locked-off-shot", row([(a1, "0.5 s"), (a2, "5.5 s")]), "Labeled local mockup. Two frames from one clip. The orange frame edge stays in the same place, so the camera did not move.")
# 10 aperture
def aperture():
    im, d = canvas(520)
    import math
    pw = (W - 2 * PAD - GAP) // 2
    for i, (lab, rr) in enumerate([("wide opening", 150), ("narrow opening", 55)]):
        x0 = PAD + i * (pw + GAP); y0 = PAD
        d.rounded_rectangle((x0, y0, x0 + pw, y0 + 470), 16, fill=PANEL)
        cx, cy = x0 + pw // 2, y0 + 260
        d.ellipse((cx - 180, cy - 180, cx + 180, cy + 180), fill=(60, 68, 84))
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, 214, 150))
        tag(d, (x0 + 16, y0 + 14), lab, sz=30)
    return im
save(10, "aperture", aperture(), "Labeled local mockup, drawn with PIL. A wide opening lets in more light and gives a shallow depth of field.")
# 11 depth of field
b = src("f-1745f397-0.5.jpg")
deep = b
from PIL import ImageFilter as IF
soft = b.filter(IF.GaussianBlur(9))
m = Image.new("L", b.size, 0); ImageDraw.Draw(m).rectangle((80, 240, 200, 370), fill=255); m = m.filter(IF.GaussianBlur(14))
shallow = Image.composite(b, soft, m)
save(11, "depth-of-field", row([(deep, "deep: all sharp"), (shallow, "shallow: clock sharp")]), "Labeled local mockup. Left is the existing frame. Right has blur added in code outside the clock.")
# 12 rack focus
save(12, "rack-focus", row([(src("rack-1.jpg"), "start: clock sharp"), (src("rack-3.jpg"), "end: rocket sharp")], arrow=True),
     "Labeled local mockup from the proposal sample. Blur was added in editing to a real After the Quiet frame. A real rack focus is a lens move, so soft areas would also show round bokeh.")
# 13 bokeh
import numpy as np
b = src("f-1235d506-3.jpg")
arr = np.asarray(b).astype(float)
lum = arr.mean(2)
lights = (lum > 120)
bok = b.filter(IF.GaussianBlur(7))
# make round highlights: dilate bright spots by drawing circles
bk = Image.new("RGB", b.size, (0, 0, 0)); bk.paste(bok)
dd = ImageDraw.Draw(bk, "RGBA")
ys, xs = np.where(lights)
step = 3
for y, x in list(zip(ys, xs))[::step]:
    c = tuple(int(v) for v in arr[y, x])
    dd.ellipse((x - 9, y - 9, x + 9, y + 9), fill=c + (70,))
save(13, "bokeh", row([(b, "lights sharp"), (bk, "lights as bokeh")]), "Labeled local mockup. Right: blur and soft circles added in code to the city lights of an existing night frame.")
# 14 lighting direction
def lighting():
    im, d = canvas(560)
    pw = (W - 2 * PAD - 2 * GAP) // 3
    for i, lab in enumerate(["front light", "side light", "back light"]):
        x0 = PAD + i * (pw + GAP); y0 = PAD
        d.rounded_rectangle((x0, y0, x0 + pw, y0 + 500), 16, fill=PANEL)
        cx, cy = x0 + pw // 2, y0 + 290; R = 95
        if lab == "front light":
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(232, 226, 210))
            lx, ly = cx, y0 + 110
        elif lab == "side light":
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(70, 72, 80))
            d.pieslice((cx - R, cy - R, cx + R, cy + R), 90, 270, fill=(232, 226, 210))
            lx, ly = x0 + 50, cy
        else:
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(40, 42, 50))
            d.ellipse((cx - R - 8, cy - R - 8, cx + R + 8, cy + R + 8), outline=(255, 214, 150), width=8)
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(40, 42, 50))
            lx, ly = cx, y0 + 470
        d.ellipse((lx - 22, ly - 22, lx + 22, ly + 22), fill=(255, 214, 90))
        tag(d, (x0 + 16, y0 + 14), lab, sz=30)
    return im
save(14, "lighting-direction", lighting(), "Labeled local mockup, drawn with PIL. The yellow dot is the main light. Front shows detail, side shows shape, back makes a bright edge.")
# 15 golden hour
b = src("f-65c4dd9f-5.5.jpg")
warm = ImageEnhance.Color(gain(b, 1.18, 1.0, 0.78)).enhance(1.15)
save(15, "golden-hour", row([(b, "as made"), (warm, "mockup: warmer, lower sun")]), "Labeled local mockup. Right: a warm shift added in code to an existing liftoff frame. It stands in for golden hour light; the frame itself is not a golden hour shot.")
# 16 white balance
save(16, "white-balance", row([(src("wb-cool.jpg"), "too cool"), (src("wb-asmade.jpg"), "as made"), (src("wb-warm.jpg"), "too warm")]),
     "Labeled local mockup from the proposal sample. Color shifted in code on one real frame.")
# 17 color grading
b = src("f-65c4dd9f-0.5.jpg")
coolg = ImageEnhance.Contrast(gain(b, 0.86, 0.97, 1.18)).enhance(1.1)
warmg = ImageEnhance.Contrast(gain(b, 1.15, 1.0, 0.82)).enhance(1.1)
save(17, "color-grading", row([(b, "as made"), (coolg, "grade: cold blue"), (warmg, "grade: warm dusk")]), "Labeled local mockup. The same existing frame with two grades added in code.")
# 18 montage
fr = [src("f-1745f397-0.5.jpg"), src("f-65c4dd9f-5.5.jpg"), src("f-beb398ff-3.jpg"), src("f-1235d506-3.jpg")]
im = grid([(fr[0], "1 · 0.75 s"), (fr[1], "2 · 0.75 s"), (fr[2], "3 · 0.75 s"), (fr[3], "4 · 0.75 s")])
d = ImageDraw.Draw(im)
bw = (W - 2 * PAD) // 4
y = im.height - 4
save(18, "montage", im, "Labeled local mockup from the proposal sample. Mock order built from existing frames to show the idea. It is not an approved cut. Total 3.0 s.")
# 19 match cut
a = src("f-1745f397-0.5.jpg").resize((960, 541)); e = src("f-beb398ff-0.5.jpg").resize((960, 544))
d = ImageDraw.Draw(a); d.ellipse((95, 255, 185, 345), outline=ACC, width=7)
d = ImageDraw.Draw(e); d.ellipse((330, 120, 640, 430), outline=ACC, width=7)
save(19, "match-cut", row([(a, "A: clock"), (e, "B: Earth")], arrow=True), "Labeled local mockup on existing frames. The orange circles mark the shared round shape that joins the two shots.")
# 20 cutaway
save(20, "cutaway", row([(src("f-65c4dd9f-0.5.jpg"), "1 main: pad"), (src("f-1745f397-0.5.jpg"), "2 away: clock"), (src("f-65c4dd9f-3.jpg"), "3 back: pad")], arrow=True),
     "Labeled local mockup. Three existing frames in the order main shot, brief shot away, then back.")
# 21 pacing
def pacing():
    im, d = canvas(470)
    x0 = PAD + 150; x1 = W - PAD
    for r_, (lab, cuts) in enumerate([("slow", [0, .34, .62, 1]), ("fast", [0, .1, .2, .3, .42, .52, .64, .74, .86, 1])]):
        y = PAD + 50 + r_ * 190
        d.text((PAD, y + 30), lab, font=f(36), fill=TXT)
        cols = [(44, 111, 183), (70, 140, 210)]
        for k in range(len(cuts) - 1):
            xa = x0 + cuts[k] * (x1 - x0); xb = x0 + cuts[k + 1] * (x1 - x0)
            d.rounded_rectangle((xa + 3, y, xb - 3, y + 100), 8, fill=cols[k % 2])
            if xb - xa > 60: d.text(((xa + xb) / 2 - 12, y + 28), str(k + 1), font=f(32), fill=(255, 255, 255))
    return im
save(21, "pacing", pacing(), "Labeled local mockup, drawn with PIL. Each block is one shot across the same length of time. Slow pacing has few long shots; fast pacing has many short ones.")
# 22 sound design
b = src("f-65c4dd9f-3.jpg")
pw = W - 2 * PAD; ph = round(pw * 9 / 16)
im, d = canvas(PAD + ph + 170)
im.paste(fit(b, pw, ph), (PAD, PAD))
y = PAD + ph + 30
import math
for k in range(0, pw, 6):
    amp = 12 + 40 * abs(math.sin(k / 37.0)) * (0.5 + 0.5 * math.sin(k / 140.0))
    d.line((PAD + k, y + 60 - amp, PAD + k, y + 60 + amp), fill=(90, 170, 240), width=3)
tag(d, (PAD + 10, y - 6), "rumble: ignition", sz=28)
tag(d, (PAD + pw - 300, y - 6), "crackle: flame", sz=28)
save(22, "sound-design", im, "Labeled local mockup. An existing ignition frame with a drawn sound track and labeled sound cues under it. The waveform is drawn, not recorded audio.")
# 23 ducking
def ducking():
    im, d = canvas(500)
    x0, x1 = PAD + 40, W - PAD - 20; top, bot = 110, 420
    d.line((x0, bot, x1, bot), fill=MUT, width=3)
    L = x1 - x0
    pts = [(x0, top + 40), (x0 + .3 * L, top + 40), (x0 + .36 * L, top + 190), (x0 + .68 * L, top + 190), (x0 + .74 * L, top + 40), (x1, top + 40)]
    d.line(pts, fill=(90, 170, 240), width=8)
    d.rounded_rectangle((x0 + .36 * L, top + 90, x0 + .68 * L, top + 150), 10, fill=ACC)
    d.text((x0 + .40 * L, top + 100), "voice plays", font=f(30), fill=(20, 20, 20))
    tag(d, (x0 + 10, top - 10), "music level", fill=(20, 60, 110), sz=28)
    tag(d, (x0 + .38 * L, top + 200), "music ducked", sz=28)
    return im
save(23, "ducking", ducking(), "Labeled local mockup, drawn with PIL. The blue line is the music level. It drops while the voice plays, then comes back up.")

# design mockups
def panel_grid(n, h):
    pw = (W - 2 * PAD - (n - 1) * GAP) // n
    im, d = canvas(h)
    xs = [PAD + i * (pw + GAP) for i in range(n)]
    for x in xs: d.rounded_rectangle((x, PAD, x + pw, h - 12), 16, fill=(245, 246, 248))
    return im, d, xs, pw
# 24 type hierarchy
im, d, xs, pw = panel_grid(2, 520)
for i, lab in enumerate(["good", "bad"]):
    x = xs[i]
    if i == 0:
        d.text((x + 30, 70), "Launch day", font=f(64), fill=(17, 24, 39))
        d.text((x + 30, 170), "Countdown starts at 6 PM", font=f(34, False), fill=(55, 65, 81))
        d.text((x + 30, 230), "Pad 39A, clear skies", font=f(26, False), fill=(107, 114, 128))
    else:
        for k, t in enumerate(["Launch day", "Countdown starts at 6 PM", "Pad 39A, clear skies"]):
            d.text((x + 30, 80 + k * 60), t, font=f(32, False), fill=(55, 65, 81))
    tag(d, (x + 16, 440), lab, fill=(7, 148, 85) if i == 0 else (217, 45, 32), sz=28)
save(24, "type-hierarchy", im, "Labeled local mockup, drawn with PIL. Left: title, line and caption step down in size and weight. Right: every line the same, so nothing leads.")
# 25 kerning
im, d, xs, pw = panel_grid(2, 420)
def spaced(d, x, y, text, font, extra):
    for ch in text:
        d.text((x, y), ch, font=font, fill=(17, 24, 39)); x += d.textlength(ch, font=font) + extra
    return x
ft = f(120)
spaced(d, xs[0] + 60, 120, "AV", ft, -22)
tag(d, (xs[0] + 16, 330), "good: pair tightened", fill=(7, 148, 85), sz=28)
spaced(d, xs[1] + 60, 120, "AV", ft, 40)
tag(d, (xs[1] + 16, 330), "bad: pair too loose", fill=(217, 45, 32), sz=28)
save(25, "kerning", im, "Labeled local mockup, drawn with PIL. Kerning changes the gap between one pair of letters.")
# 26 tabular
im, d, xs, pw = panel_grid(2, 520)
mono = ImageFont.truetype(MONO, 110)
for k, t in enumerate(["11", "10", "08"]):
    d.text((xs[0] + 150, 60 + k * 120), t, font=mono, fill=(17, 24, 39))
    w_ = d.textlength(t, font=f(110))
    d.text((xs[1] + 150 + (120 - w_) / 2 if t == "11" else xs[1] + 150, 60 + k * 120), t, font=f(110), fill=(17, 24, 39))
tag(d, (xs[0] + 16, 440), "good: tabular, same width", fill=(7, 148, 85), sz=28)
tag(d, (xs[1] + 16, 440), "bad: proportional, shifts", fill=(217, 45, 32), sz=28)
save(26, "tabular-figures", im, "Labeled local mockup, drawn with PIL. Left uses a fixed-width font so every digit takes the same space. Right uses proportional digits, so the narrow 1 shifts the number.")
# 27 grid
im, d = canvas(600)
x0, x1 = PAD, W - PAD
cols = 4; mg = 24; gp = 16
cw = (x1 - x0 - 2 * mg - (cols - 1) * gp) / cols
d.rounded_rectangle((x0, PAD, x1, 580), 16, fill=(245, 246, 248))
for c in range(cols):
    xa = x0 + mg + c * (cw + gp)
    d.rectangle((xa, PAD + 20, xa + cw, 560), fill=(219, 234, 254))
d.rounded_rectangle((x0 + mg, 70, x0 + mg + 2 * cw + gp, 250), 10, fill=(44, 111, 183))
d.rounded_rectangle((x0 + mg + 2 * (cw + gp), 70, x0 + mg + 4 * cw + 3 * gp, 250), 10, fill=(44, 111, 183))
for c in range(cols):
    xa = x0 + mg + c * (cw + gp)
    d.rounded_rectangle((xa, 280, xa + cw, 520), 10, fill=(30, 64, 120))
tag(d, (x0 + 16, 40), "4 columns, equal gaps", sz=28)
save(27, "grid", im, "Labeled local mockup, drawn with PIL. Blue bands are the columns. Cards start and end on column edges.")
# 28 whitespace
im, d, xs, pw = panel_grid(2, 560)
# crowded
x = xs[1]
for k in range(6):
    d.rectangle((x + 4, 36 + k * 84, x + pw - 4, 112 + k * 84), fill=(180, 190, 205))
    d.text((x + 14, 54 + k * 84), "item %d" % (k + 1), font=f(34), fill=(17, 24, 39))
x = xs[0]
d.text((x + 60, 110), "Launch day", font=f(60), fill=(17, 24, 39))
d.text((x + 60, 210), "Countdown at 6 PM", font=f(32, False), fill=(55, 65, 81))
d.rounded_rectangle((x + 60, 330, x + 300, 410), 14, fill=ACC)
d.text((x + 100, 350), "Watch", font=f(34), fill=(255, 255, 255))
tag(d, (xs[0] + 16, 480), "good: space around the title", fill=(7, 148, 85), sz=28)
tag(d, (xs[1] + 16, 480), "bad: crowded edge to edge", fill=(217, 45, 32), sz=28)
save(28, "whitespace", im, "Labeled local mockup, drawn with PIL. Left leaves clear space around the title and button. Right packs items edge to edge.")
# 29 accent
im, d, xs, pw = panel_grid(2, 600)
for i in range(2):
    x = xs[i]
    d.text((x + 30, 60), "Your missions", font=f(44), fill=(17, 24, 39))
    for k in range(3):
        col = ACC if i == 1 else (210, 216, 226)
        d.rounded_rectangle((x + 30, 140 + k * 90, x + pw - 30, 210 + k * 90), 12, fill=col)
    btn = ACC
    d.rounded_rectangle((x + 30, 430, x + pw - 30, 510), 16, fill=btn)
    d.text((x + 60, 450), "Book launch", font=f(34), fill=(255, 255, 255))
tag(d, (xs[0] + 16, 530), "good: accent on one button", fill=(7, 148, 85), sz=26)
tag(d, (xs[1] + 16, 530), "bad: accent everywhere", fill=(217, 45, 32), sz=26)
save(29, "accent-color", im, "Labeled local mockup, drawn with PIL. Left saves the orange accent for the main button. Right uses it on every card, so the button no longer stands out.")
# 30 contrast
def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])
def cr(a, b):
    la, lb = lum(a), lum(b); hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)
im, d, xs, pw = panel_grid(2, 440)
bgc = (245, 246, 248)
pairs = [((31, 41, 55), "good"), ((176, 182, 192), "bad")]
for i, (tc, lab) in enumerate(pairs):
    x = xs[i]
    d.text((x + 30, 110), "Countdown", font=f(60), fill=tc)
    d.text((x + 30, 210), "starts at 6 PM", font=f(40, False), fill=tc)
    r_ = cr(tc, bgc)
    tag(d, (x + 16, 350), "%s: %.1f:1" % (lab, r_), fill=(7, 148, 85) if i == 0 else (217, 45, 32), sz=28)
    print("contrast", lab, round(r_, 2))
save(30, "contrast-ratio", im, "Labeled local mockup, drawn with PIL. The ratios are measured from the text and background colors shown.")
