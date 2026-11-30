"""Три альтернативных саундтрека к ui-reel.html (15 с, монтаж тот же): cine / tech / soft.
python3 music_ui_alt.py → music_ui_cine.wav, music_ui_tech.wav, music_ui_soft.wav
"""
import numpy as np, wave, os
from music import SR, tt, flt, hz, kick, hat, whoosh, impact, chime, reverb

DUR = 15.0; N = int(SR * DUR)
CUTS = [3.0, 4.0, 5.0, 6.5, 7.5, 8.5]
def buf(): return np.zeros(N)
def add(dst, x, at, g=1.0):
    i = int(at * SR)
    if i >= N or i < 0: return
    x = x[: N - i]; dst[i:i + len(x)] += x * g
def env(d, a=.005, r=None):
    t = tt(d); e = np.minimum(1, t / a)
    if r: e *= np.clip((d - t) / r, 0, 1)
    return t, e
def sine(f, d): return np.sin(2 * np.pi * f * tt(d))
def piano(n, d=2.0, v=1.0):          # аддитивное «фортепиано»
    t, e = env(d, .004); f = hz(n); x = np.zeros_like(t)
    for k, a in enumerate([1, .5, .32, .18, .1, .06]):
        x += a * np.sin(2 * np.pi * f * (k + 1) * t * (1 + .0004 * k * k)) * np.exp(-t * (1.6 + k * .9))
    return x * e * v * .5
def bell(n, d=1.6):                  # стеклянный колокольчик
    t, e = env(d, .002); f = hz(n)
    x = np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 3) + .25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 6)
    return x * np.exp(-t * 2.4) * e * .4
def warmpad(notes, d, bright=1200):  # мягкий фон: расстроенные пилы через НЧ-фильтр
    t, e = env(d, .6, .8); x = np.zeros_like(t)
    for n in notes:
        for dt in (-.08, 0, .07):
            ph = 2 * np.pi * hz(n + dt) * t; x += (2 * ((ph / (2 * np.pi)) % 1) - 1) * .12
    return flt(x * e, bright)
def subboom(d=1.6, f0=48):
    t = tt(d); f = f0 * (1 + 1.5 * np.exp(-t * 18)); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 2.0)
def pulse(f=41, d=.45):              # «сердцебиение»
    t = tt(d); return np.sin(2 * np.pi * f * t) * np.exp(-t * 9) * np.minimum(1, t / .004)
def riser(d):
    t = tt(d); f = 160 + 1600 * (t / d) ** 2; ph = 2 * np.pi * np.cumsum(f) / SR
    nz = np.random.default_rng(5).standard_normal(len(t))
    return (np.sin(ph) * .35 + flt(nz, 2500, 'high') * .5) * (t / d) ** 2.2
def shaker(d=.09):
    t = tt(d); nz = np.random.default_rng(int(d * 1e4)).standard_normal(len(t))
    return flt(nz, 6000, 'high') * np.exp(-t * 60) * np.minimum(1, t / .008)
def softkick():
    t = tt(.35); f = 52 + 70 * np.exp(-t * 30); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 9)
def snapclick():
    t = tt(.05); return np.random.default_rng(1).standard_normal(len(t)) * np.exp(-t * 120) * .5
def master(mix, name, fade_in=.15):
    tA = np.arange(N) / SR
    mix = mix * np.clip(tA / fade_in, 0, 1) * np.clip((DUR - tA) / .7, 0, 1)
    mix = np.tanh(mix * 1.3); mix = flt(mix, 28, 'high'); mix /= np.abs(mix).max() / .89
    st = np.stack([mix, np.roll(mix, int(.0009 * SR))], 1)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), name)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
    print(out)
def logo_and_flare(fx, keys, notes_flare, notes_logo, keyfn):
    add(fx, riser(.9), 9.5, .5); add(fx, subboom(2.0, 44), 10.4, .9); add(fx, chime(notes_flare), 10.45, .22)
    add(fx, whoosh(.7), 12.5, .4); add(fx, subboom(1.8, 50), 13.25, .7)
    for i, n in enumerate(notes_logo): add(keys, keyfn(n), 13.25 + i * .09, .5)

# ---------- 1. Кино: пульс, тёмный фон, удары на склейках ----------
fx, pad, low, keys = buf(), buf(), buf(), buf()
CH = [[45, 52, 57, 60], [41, 48, 53, 57], [48, 55, 60, 64], [43, 50, 55, 59]]   # Am F C G, по 2 с
for i, c in enumerate(CH * 2):
    t0 = i * 2.0
    if t0 < 9.5 or t0 >= 10.4: add(pad, warmpad(c, 2.4, 700), t0, .55)
