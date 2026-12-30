# -*- coding: utf-8 -*-
"""Tagesproduktion @ki_innovation_biz - laeuft in der Composio-Sandbox.
Rendert 15 JPEGs, baut 2 MP4s (16,0 s, Takt 0,7/1,3/3,4/3,5/3,5/3,6) und committet
alles ueber GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS ins oeffentliche Asset-Repo."""
import os, sys, json, base64, subprocess, urllib.request, shutil

BASE   = "/mnt/files/prod"
FONTS  = "/mnt/files/fonts"
OUT    = f"{BASE}/out"
OWNER, REPO, BRANCH = "Maxklee123", "ki-kapital-assets", "main"
RAWBASE = f"https://raw.githubusercontent.com/{OWNER}/{REPO}/{BRANCH}"

def log(*a): print(*a, flush=True)

def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 5000:
        return dest
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=40) as r, open(dest, "wb") as f:
        f.write(r.read())
    return dest

def ensure_fonts():
    os.makedirs(FONTS, exist_ok=True)
    gf = "https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/"
    for n in ("Poppins-Bold.ttf", "Poppins-ExtraBold.ttf", "Poppins-Regular.ttf"):
        fetch(gf + n, f"{FONTS}/{n}")
    dj = f"{FONTS}/DejaVuSansMono-Bold.ttf"
    if not os.path.exists(dj):
        for c in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
                  "/usr/share/fonts/dejavu/DejaVuSansMono-Bold.ttf"):
            if os.path.exists(c):
                shutil.copy(c, dj); break
        else:
            import matplotlib, glob
            g = glob.glob(os.path.join(os.path.dirname(matplotlib.__file__),
                                       "mpl-data/fonts/ttf/DejaVuSansMono-Bold.ttf"))
            if g: shutil.copy(g[0], dj)
    miss = [f for f in ("Poppins-Bold.ttf", "Poppins-ExtraBold.ttf",
                        "Poppins-Regular.ttf", "DejaVuSansMono-Bold.ttf")
            if not os.path.exists(f"{FONTS}/{f}")]
    if miss: raise RuntimeError("Fonts fehlen: " + ", ".join(miss))
    log("Fonts ok")

def ffmpeg_bin():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

DUR = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]
FRM = [21, 39, 102, 105, 105, 108]

