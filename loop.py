#!/usr/bin/env python3
"""Drawings of you in one pose, cut fast to a song.

  python loop.py sheet      every drawing with a ruled grid                                         -> sheet.jpg
  python loop.py render     the video, and a second copy with your song on it if loop.json names one -> drawing-loop.mp4

The drawings are in pictures/, in the order they play: 01.png, 02.png ... The words, the speed and the song are in loop.json,
and timing.txt says how long each picture stays. README.md explains all three.

Needs Python 3.9 or newer, ffmpeg, and one package, kept in this folder:
  python3 -m venv .venv
  .venv/bin/python -m pip install pillow        (on Windows: .venv\\Scripts\\python)
Then run it as .venv/bin/python loop.py ...
The idea is @lilliakaeruyo's: https://www.instagram.com/reel/Dfpekmjuo-8/
"""
import json
import re
import pathlib
import shutil
import subprocess
import sys

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError:
    sys.exit("Pillow is missing. In this folder, run:\n  python3 -m venv .venv\n  .venv/bin/python -m pip install pillow\n"
             "Then use .venv/bin/python in place of python. On Windows it's .venv\\Scripts\\python")

HERE = pathlib.Path(__file__).resolve().parent
W, H, FPS = 1080, 1920, 30
PAGE, INK = (253, 253, 253), (18, 18, 18)
X, Y, SIDE = 48, 468, 984                   # where the square sits on the page
SONG_BPM = 133                              # the speed of the song timing.txt was measured on
LOUD = -14                                  # how loud the copy with the song is, in LUFS
KINDS = (".png", ".jpg", ".jpeg", ".webp")
KNOWN = {"name": "", "handle": "", "line": "", "line_from": 4.5, "bpm": SONG_BPM, "song": "", "song_start": 0, "nudge": {}}


