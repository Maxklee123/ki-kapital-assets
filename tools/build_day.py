# -*- coding: utf-8 -*-
import os, sys, json, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
os.environ.setdefault("BRAND", REPO)
CDATE = os.environ["CDATE"]
OUT = os.environ.get("OUT", os.path.join(REPO, "assets", CDATE))
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")

sys.path.insert(0, HERE)
import render_v3 as R

spec = importlib.util.spec_from_file_location("content", os.path.join(HERE, "content_%s.py" % CDATE))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
assert C.DATE == CDATE

MAKERS = {"hook": R.f_hook, "text": R.f_text, "number": R.f_number, "steps": R.f_steps,
          "save": R.f_save, "cta": R.f_cta, "teaser": R.f_teaser,
          "question": R.f_question, "dm": R.f_dm}
MAXCAP = 2200

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(" ".join(cmd[-3:]) + "\n" + r.stderr[-1200:])

def seg(src, dst, dur, z0, z1):
    n = max(1, int(round(dur * 30)))
    vf = ("scale=1620:2880,zoompan=z='%.5f+(%.5f)*on/%d':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
          ":d=%d:s=1080x1920:fps=30,format=yuv420p" % (z0, z1 - z0, n, n))
    run([FFMPEG, "-y", "-loglevel", "error", "-loop", "1", "-i", src, "-vf", vf,
         "-frames:v", str(n), "-r", "30", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "26", "-pix_fmt", "yuv420p", dst])

def build_reel(dst, stem):
    segs = []
    for i, dur in enumerate(C.TAKT, 1):
        s = os.path.join(dst, "seg-%d.mp4" % i)
        z0 = 1.0 + 0.012 * (i - 1)
        seg(os.path.join(dst, "f%d.jpg" % i), s, dur, z0, z0 + 0.055)
        segs.append(s)
    lst = os.path.join(dst, "segs.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
    vonly = os.path.join(dst, "_v.mp4")
    run([FFMPEG, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vonly])
    out = os.path.join(dst, "%s.mp4" % stem)
    run([FFMPEG, "-y", "-loglevel", "error", "-i", vonly,
         "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
         "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k",
         "-movflags", "+faststart", out])
    for f in segs + [lst, vonly]:
        os.remove(f)
    return out

man = {}
for slot, s in sorted(C.SLOTS.items()):
    dst = os.path.join(OUT, "slot-%s" % slot)
    os.makedirs(dst, exist_ok=True)
    stem, files = s["stem"], []
    cap = s["caption"]
    assert len(cap) <= MAXCAP, "Caption Slot %s zu lang: %d" % (slot, len(cap))
    if len(s["frames"]) == 1:
        kind, kw = s["frames"][0]
        p = os.path.join(dst, "%s.jpg" % stem)
        R.save(MAKERS[kind](**kw), p); files.append("%s.jpg" % stem)
        print("slot %s %-14s %7d B" % (slot, stem + ".jpg", os.path.getsize(p)))
    else:
        assert len(s["frames"]) == 6
        for i, (kind, kw) in enumerate(s["frames"], 1):
            p = os.path.join(dst, "f%d.jpg" % i)
            R.save(MAKERS[kind](**kw), p); files.append("f%d.jpg" % i)
            print("slot %s %-14s %7d B" % (slot, "f%d.jpg" % i, os.path.getsize(p)))
    open(os.path.join(dst, s["capname"]), "w").write(cap)
    files.append(s["capname"])
    if len(s["frames"]) > 1:
        p = build_reel(dst, stem); files.append("%s.mp4" % stem)
        print("slot %s %-14s %7d B" % (slot, stem + ".mp4", os.path.getsize(p)))
    man[slot] = {"time": s["time"], "format": s["format"], "files": files,
                 "caption": s["capname"], "caption_chars": len(cap)}
json.dump(man, open(os.path.join(OUT, "manifest.json"), "w"), indent=1, ensure_ascii=False)
print("manifest ok")
