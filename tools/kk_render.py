# -*- coding: utf-8 -*-
import os, hashlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
REPO = os.environ.get("REPO", "/mnt/files/kk")
FD = os.path.join(REPO, "fonts")

GREEN = (199, 241, 79)
WHITE = (255, 255, 255)
BODY = (226, 227, 236)
GREY = (138, 140, 158)
DIM = (105, 107, 125)
CARD = (26, 28, 38)
PILL = (16, 18, 26)

MARGIN = 93
CW = W - 2 * MARGIN

MONO_P = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def F(name, size):
    return ImageFont.truetype(os.path.join(FD, "Poppins-%s.ttf" % name), size)


def MONO(size, bold=False):
    p = MONO_B if (bold and os.path.exists(MONO_B)) else MONO_P
    return ImageFont.truetype(p, size)


def tw(d, txt, font, track=0.0):
    if not track:
        return d.textlength(txt, font=font)
    return sum(d.textlength(c, font=font) for c in txt) + track * max(0, len(txt) - 1)


def tracked(d, xy, txt, font, fill, track):
    x, y = xy
    for c in txt:
        d.text((x, y), c, font=font, fill=fill)
        x += d.textlength(c, font=font) + track


def wrap(d, txt, font, maxw):
    out = []
    for para in txt.split("\n"):
        cur = ""
        for w_ in para.split(" "):
            t = (cur + " " + w_).strip()
            if d.textlength(t, font=font) <= maxw or not cur:
                cur = t
            else:
                out.append(cur)
                cur = w_
        out.append(cur)
    return out


def _split(txt, mark):
    parts, on = [], False
    for chunk in txt.split(mark):
        if chunk:
            parts.append((chunk, on))
        on = not on
    return parts


def _words(txt):
    out = []
    for chunk, b in _split(txt, "**"):
        for sub, g in _split(chunk, "*"):
            for w_ in sub.split(" "):
                if w_:
                    out.append((w_, b, g))
    return out


def wrap_rich(d, txt, freg, fbold, maxw):
    lines = []
    sp = d.textlength(" ", font=freg)
    for para in txt.split("\n"):
        cur, curw = [], 0.0
        for w_, b, g in _words(para):
            wd = d.textlength(w_, font=fbold if (b or g) else freg)
            add = wd if not cur else wd + sp
            if curw + add <= maxw or not cur:
                cur.append((w_, b, g))
                curw += add
            else:
                lines.append(cur)
                cur = [(w_, b, g)]
                curw = wd
        lines.append(cur)
    return lines


def draw_rich(d, xy, line, freg, fbold, fill):
    x, y = xy
    sp = d.textlength(" ", font=freg)
    for i, (w_, b, g) in enumerate(line):
        if i:
            x += sp
        f = fbold if (b or g) else freg
        d.text((x, y), w_, font=f, fill=GREEN if g else (WHITE if b else fill))
        x += d.textlength(w_, font=f)


def rich_w(d, line, freg, fbold):
    sp = d.textlength(" ", font=freg)
    return sum(d.textlength(w_, font=fbold if (b or g) else freg)
               for w_, b, g in line) + sp * max(0, len(line) - 1)


def bg():
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = (y / (H - 1)) ** 0.75
        d.line([(0, y), (W, y)],
               fill=(int(20 + (5 - 20) * t), int(19 + (5 - 19) * t), int(42 + (9 - 42) * t)))
    grid = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(grid)
    for x in range(0, W + 1, 68):
        gd.line([(x, 0), (x, H)], fill=255, width=1)
    for y in range(0, H + 1, 68):
        gd.line([(0, y), (W, y)], fill=255, width=1)
    fade = Image.new("L", (W, H))
    fdd = ImageDraw.Draw(fade)
    for y in range(H):
        fdd.line([(0, y), (W, y)], fill=int(max(0, 26 * (1 - (y / (H - 1)) * 1.25))))
    grid = Image.composite(fade, Image.new("L", (W, H), 0), grid)
    im = Image.composite(Image.new("RGB", (W, H), (150, 150, 185)), im, grid)

    def glow(box, col, strength, blur):
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).ellipse(box, fill=strength)
        m = m.filter(ImageFilter.GaussianBlur(blur))
        return Image.composite(Image.new("RGB", (W, H), col), im, m)

    im = glow([-430, -540, 640, 520], (74, 60, 150), 120, 190)
    im = glow([560, -360, 1420, 420], (26, 54, 102), 86, 180)
    im = glow([430, 1430, 1340, 2120], (62, 76, 24), 70, 210)
    return im


