# -*- coding: utf-8 -*-
"""Hook-Slide Renderer (Pillow-basiert, fuer Composio-Sandbox).
Rendert Slide 1 / Frame 1 mit Full-Bleed-Foto + Marken-Overlay.
Braucht: Pillow, Poppins-TTF + DejaVuSansMono-TTF unter FONT_DIR.
"""
import os, base64, urllib.request
from PIL import Image, ImageDraw, ImageFont

BRAND = {
    "bg": "#07080B", "accent": "#C6F24E", "violet": "#7C5CFF",
    "ink": "#FFFFFF", "muted": "#8A90A0", "handle": "@ki_innovation_biz"
}
FONT_DIR = "/mnt/files/fonts"

# Pexels-Fotobank: Keyword -> Pexels-URL (1080px breit)
PHOTO_BANK = {
    "ai":           "https://images.pexels.com/photos/8386440/pexels-photo-8386440.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
    "chip":         "https://images.pexels.com/photos/3861969/pexels-photo-3861969.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
    "server":       "https://images.pexels.com/photos/325229/pexels-photo-325229.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
    "aktien":       "https://images.pexels.com/photos/7567443/pexels-photo-7567443.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
    "innovation":   "https://images.pexels.com/photos/373543/pexels-photo-373543.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
    "code":         "https://images.pexels.com/photos/546819/pexels-photo-546819.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
    "city":         "https://images.pexels.com/photos/3075993/pexels-photo-3075993.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
    "daten":        "https://images.pexels.com/photos/2599244/pexels-photo-2599244.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
    "geld":         "https://images.pexels.com/photos/6801648/pexels-photo-6801648.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
    "roboter":      "https://images.pexels.com/photos/8386369/pexels-photo-8386369.jpeg?auto=compress&cs=tinysrgb&w=1080&h=1620&fit=crop",
}

# Bereits auf GitHub gehostete Versionen (raw-URLs):
PHOTO_BANK_GITHUB = {k: f"https://raw.githubusercontent.com/Maxklee123/ki-kapital-assets/main/photos/{k2}.jpg"
    for k, k2 in [
        ("ai", "ai_robot"), ("chip", "ai_chip"), ("server", "data_center"),
        ("aktien", "stock_market"), ("innovation", "innovation"), ("code", "coding"),
        ("city", "future_city"), ("daten", "neural_net"), ("geld", "money_tech"),
        ("roboter", "robot_hand"),
    ]
}

def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def _font(name, size):
    paths = {
        "bold": os.path.join(FONT_DIR, "Poppins-Bold.ttf"),
        "extrabold": os.path.join(FONT_DIR, "Poppins-ExtraBold.ttf"),
        "regular": os.path.join(FONT_DIR, "Poppins-Regular.ttf"),
        "mono": os.path.join(FONT_DIR, "DejaVuSansMono-Bold.ttf"),
    }
    return ImageFont.truetype(paths.get(name, paths["bold"]), size)


def download_photo(keyword):
    """Foto aus der Bank laden (Pexels-CDN). Gibt Dateipfad zurueck."""
    url = PHOTO_BANK.get(keyword, PHOTO_BANK["ai"])
    dest = f"/mnt/files/photos/{keyword}.jpg"
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if not os.path.exists(dest):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=20).read()
        with open(dest, "wb") as f:
            f.write(data)
    return dest


def pick_photo_keyword(topic_text):
    """Waehlt das beste Foto-Keyword basierend auf dem Thema."""
    topic = topic_text.lower()
    mapping = [
        (["aktie", "boerse", "depot", "kurs", "rendite", "dividende"], "aktien"),
        (["nvidia", "amd", "chip", "gpu", "halbleiter", "prozessor"], "chip"),
        (["geld", "verdien", "einkommen", "monetar", "business"], "geld"),
        (["robot", "automat", "humanoid"], "roboter"),
        (["code", "programm", "software", "entwickl", "api"], "code"),
        (["server", "cloud", "rechenzentrum", "infrastruktur"], "server"),
        (["stadt", "city", "zukunft", "smart"], "city"),
        (["daten", "data", "analyse", "neural", "netz"], "daten"),
        (["innovat", "startup", "gruend", "disruption"], "innovation"),
    ]
    for keywords, photo_key in mapping:
        if any(kw in topic for kw in keywords):
            return photo_key
    return "ai"  # Default