for b in range(int(DUR / .5)):
    t = b * .5
    if 9.5 <= t < 10.4: continue
    if b % 2 == 0: add(low, pulse(41), t, .9)
    if t >= 1.0 and b % 2 == 0: add(low, pulse(41), t + .25, .45)
for at in (0.35, 0.75, 1.35, 1.67, 1.99, 2.31): add(fx, snapclick(), at, .6)
for at in CUTS: add(fx, whoosh(.3), at - .28, .45); add(fx, subboom(1.0, 55), at, .55); add(fx, impact()[:int(SR * .4)], at, .25)
for i, n in enumerate([69, 72, 76, 79, 81, 84, 88]): add(keys, piano(n, 1.2, .7), 8.5 + i * .08, .5)
logo_and_flare(fx, keys, [69, 76, 81, 88], [57, 64, 69, 72, 76], lambda n: piano(n, 2.4))
master(reverb(pad, .35) + low + reverb(fx, .25) + reverb(keys, .4), 'music_ui_cine.wav')

# ---------- 2. Тех-пульс: стеклянное арпеджио, мягкая ровная бочка ----------
fx, arp, low, keys, dr = buf(), buf(), buf(), buf(), buf()
CH2 = [[54, 57, 61, 66], [50, 54, 57, 62], [57, 61, 64, 69], [52, 56, 59, 64]]  # F#m D A E
for s in range(int(DUR / .125)):
    t = s * .125
    if 9.5 <= t < 10.4 or t >= 14.3: continue
    c = CH2[int(t // 2) % 4]; n = c[[0, 1, 2, 3, 2, 1, 3, 2][s % 8]] + 12
    add(arp, bell(n, .5), t, .32 if t >= 1 else .18)
for b in range(int(DUR / .5)):
    t = b * .5
    if t < 1.0 or 9.5 <= t < 10.4 or t >= 14.3: continue
    add(dr, softkick(), t, .8); add(dr, hat(), t + .25, .12)
for i in range(8):
    t0 = i * 2.0
    if t0 < 9.5 or t0 >= 10.4: add(low, flt(sine(hz(CH2[i % 4][0] - 12), 2.0) * np.exp(-tt(2.0) * .6), 300), t0, .5)
for at in (0.35, 0.75, 1.35, 1.67, 1.99, 2.31): add(fx, snapclick(), at, .5)
for at in CUTS: add(fx, whoosh(.25), at - .22, .35); add(fx, bell(85, .6), at, .3)
logo_and_flare(fx, keys, [66, 73, 78, 85], [66, 73, 78, 81, 85], lambda n: bell(n, 2.2))
master(reverb(arp, .35) + low + dr + reverb(fx, .25) + reverb(keys, .45), 'music_ui_tech.wav')

# ---------- 3. Мягкий: фортепиано, тёплый фон, шейкер ----------
fx, pno, pad, perc, keys = buf(), buf(), buf(), buf(), buf()
CH3 = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 55, 60, 64], [55, 59, 62, 67]]  # Am7 Fmaj7 C G
for i in range(8):
    t0 = i * 2.0; c = CH3[i % 4]
    if 9.5 <= t0 < 10.4: continue
    add(pad, warmpad(c, 2.4, 900), t0, .35)
    for k, n in enumerate(c): add(pno, piano(n, 2.0, .8), t0 + k * .03, .5)
    for k, n in enumerate([c[2] + 12, c[1] + 12, c[3] + 12]): add(pno, piano(n, .9, .5), t0 + 1.0 + k * .25, .35)
for s in range(int(DUR / .25)):
    t = s * .25
    if t < 1.0 or 9.5 <= t < 10.4 or t >= 14.3: continue
    add(perc, shaker(), t, .22 if s % 2 else .12)
    if s % 4 == 0: add(perc, softkick(), t, .45)
for at in (0.35, 0.75, 1.35, 1.67, 1.99, 2.31): add(fx, snapclick(), at, .35)
for at in CUTS: add(fx, whoosh(.3), at - .26, .25)
logo_and_flare(fx, keys, [69, 76, 81, 84], [57, 64, 69, 72, 76, 81], lambda n: piano(n, 2.6))
master(reverb(pno, .4) + reverb(pad, .3) + perc + reverb(fx, .25) + reverb(keys, .45), 'music_ui_soft.wav')
