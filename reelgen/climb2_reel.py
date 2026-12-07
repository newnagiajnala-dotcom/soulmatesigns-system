"""Minimal night-scene story animation (original soulmate concept).
She climbs a slope of life stages, a faceless 'him' climbs the opposite slope,
a bridge appears at the top, they meet. v2: hook visible from frame 0, 14 s, bigger figures. Usage: python3 climb2_reel.py out.mp4
"""
import math, os, random, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS, DUR = 1080, 1920, 30, 14
N = FPS * DUR
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
F_TITLE = ImageFont.truetype(MONO_B, 78)
F_LAB = ImageFont.truetype(MONO_B, 44)
F_HEAD = ImageFont.truetype(MONO_B, 50)
F_SMALL = ImageFont.truetype(MONO, 42)
F_Q = ImageFont.truetype(MONO_B, 72)

BG = (11, 13, 22)
ROCK = (30, 34, 48)
ROCK_EDGE = (62, 68, 92)
GOLD = (232, 176, 84)
DIM = (104, 110, 132)
PINK = (236, 92, 128)
WHITE = (236, 236, 240)
GHOST = (150, 156, 176)

GROUND = 1600
TOP = 860
L0, L1 = (330, GROUND), (480, TOP)        # her slope (bottom -> top)
R0, R1 = (750, GROUND), (600, TOP)      # his slope
LABELS = ["HEARTBREAK", "WRONG ONE", "ALONE", "HEALING", "READY"]
LAB_T = [0.14, 0.32, 0.50, 0.68, 0.86]

random.seed(7)
STARS = [(random.randint(0, W), random.randint(0, 1300), random.random() * 6.28,
          random.choice([2, 2, 3])) for _ in range(140)]


def lerp(a, b, t):
    return a + (b - a) * t


def pt(p0, p1, t):
    return (lerp(p0[0], p1[0], t), lerp(p0[1], p1[1], t))


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def seg(f, a, b):
    """progress 0..1 of frame f between seconds a and b"""
    return max(0.0, min(1.0, (f / FPS - a) / (b - a)))


def glow(img, xy, r, color, strength=0.55):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x, y = xy
    d.ellipse((x - r, y - r, x + r, y + r), fill=color + (int(255 * strength),))
    layer = layer.filter(ImageFilter.GaussianBlur(r * 0.6))
    img.alpha_composite(layer)


def figure(d, x, y, phase, color, dress=False, faceless=False, walking=True, scale=1.0, lean=0.0):
    """stick figure with feet at (x,y)"""
    s = scale
    hip = (x + lean * 6, y - 62 * s)
    neck = (x + lean * 14, y - 118 * s)
    head = (neck[0] + lean * 4, neck[1] - 24 * s)
    sw = math.sin(phase) if walking else 0.0
    lw = int(7 * s)
    # legs
    for k in (1, -1):
        fx = hip[0] + k * (sw * 22 + 8) * s
        knee = (lerp(hip[0], fx, 0.5) + 6 * s, y - 32 * s - abs(sw) * 4)
        d.line([hip, knee, (fx, y)], fill=color, width=lw, joint="curve")
    # body
    d.line([hip, neck], fill=color, width=lw)
    if dress:
        d.polygon([(neck[0], neck[1] + 10), (hip[0] - 30 * s, y - 34 * s),
                   (hip[0] + 30 * s, y - 34 * s)], fill=color)
    # arms
    for k in (1, -1):
        hx = neck[0] - k * (sw * 20 + 16) * s
        d.line([(neck[0], neck[1] + 8), (hx, neck[1] + 52 * s)], fill=color, width=int(6 * s))
    r = 21 * s
    d.ellipse((head[0] - r, head[1] - r, head[0] + r, head[1] + r), fill=color)
    if faceless:
        d.text((head[0], head[1] + 2), "?", font=F_HEAD, fill=BG, anchor="mm")


