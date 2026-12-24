"""Overlay hook text + red FACE banner on an AI clip, add a 2 s end card.
usage: python3 ai_overlay.py in.mp4 out.mp4 "HOOK LINE 1" "HOOK LINE 2"
"""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = os.path.dirname(os.path.abspath(__file__))
CAV = os.path.join(D, "fonts/Caveat.ttf")
W, H = 1080, 1920
RED = (190, 20, 55)


def font(s): return ImageFont.truetype(CAV, s)


def centered(d, y, text, fnt, fill, shadow=True):
    w = d.textlength(text, font=fnt)
    x = (W - w) / 2
    if shadow:
        for dx, dy in ((3, 3), (-2, 2), (2, -2), (0, 4)):
            d.text((x + dx, y + dy), text, font=fnt, fill=(0, 0, 0, 200))
    d.text((x, y), text, font=fnt, fill=fill)


def overlay_png(path, l1, l2):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # soft dark gradient at top for legibility
    g = Image.new("RGBA", (W, 700), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    for i in range(700):
        gd.line([(0, i), (W, i)], fill=(0, 0, 0, int(150 * (1 - i / 700))))
    im.alpha_composite(g, (0, 0))
    d = ImageDraw.Draw(im)
    for size in (118, 108, 98, 88, 80):
        f1 = font(size)
        if max(d.textlength(l1, font=f1), d.textlength(l2, font=f1)) < W - 90:
            break
    centered(d, 170, l1, f1, (255, 255, 255, 255))
    centered(d, 170 + int(size * 1.1), l2, f1, (255, 255, 255, 255))
    # red banner
    by = 170 + int(size * 2.35)
    d.rounded_rectangle([60, by, W - 60, by + 110], radius=40, fill=RED + (240,))
    centered(d, by + 18, "Comment FACE to see your soulmate's face", font(64), (255, 255, 255, 255), shadow=False)
    im.save(path)


def endcard_png(path):
    im = Image.new("RGBA", (W, H), (250, 228, 232, 255))
    d = ImageDraw.Draw(im)
    centered(d, 640, "Want to see your", font(110), (60, 20, 30, 255), shadow=False)
    centered(d, 770, "soulmate's face?", font(110), (60, 20, 30, 255), shadow=False)
    centered(d, 930, "Comment", font(100), (60, 20, 30, 255), shadow=False)
    centered(d, 1040, "FACE", font(230), RED + (255,), shadow=False)
    centered(d, 1310, "and we'll send it to you", font(84), (60, 20, 30, 255), shadow=False)
    im.convert("RGB").save(path)


def main():
    src, out, l1, l2 = sys.argv[1:5]
    t = tempfile.mkdtemp()
    ov, ec = os.path.join(t, "ov.png"), os.path.join(t, "ec.png")
    overlay_png(ov, l1, l2)
    endcard_png(ec)
    main_mp4, end_mp4 = os.path.join(t, "main.mp4"), os.path.join(t, "end.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", ov, "-filter_complex",
                    f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps=30[v];[v][1:v]overlay=0:0,format=yuv420p[o]",
                    "-map", "[o]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", main_mp4], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", "2", "-i", ec, "-vf", "fps=30,format=yuv420p",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", end_mp4], check=True)
    lst = os.path.join(t, "l.txt")
    open(lst, "w").write(f"file '{main_mp4}'\nfile '{end_mp4}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c", "copy", "-movflags", "+faststart", out], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", out, "-frames:v", "1", out + ".png"], check=True)


if __name__ == "__main__":
    main()
