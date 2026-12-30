# -*- coding: utf-8 -*-
"""Marken-Renderer auf Pillow-Basis (laeuft in der Composio-Sandbox, kein Chromium noetig).
Bildet die Tokens aus engine/brand.py nach: bg, orbs, grid, vignette, kicker, h1/h2, lead,
big, rows, stat, ctabox, save-element, handle, src."""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BR = {"bg":(7,8,11), "ink":(255,255,255), "muted":(138,144,160),
      "accent":(198,242,78), "violet":(124,92,255), "blue":(30,107,255),
      "lead":(205,211,223), "rowtxt":(228,232,240), "src":(95,101,117)}
HANDLE = "@ki_innovation_biz"
W, H, PAD = 1080, 1920, 92
FONT_DIR = os.environ.get("FONT_DIR", "/mnt/files/fonts")

def F(kind, size):
    m = {"bold": "Poppins-Bold.ttf", "extrabold": "Poppins-ExtraBold.ttf",
         "regular": "Poppins-Regular.ttf", "mono": "DejaVuSansMono-Bold.ttf"}
    return ImageFont.truetype(os.path.join(FONT_DIR, m[kind]), size)

def _radial(w, h, cx, cy, rx, ry, power=1.0):
    """Weicher radialer Verlauf 1.0 im Zentrum -> 0.0 am Rand, ohne harte Kanten."""
    ys = np.linspace(0, h - 1, h).reshape(-1, 1)
    xs = np.linspace(0, w - 1, w).reshape(1, -1)
    d = np.sqrt(((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2)
    v = np.clip(1.0 - d, 0.0, 1.0)
    return (v ** power).astype(np.float32)

def background():
    base = np.zeros((H, W, 3), dtype=np.float32)
    base[:, :] = np.array(BR["bg"], dtype=np.float32)
    # Orbs als weiche radiale Verlaeufe (additiv)
    for col, cx, cy, rx, ry, amp in (
            (BR["violet"], 170, 130, 760, 760, 0.42),
            (BR["accent"], W - 150, H - 120, 700, 700, 0.17),
            (BR["blue"],   W + 60, 420,     520, 520, 0.22)):
        m = _radial(W, H, cx, cy, rx, ry, power=1.9)[:, :, None]
        base += m * np.array(col, dtype=np.float32) * amp
    # Raster 60 px, oben eingeblendet
    grid = np.zeros((H, W), dtype=np.float32)
    grid[::60, :] = 1.0
    grid[:, ::60] = 1.0
    gm = _radial(W, H, W * 0.5, H * 0.24, W * 0.95, H * 0.62, power=1.5)
    base += (grid * gm * 16.0)[:, :, None]
    # Vignette
    vg = _radial(W, H, W * 0.5, H * 0.42, W * 0.92, H * 0.70, power=1.1)
    base *= (0.30 + 0.70 * vg)[:, :, None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")

def track(d, xy, text, font, fill, ls):
    """Text mit Letterspacing."""
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + ls
    return x

def track_w(d, text, font, ls):
    return sum(d.textlength(c, font=font) + ls for c in text) - ls

def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > maxw and cur:
            out.append(cur); cur = w
        else:
            cur = t
    if cur: out.append(cur)
    return out

def rich(d, text, x, y, size, maxw, col, bcol, lh=1.34):
    """Text mit <b>..</b>; respektiert Leerzeichen, haengt Satzzeichen ohne Luecke an."""
    reg, bld = F("regular", size), F("bold", size)
    segs, rest, bold = [], text, False
    while rest:
        tag = "<b>" if not bold else "</b>"
        i = rest.find(tag)
        if i < 0:
            segs.append((rest, bold)); break
        if i:
            segs.append((rest[:i], bold))
        rest = rest[i + len(tag):]; bold = not bold
    toks = []                      # (wort, bold, leerzeichen_davor)
    first, gap = True, False
    for seg, b in segs:
        lead = bool(seg[:1].isspace())
        for j, w in enumerate(seg.split()):
            if first:
                sp = False
            elif j == 0:
                sp = lead or gap
            else:
                sp = True
            toks.append((w, b, sp))
            first = False
        if seg.strip():
            gap = bool(seg[-1:].isspace())
        else:
            gap = gap or bool(seg)
    lines, cur, cw = [], [], 0.0
    for w, b, sp in toks:
        f = bld if b else reg
        sw = d.textlength(" ", font=f) if sp else 0.0
        ww = d.textlength(w, font=f)
        if cw + sw + ww > maxw and cur:
            lines.append(cur); cur, cw = [], 0.0; sw = 0.0
        cur.append((w, f, sw, ww, b)); cw += sw + ww
    if cur: lines.append(cur)
    for ln in lines:
        cx = x
        for w, f, sw, ww, b in ln:
            cx += sw
            d.text((cx, y), w, font=f, fill=bcol if b else col)
            cx += ww
        y += int(size * lh)
    return y

def chrome(im, kicker):
    d = ImageDraw.Draw(im)
    kf = F("mono", 25)
    track(d, (PAD, PAD + 4), kicker.upper(), kf, BR["accent"], 5.2)
    hf = F("mono", 21)
    d.text((PAD, H - PAD - 30), HANDLE, font=hf, fill=BR["muted"])
    return d

def finish(im, path):
    im.save(path, "JPEG", quality=90, optimize=True)
    return path

# ---------------------------------------------------------------- Frame-Typen
def f_lines(spec, path):
    im = background(); d = chrome(im, spec["kicker"])
    hf = F("bold", 66)
    lines = wrap(d, spec["h1"], hf, W - 2 * PAD)
    y = int(H * 0.33)
    for ln in lines:
        d.text((PAD, y), ln, font=hf, fill=BR["ink"]); y += 74
    if spec.get("lead"):
        rich(d, spec["lead"], PAD, y + 34, 36, W - 2 * PAD, BR["lead"], BR["ink"])
    return finish(im, path)

def f_bignum(spec, path):
    im = background(); d = chrome(im, spec.get("kicker", "HARTE ZAHL"))
    bf = F("bold", 280); uf = F("bold", 92)
    y = int(H * 0.33)
    d.text((PAD, y), spec["big"], font=bf, fill=BR["accent"])
    bw = d.textlength(spec["big"], font=bf)
    d.text((PAD + bw + 14, y + 168), spec["unit"], font=uf, fill=BR["accent"])
    y2 = y + 318
    track(d, (PAD, y2), spec["label"], F("mono", 26), BR["muted"], 5.0)
    y3 = rich(d, spec["lead"], PAD, y2 + 64, 36, W - 2 * PAD, BR["lead"], BR["ink"])
    if spec.get("src"):
        track(d, (PAD, y3 + 22), spec["src"], F("mono", 20), BR["src"], 1.3)
    return finish(im, path)

def f_stats(spec, path):
    im = background(); d = chrome(im, spec["kicker"])
    hf = F("bold", 62)
    y = int(H * 0.30)
    for ln in wrap(d, spec["h2"], hf, W - 2 * PAD):
        d.text((PAD, y), ln, font=hf, fill=BR["ink"]); y += 70
    y += 34
    nf, vf = F("mono", 32), F("bold", 46)
    for label, val in spec["rows"]:
        vw = d.textlength(val, font=vf)
        ls = wrap(d, label, nf, W - 2 * PAD - vw - 50)
        d.text((W - PAD - vw, y + 2), val, font=vf, fill=BR["ink"])
        ly = y
        for ln in ls:
            d.text((PAD, ly), ln, font=nf, fill=(201, 207, 220)); ly += 42
        y = max(ly, y + 48) + 20
        d.line([(PAD, y), (W - PAD, y)], fill=(255, 255, 255, 30), width=1)
        y += 26
    if spec.get("src"):
        track(d, (PAD, y + 10), spec["src"], F("mono", 20), BR["src"], 1.3)
    return finish(im, path)

def f_rows(spec, path):
    im = background(); d = chrome(im, spec["kicker"])
    hf = F("bold", 52)
    y = int(H * 0.26)
    for ln in wrap(d, spec["h2"], hf, W - 2 * PAD):
        d.text((PAD, y), ln, font=hf, fill=BR["ink"]); y += 60
    y += 24
    idxf = F("mono", 30)
    for i, txt in enumerate(spec["rows"], 1):
        tmp = Image.new("RGB", (10, 10)); td = ImageDraw.Draw(tmp)
        inner_x = PAD + 28 + 52
        maxw = W - PAD - 28 - inner_x
        probe = Image.new("RGB", (W, 600)); pd = ImageDraw.Draw(probe)
        endy = rich(pd, txt, 0, 0, 32, maxw, BR["rowtxt"], BR["ink"])
        boxh = endy + 48
        d.rounded_rectangle([(PAD, y), (W - PAD, y + boxh)], radius=20,
                            fill=(17, 19, 25), outline=(44, 48, 58), width=1)
        d.text((PAD + 28, y + 24), str(i), font=idxf, fill=BR["accent"])
        rich(d, txt, inner_x, y + 22, 32, maxw, BR["rowtxt"], BR["ink"])
        y += boxh + 20
    return finish(im, path)

def f_cta(spec, path):
    im = background(); d = chrome(im, spec["kicker"])
    hf = F("bold", 62)
    y = int(H * 0.30)
    for ln in wrap(d, spec["h1"], hf, W - 2 * PAD):
        d.text((PAD, y), ln, font=hf, fill=BR["ink"]); y += 70
    y += 50
    boxh = 230
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle([(PAD, y), (W - PAD, y + boxh)], radius=26,
                         fill=(198, 242, 78, 18), outline=BR["accent"] + (255,), width=2)
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(im)
    kf = F("bold", 88)
    kw = d.textlength(spec["cta"], font=kf)
    d.text(((W - kw) / 2, y + 44), spec["cta"], font=kf, fill=BR["accent"])
    sf = F("regular", 32)
    sw = d.textlength(spec["ctasub"], font=sf)
    d.text(((W - sw) / 2, y + 155), spec["ctasub"], font=sf, fill=BR["lead"])
    d.text((PAD, H - PAD - 30), HANDLE, font=F("mono", 21), fill=BR["muted"])
    return finish(im, path)

def f_save(spec, path):
    im = background(); d = chrome(im, spec["kicker"])
    cx = W // 2
    top = int(H * 0.30)
    # Lesezeichen
    bw_, bh_ = 150, 196
    bx, by = cx - bw_ // 2, top
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    gd.rounded_rectangle([(bx - 14, by - 14), (bx + bw_ + 14, by + bh_ + 14)],
                         radius=30, fill=(198, 242, 78, 52))
    gl = gl.filter(ImageFilter.GaussianBlur(26))
    im = Image.alpha_composite(im.convert("RGBA"), gl).convert("RGB")
    d = ImageDraw.Draw(im)
    notch = 46
    poly = [(bx, by), (bx + bw_, by), (bx + bw_, by + bh_),
            (cx, by + bh_ - notch), (bx, by + bh_)]
    d.polygon(poly, fill=(32, 40, 20))
    d.line(poly + [poly[0]], fill=BR["accent"], width=7, joint="curve")
    d.line([(cx - 34, by + 72), (cx + 34, by + 72)], fill=BR["accent"], width=7)
    d.line([(cx - 34, by + 104), (cx + 34, by + 104)], fill=BR["accent"], width=7)
    y = by + bh_ + 56
    hf = F("bold", 60)
    for ln in wrap(d, spec["h1"], hf, W - 2 * PAD):
        lw = d.textlength(ln, font=hf)
        d.text(((W - lw) / 2, y), ln, font=hf, fill=BR["ink"]); y += 70
    sf = F("regular", 32)
    sw = d.textlength(spec["ctasub"], font=sf)
    d.text(((W - sw) / 2, y + 14), spec["ctasub"], font=sf, fill=BR["lead"])
    # Pfeil nach unten/rechts auf die Save-Leiste
    ly = y + 110
    lab = "SPEICHERN \u00b7 RECHTE LEISTE"
    lf = F("mono", 26)
    lw = track_w(d, lab, lf, 4.0)
    track(d, (W - PAD - lw, ly), lab, lf, BR["accent"], 4.0)
    ax, ay = W - PAD - 34, ly + 56
    d.line([(ax - 44, ay), (ax + 18, ay + 58)], fill=BR["accent"], width=9)
    d.line([(ax + 18, ay + 58), (ax - 10, ay + 52)], fill=BR["accent"], width=9)
    d.line([(ax + 18, ay + 58), (ax + 12, ay + 26)], fill=BR["accent"], width=9)
    return finish(im, path)

BUILDERS = {"lines": f_lines, "bignum": f_bignum, "stats": f_stats,
            "rows": f_rows, "cta": f_cta, "save": f_save}
