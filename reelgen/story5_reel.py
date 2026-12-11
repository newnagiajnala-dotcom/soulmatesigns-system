"""Story reel 5 (original): 'HE WAITED. / SHE FINALLY LOOKED UP.' 9 s, motion from frame 0.
He stands under a glowing street lamp from frame 0; she walks in past crossed-out labels; meet + heart by 3 s.
She walks away from crossed-out labels (EX / SITUATIONSHIP / MIXED SIGNALS) toward a lit door;
the faceless '?' man steps out; they meet; heart. 12 s, hook visible from frame 0, payoff < 8 s.
Usage: python3 story3_reel.py out.mp4
"""
import math, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
import climb2_reel as c

W, H, FPS, DUR = c.W, c.H, c.FPS, 9
N = FPS * DUR
GROUND = 1400
LABELS = [("TOO BUSY", 0.2), ("TOO GUARDED", 0.6), ("NOT READY", 1.0)]
LAMP_X = 900


def frame(f):
    t = f / FPS
    img = Image.new("RGBA", (W, H), c.BG + (255,))
    d = ImageDraw.Draw(img)
    for (sx, sy, ph, r) in c.STARS:
        a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 2 + ph))
        col = tuple(int(c.lerp(c.BG[i], 210, a * 0.8)) for i in range(3))
        d.ellipse((sx - r / 2, sy - r / 2, sx + r / 2, sy + r / 2), fill=col)
    c.glow(img, (900, 110), 60, (255, 236, 190), 0.35)
    d = ImageDraw.Draw(img)
    d.ellipse((865, 75, 935, 145), fill=(246, 236, 210))
    d.ellipse((884, 64, 954, 134), fill=c.BG)

    # ground
    d.rectangle((0, GROUND, W, H), fill=(18, 20, 31))
    d.line([(0, GROUND), (W, GROUND)], fill=c.ROCK_EDGE, width=3)

    # labels on the left, crossed out as she walks away
    for i, (lab, tx) in enumerate(LABELS):
        y = 800 + i * 110
        cross = c.ease(c.seg(f, tx, tx + 0.5))
        fade = 1 - 0.55 * cross
        col = tuple(int(c.lerp(c.BG[k], c.GHOST[k], fade)) for k in range(3))
        d.text((60, y), lab, font=c.F_LAB, fill=col, anchor="lm")
        if cross > 0:
            bb = d.textbbox((60, y), lab, font=c.F_LAB, anchor="lm")
            x1 = bb[0] + (bb[2] - bb[0] + 10) * cross
            d.line([(bb[0] - 6, y), (x1, y)], fill=c.PINK, width=7)

    # street lamp, glow pulsing from frame 0
    dg = 0.6 + 0.4 * (0.5 + 0.5 * math.sin(t * 6)) if t < 1.4 else 1.0
    c.glow(img, (LAMP_X - 40, GROUND - 520), 190, c.GOLD, 0.5 * dg)
    c.glow(img, (LAMP_X - 60, GROUND - 40), 220, c.GOLD, 0.25 * dg)
    d = ImageDraw.Draw(img)
    d.rectangle((LAMP_X - 6, GROUND - 520, LAMP_X + 6, GROUND), fill=c.ROCK_EDGE)
    d.line([(LAMP_X, GROUND - 520), (LAMP_X - 60, GROUND - 545)], fill=c.ROCK_EDGE, width=10)
    lc = tuple(int(c.lerp(c.BG[k], (255, 220, 150)[k], dg)) for k in range(3))
    d.ellipse((LAMP_X - 92, GROUND - 545, LAMP_X - 32, GROUND - 505), fill=lc)

    # her walk: 0.0 -> 2.6, x 300 -> 640 ; he waits at 760, turns to face her at 2.2
    hp = c.ease(c.seg(f, 0.0, 2.6))
    hx = c.lerp(300, 640, hp)
    mx = 770 - 6 * math.sin(t * 2.2) * (1 - c.seg(f, 2.2, 2.6))
    reveal = c.seg(f, 2.6, 3.2)
    him_col = tuple(int(c.lerp(c.GHOST[i], c.WHITE[i], reveal)) for i in range(3))
    c.figure(d, mx, GROUND, 0, him_col, faceless=True, walking=False, scale=1.9)
    c.figure(d, hx, GROUND, t * 9, c.PINK, dress=True, walking=0 < hp < 1, scale=1.75)

    # heart at meet
    hr = c.seg(f, 2.7, 3.1)
    if hr > 0:
        mid = (hx + mx) / 2
        bob = math.sin(t * 3) * 6
        c.glow(img, (mid, GROUND - 420 + bob), 60, c.PINK, 0.5 * hr)
        d = ImageDraw.Draw(img)
        c.heart(d, mid, GROUND - 425 + bob, 34 * c.ease(hr) + 1, c.PINK)

    # text: line 1 from frame 0, payoff at 1.8 s
    c.text_c(d, 260, "HE WAITED.", c.F_TITLE, c.WHITE, 1.0)
    c.text_c(d, 360, "SHE FINALLY", c.F_Q, c.PINK, c.seg(f, 1.6, 2.0))
    c.text_c(d, 460, "LOOKED UP.", c.F_Q, c.PINK, c.seg(f, 1.8, 2.2))
    c.text_c(d, 1560, "you don't know his face yet...", c.F_SMALL, c.GHOST, c.seg(f, 4.2, 4.7))
    c.text_c(d, 1670, "comment FACE5", c.F_Q, c.GOLD, c.seg(f, 4.7, 5.2))
    return img.convert("RGB")


def main(out):
    tmp = tempfile.mkdtemp()
    for f in range(N):
        frame(f).save(os.path.join(tmp, f"{f:04d}.png"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i",
                    os.path.join(tmp, "%04d.png"), "-f", "lavfi", "-i",
                    "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-movflags", "+faststart", out], check=True)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