def text_c(d, y, s, font, fill, alpha=1.0):
    if alpha <= 0:
        return
    c = tuple(int(lerp(BG[i], fill[i], alpha)) for i in range(3))
    d.text((W // 2, y), s, font=font, fill=c, anchor="mm")


def heart(d, cx, cy, r, color):
    d.ellipse((cx - r, cy - r, cx, cy), fill=color)
    d.ellipse((cx, cy - r, cx + r, cy), fill=color)
    d.polygon([(cx - r + 2, cy - r / 2 + 6), (cx + r - 2, cy - r / 2 + 6), (cx, cy + r)], fill=color)


def frame(f):
    t = f / FPS
    img = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(img)
    # stars
    for (sx, sy, ph, r) in STARS:
        a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 2 + ph))
        c = tuple(int(lerp(BG[i], 210, a * 0.8)) for i in range(3))
        d.ellipse((sx - r / 2, sy - r / 2, sx + r / 2, sy + r / 2), fill=c)
    # moon
    glow(img, (900, 110), 60, (255, 236, 190), 0.35)
    d = ImageDraw.Draw(img)
    d.ellipse((865, 75, 935, 145), fill=(246, 236, 210))
    d.ellipse((884, 64, 954, 134), fill=BG)

    # mountains
    d.polygon([L0, L1, (L1[0], GROUND)], fill=ROCK)
    d.polygon([R0, R1, (R1[0], GROUND)], fill=ROCK)
    d.line([L0, L1], fill=ROCK_EDGE, width=4)
    d.line([R0, R1], fill=ROCK_EDGE, width=4)
    # gap darkness
    d.rectangle((L1[0], TOP + 4, R1[0], GROUND), fill=(6, 7, 12))
    d.rectangle((0, GROUND, W, H), fill=(18, 20, 31))
    d.line([(0, GROUND), (W, GROUND)], fill=ROCK_EDGE, width=3)

    # her progress along slope: 2.2s -> 13s
    hp = ease(seg(f, 0.3, 7.6))
    # him: starts a bit later, catches up
    mp = ease(seg(f, 0.6, 7.7))

    # labels
    for lab, lt in zip(LABELS, LAB_T):
        x, y = pt(L0, L1, lt)
        lit = hp >= lt - 0.01
        col = GOLD if lit else DIM
        d.text((x - 26, y - 6), lab, font=F_LAB, fill=col, anchor="rm")
        if lit:
            glow(img, (x + 6, y - 4), 22, GOLD, 0.45)
            d = ImageDraw.Draw(img)
        d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=col)

    # bridge: 13.2 -> 15.0
    bp = seg(f, 7.7, 8.5)
    planks = 6
    pw = (R1[0] - L1[0]) / planks
    for i in range(planks):
        a = max(0.0, min(1.0, bp * planks - i))
        if a <= 0:
            continue
        x0 = L1[0] + i * pw + 3
        c = tuple(int(lerp(BG[k], GOLD[k], a)) for k in range(3))
        d.rectangle((x0, TOP - 2, x0 + pw - 6, TOP + 18), fill=c)
    if bp > 0:
        glow(img, ((L1[0] + R1[0]) / 2, TOP + 6), 60, GOLD, 0.25 * bp)
        d = ImageDraw.Draw(img)

    # meeting walk 15.2 -> 16.6
    wp = ease(seg(f, 8.5, 9.5))
    mid = (L1[0] + R1[0]) / 2
    if wp > 0:
        hx, hy = lerp(L1[0], mid - 48, wp), TOP - 2
        mx, my = lerp(R1[0], mid + 48, wp), TOP - 2
        walking_h = walking_m = 0 < wp < 1
    else:
        hx, hy = pt(L0, L1, hp)
        mx, my = pt(R0, R1, mp)
        walking_h = 0 < hp < 1
        walking_m = 0 < mp < 1
    reveal = seg(f, 9.5, 10.3)
    him_col = tuple(int(lerp(GHOST[i], WHITE[i], reveal)) for i in range(3))
    figure(d, mx, my, -t * 9, him_col, faceless=True, walking=walking_m, scale=1.75)
    figure(d, hx, hy, t * 9, PINK, dress=True, walking=walking_h, scale=1.6)

    # heart after meet
    hr = seg(f, 9.6, 10.1)
    if hr > 0:
        bob = math.sin(t * 3) * 6
        glow(img, (mid, TOP - 390 + bob), 60, PINK, 0.5 * hr)
        d = ImageDraw.Draw(img)
        heart(d, mid, TOP - 395 + bob, 34 * ease(hr) + 1, PINK)

    # text
    a1 = 1 - seg(f, 7.4, 7.8)
    text_c(d, 250, "EVERY HEARTBREAK", F_TITLE, WHITE, a1)
    text_c(d, 345, "WAS A STEP UP.", F_TITLE, PINK, a1)
    a2 = seg(f, 7.8, 8.3)
    text_c(d, 250, "HE WAS CLIMBING", F_TITLE, WHITE, a2)
    text_c(d, 345, "TOWARD YOU TOO.", F_TITLE, PINK, a2)
    a3 = seg(f, 10.4, 10.9)
    text_c(d, 1710, "you don't know his face yet...", F_SMALL, GHOST, a3)
    text_c(d, 1815, "comment FACE", F_Q, GOLD, seg(f, 10.9, 11.4))
    d.text((W // 2, GROUND + 40), "SOULMATE SIGNS", font=ImageFont.truetype(MONO, 24),
           fill=(70, 74, 96), anchor="mm")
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