def load():
    p = dict(KNOWN)
    f = HERE / "loop.json"
    if f.exists():
        try:
            mine = json.loads(f.read_text(encoding="utf-8"))
        except ValueError as e:
            sys.exit(f"loop.json can't be read: {e}")
        odd = [k for k in mine if k not in KNOWN]
        if odd:
            sys.exit(f"loop.json has something I don't know: {', '.join(odd)}. It takes: {', '.join(KNOWN)}")
        p.update(mine)
    if not isinstance(p["bpm"], (int, float)) or not 60 <= p["bpm"] <= 220:
        sys.exit("bpm in loop.json is the song's beats a minute, a number from 60 to 220")
    files = [f for f in (HERE / "pictures").glob("*") if f.suffix.lower() in KINDS and not f.name.startswith(".")]
    p["files"] = sorted(files, key=lambda f: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", f.name)])      # 2.png before 10.png
    if len(p["files"]) < 2:
        sys.exit(f"Put your drawings in {HERE / 'pictures'}, named 01.png, 02.png and so on. I found {len(p['files'])}.")
    names = [f.stem for f in p["files"]]
    lost = [k for k in p["nudge"] if k not in names]
    if lost:
        sys.exit(f"loop.json nudges {', '.join(lost)}, and there's no picture with that name. There are: {', '.join(names)}")
    return p


def square(p, f):
    """One drawing as the square on the page, moved a little if loop.json says so: [right, down, size]."""
    im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    im = ImageOps.fit(im, (SIDE, SIDE), Image.LANCZOS)
    right, down, size = (list(p["nudge"].get(f.stem, [])) + [0, 0, 1][len(p["nudge"].get(f.stem, [])):])[:3]
    if (right, down, size) == (0, 0, 1):
        return im
    if size < 1:
        sys.exit(f"nudge can't make {f.stem} smaller: that leaves a gap at the edges. Enlarge the others, or have it drawn again.")
    need = max(size, 1 + 2 * abs(right) / SIDE, 1 + 2 * abs(down) / SIDE)          # as large as it takes to leave no gap at an edge
    if need > 1.25:
        sys.exit(f"{f.name} would have to be enlarged {need:.2f} times to move that far. Have it drawn again with the head in the right place.")
    if need > size:
        print(f"{f.stem}: enlarged {need:.2f} times, so that the move leaves no gap")
    big = im.resize((round(SIDE * need),) * 2, Image.LANCZOS)
    x, y = round((big.width - SIDE) / 2 - right), round((big.height - SIDE) / 2 - down)
    return big.crop((x, y, x + SIDE, y + SIDE))


def written(text, font, size, lean=0.0, gap=0.0, wide=None, thick=0.0):
    """Words as if by hand, see-through, cut to their edges. `wide` is the most room they may take, `thick` makes the pen heavier."""
    k = 6
    face = ImageFont.truetype(str(HERE / "fonts" / font), size * k)
    w, h = int(face.getlength(text) + gap * k * len(text)) + 120 * k, size * 2 * k
    m = Image.new("L", (w, h))
    d, x = ImageDraw.Draw(m), 50 * k
    if gap:
        for c in text:
            d.text((x, size * k * 0.4), c, font=face, fill=255)
            x += face.getlength(c) + gap * k
    else:
        d.text((x, size * k * 0.4), text, font=face, fill=255, stroke_width=round(thick * k), stroke_fill=255)
    m = m.transform(m.size, Image.AFFINE, (1, lean, -lean * h * 0.7, 0, 1, 0), Image.BICUBIC).resize((w // k, h // k), Image.LANCZOS)
    box = m.point(lambda v: 255 * (v > 20)).getbbox()
    if not box:
        sys.exit(f"The font can't draw this: {text}")
    m = m.crop(box)
    if wide and m.width > wide:
        m = m.resize((wide, round(m.height * wide / m.width)), Image.LANCZOS)
    im = Image.new("RGBA", m.size, INK + (0,))
    im.putalpha(m)
    return im


def pages(p):
    """Every drawing on its page: your name under it at the left, your handle at the right. Twice: without and with the line on top."""
    name = written(p["name"], "HerrVonMuellerhoff-Regular.ttf", 46, wide=440, thick=1.0) if p["name"] else None
    handle = written(p["handle"], "Gaegu-Regular.ttf", 35, 0.16, 1.3, 480) if p["handle"] else None
    line = written(p["line"], "Gaegu-Regular.ttf", 68, 0.16, 1.8, SIDE) if p["line"] else None
    plain, lined = [], []
    for f in p["files"]:
        a = Image.new("RGB", (W, H), PAGE)
        a.paste(square(p, f), (X, Y))
        if name:
            a.paste(name, (14, 1495 - name.height), name)
        if handle:
            a.paste(handle, (1068 - handle.width, 1498 - handle.height), handle)
        b = a.copy()
        if line:
            b.paste(line, ((W - line.width) // 2, 436 - line.height), line)
        plain.append(a)
        lined.append(b)
    return plain, lined


def cuts(p):
    """How many frames each picture stays, brought from the first song's speed to yours."""
    try:
        frames = [int(v) for r in (HERE / "timing.txt").read_text(encoding="utf-8").splitlines() if not r.lstrip().startswith("#") for v in r.split()]
    except ValueError as e:
        sys.exit(f"timing.txt has something in it that isn't a whole number: {e}")
    if not frames or min(frames) < 1:
        sys.exit("timing.txt needs whole numbers, 1 or more")
    k, at, done, out = SONG_BPM / p["bpm"], 0, 0, []
    for n in frames:
        at += n
        end = max(round(at * k), done + 1)
        out.append(end - done)
        done = end
    return out


def sheet(p):
    cell, n = 300, len(p["files"])
    out = Image.new("RGB", (5 * (cell + 10) - 10, -(-n // 5) * (cell + 40)), "white")
    d, face = ImageDraw.Draw(out), ImageFont.truetype(str(HERE / "fonts/Gaegu-Regular.ttf"), 26)
    for i, f in enumerate(p["files"]):
        x, y = i % 5 * (cell + 10), i // 5 * (cell + 40)
        out.paste(square(p, f).resize((cell, cell), Image.LANCZOS), (x, y))
        for q in range(1, 4):
            d.line((x + cell * q // 4, y, x + cell * q // 4, y + cell), fill=(255, 0, 90))
            d.line((x, y + cell * q // 4, x + cell, y + cell * q // 4), fill=(255, 0, 90))
        d.text((x + 4, y + cell + 4), f.stem, font=face, fill="black")
    out.save(HERE / "sheet.jpg", quality=90)
    k = cuts(p)
    print(f"{n} drawings, {len(k)} pictures on screen, {sum(k) / FPS:.1f} seconds. The last one is {p['files'][(len(k) - 1) % n].name}.")
    print(HERE / "sheet.jpg")


def ffmpeg():
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg is missing. On a Mac: brew install ffmpeg. On Windows: winget install ffmpeg")


def render(p):
    ffmpeg()
    out, k = HERE / "drawing-loop.mp4", cuts(p)
    plain, lined = ([a.tobytes() for a in side] for side in pages(p))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264",
                            "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    at = 0
    try:
        for i, n in enumerate(k):
            side = lined if p["line"] and at >= p["line_from"] * FPS - 2 else plain
            for _ in range(n):
                enc.stdin.write(side[i % len(side)])
            at += n
        enc.stdin.close()
    except BrokenPipeError:
        pass
    if enc.wait():
        sys.exit("ffmpeg couldn't write the video")
    print(f"{out}  {at / FPS:.1f} s, no sound, ends on {p['files'][(len(k) - 1) % len(plain)].name}")
    if p["song"]:
        song(p, out, at / FPS)


def song(p, pic, length):
    """A second copy with the song on it."""
    src = HERE / p["song"]
    if not src.exists():
        sys.exit(f"There's no {p['song']} in this folder")
    out, gain = pic.with_name("drawing-loop-with-song.mp4"), 0.0
    for _ in range(4):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(p["song_start"]), "-i", str(src), "-i", str(pic), "-filter_complex",
                        f"[0:a]atrim=0:{length},apad=whole_dur={length},volume={gain:.2f}dB,alimiter=limit=0.8:level=false,aresample=48000[a]",
                        "-map", "1:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", str(length), "-movflags", "+faststart", str(out)], check=True)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
        loud = float([v for v in r.splitlines() if v.strip().startswith("I:")][-1].split()[1])
        if abs(loud - LOUD) <= 0.3 or loud < -60:
            break
        gain += LOUD - loud
    print(out)


if __name__ == "__main__":
    todo = {"sheet": sheet, "render": render}
    if len(sys.argv) != 2 or sys.argv[1] not in todo:
        sys.exit(__doc__)
    todo[sys.argv[1]](load())