def build_reel(tag, out_mp4):
    ff = ffmpeg_bin()
    tmp = f"{BASE}/tmp_{tag}"
    shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    listf = f"{tmp}/list.txt"
    with open(listf, "w") as lf:
        for i in range(6):
            n, d, fr = i + 1, DUR[i], FRM[i]
            z = ("min(zoom+0.0009,1.13)" if i % 2 == 0
                 else "if(lte(zoom,1.0),1.12,max(zoom-0.0009,1.0))")
            seg = f"{tmp}/seg{n}.mp4"
            subprocess.run([ff, "-y", "-loglevel", "error", "-loop", "1",
                "-i", f"{OUT}/reel_{tag}_f{n}.jpg",
                "-vf", (f"scale=2160:3840:flags=lanczos,zoompan=z='{z}':d={fr}:"
                        "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,"
                        "setsar=1,format=yuv420p"),
                "-t", str(d), "-an", "-c:v", "libx264", "-preset", "medium",
                "-crf", "20", "-pix_fmt", "yuv420p", seg], check=True)
            lf.write(f"file '{seg}'\n")
    subprocess.run([ff, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
        "-i", listf, "-f", "lavfi", "-i",
        "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high",
        "-level", "4.0", "-preset", "medium", "-crf", "30", "-maxrate", "800k",
        "-bufsize", "1600k", "-pix_fmt", "yuv420p", "-g", "60", "-r", "30",
        "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", out_mp4], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    log("Reel", tag, os.path.getsize(out_mp4), "Bytes")
    return out_mp4

def render_all():
    sys.path.insert(0, BASE)
    os.environ["FONT_DIR"] = FONTS
    import hook_renderer as HR
    HR.FONT_DIR = FONTS
    import pillow_render as P
    P.FONT_DIR = FONTS
    import content as C
    from PIL import Image, ImageDraw
    os.makedirs(OUT, exist_ok=True)

    slots = ["story1", "reelA", "reelB", "story2", "story3"]
    photos = HR.pick_photos_for_day(C.THEMA, C.DATUM, slots)
    log("Fotos:", {k: v[1] for k, v in photos.items()})

    def story(spec, slot, dest):
        HR.render_hook_slide(photos[slot][2], spec["kicker"], spec["title"],
                             spec["sub"], fmt="story", pager="", output_path=dest)
        im = Image.open(dest).convert("RGB"); d = ImageDraw.Draw(im)
        y = 1920 - 92 - 110
        if spec.get("src"):
            d.text((92, y), spec["src"], font=HR._font("mono", 20), fill=(110, 118, 132))
        if spec.get("foot"):
            d.text((92, y - 46), spec["foot"], font=HR._font("mono", 26),
                   fill=HR.hex_to_rgb("#C6F24E"))
        im.save(dest, "JPEG", quality=90)

    story(C.STORY1, "story1", f"{OUT}/story1.jpg")
    story(C.STORY2, "story2", f"{OUT}/story2.jpg")
    story(C.STORY3, "story3", f"{OUT}/story3.jpg")
    for tag, spec, slot in (("a", C.REEL_A, "reelA"), ("b", C.REEL_B, "reelB")):
        HR.render_hook_slide(photos[slot][2], spec[0]["kicker"], spec[0]["title"],
                             spec[0]["sub"], fmt="story", pager="",
                             output_path=f"{OUT}/reel_{tag}_f1.jpg")
        for i, fr in enumerate(spec[1:], start=2):
            P.BUILDERS[fr["t"]](fr, f"{OUT}/reel_{tag}_f{i}.jpg")
    for k, v in (("caption_story1.txt", C.CAP_STORY1), ("caption_reel_a.txt", C.CAP_REEL_A),
                 ("caption_reel_b.txt", C.CAP_REEL_B), ("caption_story2.txt", C.CAP_STORY2),
                 ("caption_story3.txt", C.CAP_STORY3)):
        open(f"{OUT}/{k}", "w", encoding="utf-8").write(v)
    build_reel("a", f"{OUT}/reel_a.mp4")
    build_reel("b", f"{OUT}/reel_b.mp4")
    log("Render fertig:", sorted(os.listdir(OUT)))
    return C

PLAN = [
    ("1", "09:00", "Story",  [("story1.jpg", "story1.jpg"), ("caption_story1.txt", "caption_story1.txt")], "caption_story1.txt"),
    ("2", "10:00", "Reel A", [(f"reel_a_f{i}.jpg", f"f{i}.jpg") for i in range(1, 7)]
                             + [("reel_a.mp4", "reel_a.mp4"), ("caption_reel_a.txt", "caption_reel_a.txt")], "caption_reel_a.txt"),
    ("3", "14:00", "Reel B", [(f"reel_b_f{i}.jpg", f"f{i}.jpg") for i in range(1, 7)]
                             + [("reel_b.mp4", "reel_b.mp4"), ("caption_reel_b.txt", "caption_reel_b.txt")], "caption_reel_b.txt"),
    ("4", "15:00", "Story",  [("story2.jpg", "story2.jpg"), ("caption_story2.txt", "caption_story2.txt")], "caption_story2.txt"),
    ("5", "20:00", "Story",  [("story3.jpg", "story3.jpg"), ("caption_story3.txt", "caption_story3.txt")], "caption_story3.txt"),
]

def commit_all(C, runner):
    import time
    results = {}
    manifest = {}
    for slot, t, fmt, files, cap in PLAN:
        manifest[slot] = {"time": t, "format": fmt, "files": [dst for _, dst in files],
                          "caption": cap, "thema": C.THEMA, "saeule": C.SAEULE,
                          "caption_chars": len(open(f"{OUT}/{cap}", encoding="utf-8").read())}
    open(f"{OUT}/manifest.json", "w", encoding="utf-8").write(
        json.dumps(manifest, indent=1, ensure_ascii=False))

    jobs = []
    for slot, t, fmt, files, cap in PLAN:
        for src, dst in files:
            jobs.append((f"{OUT}/{src}", f"assets/{C.DATUM}/slot-{slot}/{dst}"))
    jobs.append((f"{OUT}/manifest.json", f"assets/{C.DATUM}/manifest.json"))

    for local, path in jobs:
        b64 = base64.b64encode(open(local, "rb").read()).decode()
        ok, err = False, None
        for attempt in range(3):
            try:
                r, e = runner("GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS",
                              {"owner": OWNER, "repo": REPO, "branch": BRANCH, "path": path,
                               "message": f"Produktion {C.DATUM}", "content": b64},
                              account="github_gluma-big")
                if e: raise RuntimeError(str(e)[:200])
                ok = True; break
            except Exception as ex:
                err = str(ex)[:200]; time.sleep(20 * (attempt + 1))
        results[path] = "OK" if ok else f"FEHLER: {err}"
        log(("  ok " if ok else "FEHL ") + path + ("" if ok else " :: " + str(err)))
    return results