def render_hook_slide(photo_path, kicker, title, sub="",
                      fmt="feed", pager="", output_path=None):
    """
    Hook-Slide mit Full-Bleed-Foto + Marken-Overlay rendern.

    title: Woerter zwischen *...* werden in Akzentfarbe dargestellt.
    fmt: "feed" (1080x1350) oder "story" (1080x1920)
    """
    W = 1080
    H = 1350 if fmt == "feed" else 1920
    PAD = 76 if fmt == "feed" else 92

    # Foto laden und cover-fitten
    photo = Image.open(photo_path).convert("RGB")
    scale = max(W / photo.width, H / photo.height)
    pw, ph = int(photo.width * scale), int(photo.height * scale)
    photo = photo.resize((pw, ph), Image.LANCZOS)
    left = (pw - W) // 2
    top_ = (ph - H) // 2
    photo = photo.crop((left, top_, left + W, top_ + H))

    canvas = photo.copy()
    draw = ImageDraw.Draw(canvas)

    # Gradient-Overlay
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    for y in range(H):
        r = y / H
        if r < 0.15:
            alpha = int(180 - r / 0.15 * 80)
        elif r < 0.4:
            alpha = int(100 - (r - 0.15) / 0.25 * 50)
        elif r < 0.6:
            alpha = 50
        elif r < 0.85:
            alpha = int(50 + (r - 0.6) / 0.25 * 120)
        else:
            alpha = int(170 + (r - 0.85) / 0.15 * 60)
        odraw.rectangle([(0, y), (W, y + 1)], fill=(7, 8, 11, alpha))
    canvas = canvas.convert("RGBA")
    canvas = Image.alpha_composite(canvas, overlay)
    canvas = canvas.convert("RGB")
    draw = ImageDraw.Draw(canvas)

    # Akzent-Leiste unten
    for x in range(W):
        ratio = x / W
        r = int(198 + (124 - 198) * ratio)
        g = int(242 + (92 - 242) * ratio)
        b = int(78 + (255 - 78) * ratio)
        draw.rectangle([(x, H - 5), (x + 1, H)], fill=(r, g, b))

    # Kicker-Bar oben links
    kf = _font("mono", 22)
    kb = draw.textbbox((0, 0), kicker.upper(), font=kf)
    kw_, kh_ = kb[2] - kb[0], kb[3] - kb[1]
    kx, ky = PAD, PAD
    pw_, ph_ = kw_ + 40, kh_ + 20
    draw.rounded_rectangle([(kx, ky), (kx + pw_, ky + ph_)], radius=8,
                           fill=(7, 8, 11, 180))
    draw.rectangle([(kx, ky + 4), (kx + 3, ky + ph_ - 4)],
                   fill=hex_to_rgb(BRAND["accent"]))
    draw.text((kx + 22, ky + 10), kicker.upper(), font=kf,
              fill=hex_to_rgb(BRAND["accent"]))

    # Pager oben rechts
    if pager:
        pf = _font("mono", 22)
        pb_ = draw.textbbox((0, 0), pager, font=pf)
        draw.text((W - PAD - (pb_[2] - pb_[0]), ky + 10), pager,
                  font=pf, fill=hex_to_rgb(BRAND["muted"]))

    # Titel
    tf = _font("extrabold", 78 if fmt == "feed" else 72)
    title_upper = title.upper()
    # Auto-wrap
    words = title_upper.replace("*", "").split()
    lines, current = [], ""
    for w in words:
        test = f"{current} {w}".strip()
        tb_ = draw.textbbox((0, 0), test, font=tf)
        if tb_[2] - tb_[0] > W - PAD * 2 - 20:
            if current:
                lines.append(current)
            current = w
        else:
            current = test
    if current:
        lines.append(current)

    # Akzent-Woerter extrahieren
    accent_words = set()
    in_accent = False
    for ch in title.upper().split():
        if ch.startswith("*"):
            in_accent = True
            ch = ch.lstrip("*")
        if ch.endswith("*"):
            accent_words.add(ch.rstrip("*"))
            in_accent = False
            continue
        if in_accent:
            accent_words.add(ch)

    title_y = int(H * 0.42) if fmt == "feed" else int(H * 0.38)
    line_h = 86 if fmt == "feed" else 80
    for li, line in enumerate(lines):
        ly = title_y + li * line_h
        x_cur = PAD
        for word in line.split():
            clean = word.strip("*")
            color = hex_to_rgb(BRAND["accent"]) if clean in accent_words else hex_to_rgb(BRAND["ink"])
            draw.text((x_cur + 3, ly + 3), clean, font=tf, fill=(0, 0, 0))
            draw.text((x_cur, ly), clean, font=tf, fill=color)
            wb_ = draw.textbbox((0, 0), clean + " ", font=tf)
            x_cur += wb_[2] - wb_[0]

    # Untertitel
    if sub:
        sf = _font("regular", 32)
        sub_y = title_y + len(lines) * line_h + 20
        draw.text((PAD + 2, sub_y + 2), sub, font=sf, fill=(0, 0, 0, 120))
        draw.text((PAD, sub_y), sub, font=sf, fill=(224, 228, 236))

    # Handle unten rechts
    hf = _font("mono", 18)
    hb_ = draw.textbbox((0, 0), BRAND["handle"], font=hf)
    hw_ = hb_[2] - hb_[0]
    hx = W - PAD - hw_ - 36
    hy = H - PAD - 44
    draw.rounded_rectangle([(hx, hy), (W - PAD, hy + 38)], radius=19,
                           fill=(7, 8, 11, 165), outline=(255, 255, 255, 30))
    draw.text((hx + 18, hy + 9), BRAND["handle"], font=hf, fill=(176, 184, 200))

    # Swipe unten links (nur Feed)
    if fmt == "feed":
        swf = _font("mono", 20)
        draw.text((PAD, H - PAD - 36), "SWIPE", font=swf, fill=(255, 255, 255, 180))
        draw.text((PAD + 100, H - PAD - 38), "\u2192", font=_font("bold", 26),
                  fill=hex_to_rgb(BRAND["accent"]))

    if not output_path:
        output_path = "/mnt/files/hook_slide.jpg"
    canvas.save(output_path, "JPEG", quality=92)
    return output_path


