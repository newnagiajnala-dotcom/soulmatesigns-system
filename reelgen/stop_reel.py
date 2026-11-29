"""Stop-the-video letter reel (owner 29 Nov: "can't post same-look reels daily" -> rotate formats).
Big glowing letter flashes A-Z fast in a heart; hook "STOP the video to see your soulmate's initial";
viewers pause, screenshot and comment the letter they got. Ends on the shared "Comment <WORD>" card.
usage: python3 reelgen/stop_reel.py <out.mp4> [WORD] [seconds]
"""
import math, os, random, subprocess, sys, shutil
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chart_reel import f, heart, card, W, H

FPS = 30
BG, INK, PINK = (18, 12, 34), (255, 245, 250), (255, 105, 160)
LETTERS = "ABCDEFGHIJKLMNOPRSTVW"  # common first-name initials, no Q/U/X/Y/Z

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im); rnd = random.Random(3)
    for _ in range(260):  # stars
        x, y = rnd.randrange(W), rnd.randrange(H); r = rnd.choice([1, 1, 2, 3])
        c = rnd.randint(120, 255); d.ellipse([x - r, y - r, x + r, y + r], fill=(c, c, min(255, c + 30)))
    for i, line in enumerate(["STOP the video", "to see your", "soulmate's initial"]):
        s = 132 if i == 0 else 96
        d.text((W / 2, 230 + i * 120 + (0 if i == 0 else 20)), line, font=f(s), fill=PINK if i == 0 else INK, anchor="mm")
    d.text((W / 2, 1640), "screenshot it & comment", font=f(78), fill=INK, anchor="mm")
    d.text((W / 2 - 30, 1740), "the letter you got", font=f(78), fill=PINK, anchor="mm")
    ax = W / 2 + 300; d.line([(ax, 1700), (ax, 1770)], fill=PINK, width=8)
    d.polygon([(ax - 26, 1760), (ax + 26, 1760), (ax, 1800)], fill=PINK)
    return im

def glow_heart(size):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx, cy, k = W / 2, 960, size / 17.0  # classic parametric heart, centred on the letter
    pts = [(cx + k * 16 * math.sin(t) ** 3, cy - k * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)))
           for t in [i * 2 * math.pi / 200 for i in range(200)]]
    d.polygon(pts, fill=PINK + (255,))
    g = lay.filter(ImageFilter.GaussianBlur(40))
    return Image.alpha_composite(g, lay)

def frame_with(b, letter, pulse):
    im = b.convert("RGBA"); im = Image.alpha_composite(im, glow_heart(330 + 14 * pulse))
    d = ImageDraw.Draw(im)
    d.text((W / 2 - 10, 950), letter, font=f(520), fill=INK, anchor="mm", stroke_width=6, stroke_fill=(120, 20, 70))
    return im.convert("RGB")

def main(out, word="STOP", secs="8"):
    secs = float(secs); tmp = out + "_f"; os.makedirs(tmp, exist_ok=True)
    b = base(); rnd = random.Random(11); n = int(secs * FPS); letter = "A"
    for i in range(n):
        if i % 4 == 0:  # new letter every 4 frames (7.5 letters/s): readable on pause, too fast to pick
            letter = rnd.choice([c for c in LETTERS if c != letter])
        frame_with(b, letter, math.sin(i / 5)).save(f"{tmp}/{i:04d}.png")
    end = card(frame_with(b, "?", 0), {"theme": "night"},
               ["Want to see your", "soulmate's FACE?", "Comment", "and we'll message you the link"], big=(3, word))
    for j in range(n, n + 3 * FPS): end.save(f"{tmp}/{j:04d}.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out], check=True)
    shutil.rmtree(tmp); print(out)

if __name__ == "__main__":
    main(*sys.argv[1:4])
