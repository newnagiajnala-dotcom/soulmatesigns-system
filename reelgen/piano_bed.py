"""Original soft piano bed (synthesized, no samples). Usage: python3 piano_bed.py out.wav seconds"""
import sys, wave, numpy as np
SR = 44100
def note_hz(n): return 440.0 * 2 ** ((n - 69) / 12)
def tone(midi, dur, vel):
    t = np.arange(int(SR * dur)) / SR
    f = note_hz(midi)
    env = np.exp(-t * (2.2 + midi / 60)) * (1 - np.exp(-t * 300))
    w = sum(a * np.sin(2 * np.pi * f * k * t + k) for k, a in ((1, 1), (2, .45), (3, .18), (4, .08), (5, .04)))
    return vel * w * env
def render(sec, out):
    total = np.zeros(int(SR * (sec + 3)))
    beat = 60 / 72  # 72 bpm
    # Am - F - C - G, arpeggio in eighths, one bar each
    chords = [(57, [69, 72, 76]), (53, [65, 69, 72]), (48, [64, 67, 72]), (55, [67, 71, 74])]
    melody = [76, 74, 72, 71, 72, 69, 67, 69]  # half-bar notes over the progression
    bar = 4 * beat
    n_bars = int(np.ceil(sec / bar))
    for b in range(n_bars):
        root, ch = chords[b % 4]
        t0 = b * bar
        def add(m, at, d, v):
            i = int(at * SR); s = tone(m, d, v); total[i:i + len(s)] += s[:len(total) - i]
        add(root - 12, t0, bar * 1.2, .35)
        add(root, t0, bar * 1.2, .25)
        pat = [ch[0], ch[1], ch[2], ch[1]] * 2
        for k, m in enumerate(pat):
            add(m, t0 + k * beat / 2, beat * 1.6, .12)
        if b >= 1:
            add(melody[(2 * b) % 8] + 12, t0, bar * .6, .16)
            add(melody[(2 * b + 1) % 8] + 12, t0 + bar / 2, bar * .6, .14)
    # simple reverb: a few feedback delays
    y = total.copy()
    for dly, g in ((0.031, .35), (0.047, .3), (0.071, .25), (0.113, .2)):
        d = int(dly * SR)
        for _ in range(3):
            y[d:] += g * y[:-d] * .5
    y = y[: int(SR * sec)]
    fade = int(SR * 1.5); y[-fade:] *= np.linspace(1, 0, fade)
    y[: int(SR * .05)] *= np.linspace(0, 1, int(SR * .05))
    y = y / np.max(np.abs(y)) * 0.8
    pcm = (np.stack([y, y], 1) * 32767).astype(np.int16)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
if __name__ == '__main__':
    render(float(sys.argv[2]), sys.argv[1])
