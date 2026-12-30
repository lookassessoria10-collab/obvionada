"""Efeitos sonoros 100% sintetizados (sem amostras de terceiros) e mixagem com a narração."""
import json
import numpy as np, scipy.signal as ss, soundfile as sf
from comum import CFG, ler, rodar

SR = 48000
rng = np.random.default_rng(7)


def _t(d): return np.arange(int(SR * d)) / SR
def _filtra(x, lo, hi):
    return ss.sosfilt(ss.butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)


def interruptor():
    t = _t(.5); clique = _filtra(rng.normal(size=t.size), 1800, 7000) * np.exp(-t * 160)
    zumbido = (np.sign(np.sin(2 * np.pi * 120 * t)) * .06 + np.sin(2 * np.pi * 240 * t) * .08) * np.exp(-t * 7)
    return clique * .9 + zumbido
def porta():
    t = _t(.95); env = np.sin(np.pi * np.clip(t / .9, 0, 1)) ** .6
    pulsos = np.zeros(t.size)
    for k in np.arange(.02, .86, .034): i = int(k * SR); pulsos[i:i + 900] += rng.normal(size=900) * np.exp(-np.arange(900) / 160)
    return (_filtra(pulsos, 500, 4200) + _filtra(rng.normal(size=t.size), 200, 900) * .12) * env
def baque():
    t = _t(.45); return np.sin(2 * np.pi * (62 * t + 9 * (1 - np.exp(-t * 26)))) * np.exp(-t * 11) + _filtra(rng.normal(size=t.size), 150, 1200) * np.exp(-t * 70) * .5
def sopro():
    t = _t(.7); x = rng.normal(size=t.size); a = _filtra(x, 250, 900); b = _filtra(x, 900, 3000); k = np.sin(np.pi * t / .7) ** 2
    return (a * (1 - t / .7) + b * (t / .7)) * k * .8
def tique():
    t = _t(.09); return (np.sin(2 * np.pi * 1250 * t) * .5 + np.sin(2 * np.pi * 2480 * t) * .2) * np.exp(-t * 75)
def quebra():
    t = _t(.9); return _filtra(rng.normal(size=t.size), 700, 6500) * np.exp(-t * 8) * (rng.random(t.size) > .4) + np.pad(baque(), (0, t.size - int(SR * .45))) * .9
def rajada(): # chuva de tiques para contagens
    x = np.zeros(int(SR * 1.7)); q = tique()
    for k in np.linspace(0, 1.55, 30) ** 1.0: i = int(k * SR); x[i:i + q.size] += q * rng.uniform(.4, .9)
    return x
def desliga():
    t = _t(.35); return _filtra(rng.normal(size=t.size), 900, 4000) * np.exp(-t * 120) + np.sin(2 * np.pi * (180 * t - 160 * t * t)) * np.exp(-t * 14) * .5

SONS = {f.__name__: f for f in (interruptor, porta, baque, sopro, tique, quebra, rajada, desliga)}


def ambiente(n):
    """Leito urbano quase inaudível, só para o silêncio não soar digital."""
    x = _filtra(rng.normal(size=n), 70, 420); lfo = 1 + .35 * np.sin(2 * np.pi * np.arange(n) / SR / 9)
    return x / np.abs(x).max() * lfo


def mixar(ep, tempos):
    voz, sr = sf.read(ep / "narracao/narracao.wav"); voz = ss.resample_poly(voz, SR, sr)
    n = int(tempos["duracao"] * SR); voz = np.pad(voz, (0, max(0, n - len(voz))))[:n]
    # voz: corta grave inútil, leve presença e compressão suave
    voz = ss.sosfilt(ss.butter(2, 75, "highpass", fs=SR, output="sos"), voz); voz = voz + .12 * _filtra(voz, 2500, 6000)
    env = np.sqrt(ss.sosfiltfilt(ss.butter(1, 12, fs=SR, output="sos"), voz ** 2).clip(1e-9)); lim = .09
    voz = voz * np.where(env > lim, (env / lim) ** -.35, 1); voz /= np.abs(voz).max() / .8
    fx = np.zeros((n, 2))
    if CFG["audio"]["efeitos"]:
        amb = ambiente(n) * .010; fx += np.stack([amb, np.roll(amb, 700)], 1); inst = {**tempos["marcas"], **{k: v[0] for k, v in tempos["blocos"].items()}, **{k + "_fim": v[1] for k, v in tempos["blocos"].items()}, "FIM": tempos["duracao"]}
        for s in ler(ep / "sons.json"):
            x = SONS[s["som"]](); x = x / np.abs(x).max() * 10 ** (s.get("db", -16) / 20); i = int((inst[s["em"]] + s.get("dt", 0)) * SR); p = s.get("pan", 0)
            if i < 0: x = x[-i:]; i = 0
            x = x[:n - i]; fx[i:i + len(x), 0] += x * (1 - max(0, p)); fx[i:i + len(x), 1] += x * (1 + min(0, p))
    bruto = ep / "narracao/_bruto.wav"; sf.write(bruto, np.clip(voz[:, None] + fx, -1, 1), SR)
    # loudnorm em duas passagens (medição + correção linear)
    alvo = f"I={CFG['audio']['lufs']}:TP={CFG['audio']['pico_dbtp']}:LRA=11"
    r = rodar(["ffmpeg", "-hide_banner", "-i", bruto, "-af", f"loudnorm={alvo}:print_format=json", "-f", "null", "-"]).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    f = f"loudnorm={alvo}:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}"
    rodar(["ffmpeg", "-y", "-hide_banner", "-i", bruto, "-af", f, "-ar", SR, ep / "narracao/mix.wav"]); bruto.unlink()