# ===================================================================
# FOTOBANK V2 (ab 04.09.2026) - Job- und Bueromotive statt Tech-Stock.
# Grund: die 10er-Tech-Bank wiederholte sich sichtbar ueber die Tage und
# passte inhaltlich nicht zur Zielgruppe (Angestellte, kein Tech-Bezug).
# 37 gepruefte Pexels-Fotos in fuenf Motivgruppen. Auswahl ist deterministisch
# ueber Datum + Slot -> innerhalb eines Tages nie zweimal dasselbe Foto,
# ueber die Tage rotiert der Startpunkt.
# ===================================================================
import hashlib

PHOTO_GROUPS = {
    "gespraech":    [5439455, 5439368, 5668863, 4226120, 5439143, 5439447, 5439449, 4225927, 4342496],
    "meeting":      [8463151, 5945799, 4872028, 7495291, 8190827, 9034280, 5324983, 7580648, 1181358],
    "schreibtisch": [1604025, 5704728, 17781874, 3747070, 5472315, 6611936, 225767, 5717687],
    "notizen":      [7550894, 4443134, 8640080, 8546548, 5357177, 7583440, 36496969, 3183170],
    "zahlen":       [8145328, 6476797, 2102416, 12899095],
}
GROUP_ORDER = ["gespraech", "schreibtisch", "meeting", "notizen", "zahlen"]

def pexels_url(photo_id, w=1080, h=1620):
    return (f"https://images.pexels.com/photos/{photo_id}/pexels-photo-{photo_id}.jpeg"
            f"?auto=compress&cs=tinysrgb&w={w}&h={h}&fit=crop")

def photo_repo_url(photo_id):
    return ("https://raw.githubusercontent.com/Maxklee123/ki-kapital-assets/main/"
            f"photos/px_{photo_id}.jpg")

def download_photo_id(photo_id):
    """Einzelfoto per Pexels-ID laden. Faellt auf das Asset-Repo zurueck."""
    dest = f"/mnt/files/photos/px_{photo_id}.jpg"
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.exists(dest) and os.path.getsize(dest) > 10000:
        return dest
    last = None
    for u in (pexels_url(photo_id), photo_repo_url(photo_id)):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=25).read()
            with open(dest, "wb") as f:
                f.write(data)
            return dest
        except Exception as ex:
            last = ex
    raise RuntimeError(f"Foto {photo_id} nicht ladbar: {last}")

def pick_photo_group(topic_text):
    """Motivgruppe aus dem Tagesthema. Zielgruppe sind Angestellte -
    deshalb gewinnen Buero-Motive vor Tech-Motiven."""
    t = (topic_text or "").lower()
    mapping = [
        (["jahresgespraech", "jahresgespräch", "gehalt", "beurteilung", "feedback",
          "vorgesetzt", "chef", "fuehrungskraft", "führungskraft", "bewerbung",
          "befoerderung", "beförderung", "absage", "uebergabe", "übergabe"], "gespraech"),
        (["meeting", "besprechung", "agenda", "protokoll", "termin", "team",
          "workshop", "abstimmung", "runde"], "meeting"),
        (["notiz", "plan", "liste", "todo", "to-do", "struktur", "gliederung",
          "vorbereitung", "checkliste", "prompt"], "notizen"),
        (["zahl", "excel", "tabelle", "auswertung", "report", "reporting",
          "kennzahl", "analyse", "bericht", "statistik"], "zahlen"),
        (["mail", "inbox", "posteingang", "schreibtisch", "laptop", "dokument",
          "praesentation", "präsentation", "recherche", "schreiben"], "schreibtisch"),
    ]
    for keys, grp in mapping:
        if any(k in t for k in keys):
            return grp
    return "schreibtisch"

def pick_photos_for_day(topic_text, datestr, slots):
    """Je Slot ein eigenes Foto aus einer eigenen Motivgruppe.
    Innerhalb eines Tages garantiert kollisionsfrei; ueber die Tage rotierend.
    Rueckgabe: {slot: (gruppe, photo_id, lokaler_pfad)}"""
    primary = pick_photo_group(topic_text)
    order = [primary] + [g for g in GROUP_ORDER if g != primary]
    seed = int(hashlib.sha1(datestr.encode()).hexdigest(), 16)
    used, out = set(), {}
    for n, slot in enumerate(slots):
        grp = order[n % len(order)]
        ids = PHOTO_GROUPS[grp]
        for k in range(len(ids)):
            pid = ids[(seed + n * 7 + k) % len(ids)]
            if pid not in used:
                used.add(pid)
                out[slot] = (grp, pid, download_photo_id(pid))
                break
    return out