def photo_bg(path):
    src = Image.open(path).convert("RGB")
    sw, sh = src.size
    sc = max(W / sw, H / sh)
    src = src.resize((max(W, int(sw * sc + 0.5)), max(H, int(sh * sc + 0.5))), Image.LANCZOS)
    sw, sh = src.size
    im = src.crop(((sw - W) // 2, (sh - H) // 2, (sw - W) // 2 + W, (sh - H) // 2 + H))
    sh_ = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(sh_)
    for y in range(H):
        t = y / (H - 1)
        top = max(0.0, 1.0 - t / 0.34) * 150
        bot = max(0.0, (t - 0.34) / 0.66) * 160
        base = 106
        sd.line([(0, y), (W, y)], fill=int(min(248, max(top, bot) + base)))
    return Image.composite(Image.new("RGB", (W, H), (6, 7, 11)), im, sh_)


def kicker(im, txt="DER 15-MINUTEN-VORSPRUNG"):
    d = ImageDraw.Draw(im)
    f = MONO(29, bold=True)
    t = txt.upper()
    wd = tw(d, t, f, 3.0)
    d.rounded_rectangle([MARGIN, 96, MARGIN + wd + 54, 162], radius=8, fill=PILL)
    d.rectangle([MARGIN, 96, MARGIN + 7, 162], fill=GREEN)
    tracked(d, (MARGIN + 27, 112), t, f, GREEN, 3.0)


def footer(im, src=None, save_hint=False):
    d = ImageDraw.Draw(im)
    f = MONO(26)
    label = "@ki_innovation_biz"
    wd = tw(d, label, f, 1.0)
    bx0 = W - MARGIN - wd - 36
    d.rounded_rectangle([bx0, 1806, W - MARGIN, 1868], radius=31, fill=PILL)
    tracked(d, (bx0 + 18, 1824), label, f, (196, 198, 214), 1.0)
    if src:
        fs = MONO(23)
        for i, ln in enumerate(wrap(d, src.upper(), fs, CW - 360)):
            d.text((MARGIN, 1826 + i * 30), ln, font=fs, fill=DIM)
    if save_hint:
        fsh = MONO(27, bold=True)
        lbl = "LESEZEICHEN ANTIPPEN"
        wd2 = tw(d, lbl, fsh, 3.0)
        cx = W - MARGIN - wd2
        tracked(d, (cx, 1660), lbl, fsh, GREEN, 3.0)
        ax = cx + wd2 / 2
        d.line([(ax, 1712), (ax, 1758)], fill=GREEN, width=6)
        d.polygon([(ax - 15, 1752), (ax + 15, 1752), (ax, 1776)], fill=GREEN)


def f_photo(photo, text, src=None, size=86, top=None):
    im = photo_bg(photo)
    kicker(im)
    d = ImageDraw.Draw(im)
    fh = F("ExtraBold", size)
    fhb = F("ExtraBold", size)
    lines = wrap_rich(d, text, fh, fhb, CW)
    lh = int(size * 1.14)
    y = top if top is not None else (980 - len(lines) * lh // 2)
    for ln in lines:
        draw_rich(d, (MARGIN, y), ln, fh, fhb, WHITE)
        y += lh
    footer(im, src)
    return im


def f_number(big, caption, body, src=None):
    im = bg()
    kicker(im)
    d = ImageDraw.Draw(im)
    fn = F("ExtraBold", 190)
    fc = MONO(27, bold=True)
    fb = F("Regular", 44)
    fbb = F("Bold", 44)
    bd = wrap_rich(d, body, fb, fbb, CW)
    cap = wrap(d, caption.upper(), fc, CW)
    total = 215 + 56 * len(cap) + 54 + len(bd) * 62
    y = 940 - total // 2
    d.text((MARGIN - 8, y - 42), big, font=fn, fill=GREEN)
    y += 215
    for ln in cap:
        tracked(d, (MARGIN, y), ln, fc, GREY, 5.0)
        y += 48
    y += 40
    for ln in bd:
        draw_rich(d, (MARGIN, y), ln, fb, fbb, BODY)
        y += 62
    footer(im, src)
    return im


def f_text(headline, body=None, src=None, size=72):
    im = bg()
    kicker(im)
    d = ImageDraw.Draw(im)
    fh = F("Bold", size)
    fhb = F("Bold", size)
    fb = F("Regular", 44)
    fbb = F("Bold", 44)
    hl = wrap_rich(d, headline, fh, fhb, CW)
    bd = wrap_rich(d, body, fb, fbb, CW) if body else []
    lh = int(size * 1.20)
    total = len(hl) * lh + (38 + len(bd) * 62 if bd else 0)
    y = 940 - total // 2
    for ln in hl:
        draw_rich(d, (MARGIN, y), ln, fh, fhb, WHITE)
        y += lh
    if bd:
        y += 38
        for ln in bd:
            draw_rich(d, (MARGIN, y), ln, fb, fbb, BODY)
            y += 62
    footer(im, src)
    return im


def f_steps(title, steps, prompt=None, src=None):
    im = bg()
    kicker(im)
    d = ImageDraw.Draw(im)
    ft = F("Bold", 70)
    ftb = F("Bold", 70)
    fn = MONO(30, bold=True)
    fs = F("Regular", 37)
    fsb = F("Bold", 37)
    fp = MONO(27)
    tl = wrap_rich(d, title, ft, ftb, CW)
    cards = [wrap_rich(d, s, fs, fsb, CW - 190) for s in steps]
    hs = [len(c) * 50 + 56 for c in cards]
    pl = wrap(d, prompt, fp, CW - 76) if prompt else []
    ph = len(pl) * 37 + 56 if pl else 0
    total = len(tl) * 84 + 36 + sum(hs) + 22 * (len(cards) - 1) + (26 + ph if ph else 0)
    y = 950 - total // 2
    for ln in tl:
        draw_rich(d, (MARGIN, y), ln, ft, ftb, WHITE)
        y += 84
    y += 36
    for i, (c, hgt) in enumerate(zip(cards, hs)):
        d.rounded_rectangle([MARGIN, y, W - MARGIN, y + hgt], radius=20,
                            fill=CARD, outline=(42, 45, 58), width=2)
        d.text((MARGIN + 33, y + (hgt - 40) // 2), str(i + 1), font=fn, fill=GREEN)
        ty = y + (hgt - len(c) * 50) // 2
        for ln in c:
            draw_rich(d, (MARGIN + 100, ty), ln, fs, fsb, BODY)
            ty += 50
        y += hgt + 22
    if pl:
        y += 26
        d.rounded_rectangle([MARGIN, y, W - MARGIN, y + ph], radius=20,
                            fill=(20, 26, 16), outline=GREEN, width=3)
        ty = y + 28
        for ln in pl:
            d.text((MARGIN + 38, ty), ln, font=fp, fill=GREEN)
            ty += 37
    footer(im, src)
    return im


def f_save(headline, save_title, save_sub):
    im = bg()
    kicker(im)
    d = ImageDraw.Draw(im)
    fh = F("ExtraBold", 74)
    hl = wrap_rich(d, headline, fh, fh, CW)
    fst = F("Bold", 54)
    fss = F("Regular", 38)
    st = wrap(d, save_title, fst, CW - 170)
    ss = wrap(d, save_sub, fss, CW - 150)
    ICON_TOP, ICON_H, GAP = 58, 134, 54
    box_h = ICON_TOP + ICON_H + GAP + len(st) * 66 + 20 + len(ss) * 50 + 56
    y = 880 - (len(hl) * 86 + 64 + box_h) // 2
    for ln in hl:
        draw_rich(d, (MARGIN, y), ln, fh, fh, WHITE)
        y += 86
    y += 64
    d.rounded_rectangle([MARGIN, y, W - MARGIN, y + box_h], radius=26,
                        fill=(20, 26, 16), outline=GREEN, width=3)
    cx = W // 2
    x0, y0 = cx - 48, y + ICON_TOP
    x1, y1 = cx + 48, y0 + ICON_H
    d.line([(x0, y0), (x1, y0), (x1, y1), (cx, y1 - 46), (x0, y1), (x0, y0)],
           fill=GREEN, width=13, joint="curve")
    ty = y1 + GAP
    for ln in st:
        d.text(((W - d.textlength(ln, font=fst)) / 2, ty), ln, font=fst, fill=WHITE)
        ty += 66
    ty += 20
    for ln in ss:
        d.text(((W - d.textlength(ln, font=fss)) / 2, ty), ln, font=fss, fill=BODY)
        ty += 50
    footer(im, save_hint=True)
    return im


def f_cta(statement, cta, src=None):
    im = bg()
    kicker(im, "MEINE EINORDNUNG")
    d = ImageDraw.Draw(im)
    fh = F("Bold", 70)
    fc = F("Bold", 44)
    hl = wrap_rich(d, statement, fh, fh, CW)
    ct = wrap(d, cta, fc, CW - 110)
    box_h = len(ct) * 58 + 72
    total = len(hl) * 84 + 56 + box_h
    y = 940 - total // 2
    for ln in hl:
        draw_rich(d, (MARGIN, y), ln, fh, fh, WHITE)
        y += 84
    y += 56
    d.rounded_rectangle([MARGIN, y, W - MARGIN, y + box_h], radius=20,
                        fill=(30, 42, 16), outline=GREEN, width=3)
    ty = y + 36
    for ln in ct:
        d.text(((W - d.textlength(ln, font=fc)) / 2, ty), ln, font=fc, fill=GREEN)
        ty += 58
    footer(im, src)
    return im


def f_question(photo, headline, sub, options, badge):
    im = photo_bg(photo)
    kicker(im)
    d = ImageDraw.Draw(im)
    fh = F("ExtraBold", 78)
    fs = F("Regular", 42)
    fo = F("Regular", 42)
    fon = F("Bold", 42)
    hl = wrap_rich(d, headline, fh, fh, CW)
    sb = wrap(d, sub, fs, CW)
    opt = [wrap(d, o, fo, CW - 190) for o in options]
    box_h = sum(len(o) * 52 for o in opt) + 30 * (len(opt) - 1) + 64
    total = len(hl) * 90 + 26 + len(sb) * 56 + 46 + box_h + 36 + 70
    y = 930 - total // 2
    for ln in hl:
        draw_rich(d, (MARGIN, y), ln, fh, fh, WHITE)
        y += 90
    y += 26
    for ln in sb:
        d.text((MARGIN, y), ln, font=fs, fill=BODY)
        y += 56
    y += 46
    d.rounded_rectangle([MARGIN, y, W - MARGIN, y + box_h], radius=22,
                        fill=(16, 22, 13), outline=GREEN, width=3)
    ty = y + 32
    for i, o in enumerate(opt):
        d.text((MARGIN + 42, ty), "AB"[i], font=fon, fill=GREEN)
        for ln in o:
            d.text((MARGIN + 100, ty), ln, font=fo, fill=BODY)
            ty += 52
        ty += 30
    y += box_h + 36
    fbg = MONO(25, bold=True)
    d.rounded_rectangle([MARGIN, y, W - MARGIN, y + 70], radius=35,
                        fill=PILL, outline=(48, 51, 66), width=2)
    tracked(d, (MARGIN + 34, y + 21), badge.upper(), fbg, GREY, 3.0)
    footer(im)
    return im


def f_dm(photo, headline, keyword, body, cta):
    im = photo_bg(photo)
    kicker(im)
    d = ImageDraw.Draw(im)
    fh = F("ExtraBold", 78)
    fb = F("Regular", 43)
    fc = F("Bold", 42)
    hl = wrap_rich(d, headline, fh, fh, CW)
    bd = wrap(d, body, fb, CW)
    ct = wrap(d, cta, fc, CW - 110)
    kbox, cbox = 164, len(ct) * 56 + 68
    total = len(hl) * 90 + 44 + kbox + 40 + len(bd) * 60 + 44 + cbox
    y = 930 - total // 2
    for ln in hl:
        draw_rich(d, (MARGIN, y), ln, fh, fh, WHITE)
        y += 90
    y += 44
    d.rounded_rectangle([MARGIN, y, W - MARGIN, y + kbox], radius=22,
                        fill=(16, 22, 13), outline=GREEN, width=3)
    fk = F("ExtraBold", 78)
    tracked(d, ((W - tw(d, keyword, fk, 8.0)) / 2, y + 34), keyword, fk, GREEN, 8.0)
    y += kbox + 40
    for ln in bd:
        d.text((MARGIN, y), ln, font=fb, fill=BODY)
        y += 60
    y += 44
    d.rounded_rectangle([MARGIN, y, W - MARGIN, y + cbox], radius=20, fill=GREEN)
    ty = y + 34
    for ln in ct:
        d.text(((W - d.textlength(ln, font=fc)) / 2, ty), ln, font=fc, fill=(16, 20, 10))
        ty += 56
    footer(im)
    return im


def pick_photos(date, n=5):
    pool = sorted(f for f in os.listdir(os.path.join(REPO, "photos")) if f.startswith("px_"))
    start = int(hashlib.sha1(date.encode()).hexdigest(), 16) % len(pool)
    return [os.path.join(REPO, "photos", pool[(start + i * 7) % len(pool)]) for i in range(n)]


def save(im, path):
    im.save(path, "JPEG", quality=88, optimize=True, progressive=True)
    return os.path.getsize(path)
