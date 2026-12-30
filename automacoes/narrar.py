"""roteiro.md -> narração em blocos (com cache), tempos por palavra e legendas."""
import hashlib, json, re
import numpy as np, soundfile as sf
from comum import CFG, MODELOS, RAIZ, ler, gravar

TOK = re.compile(r"\{(\w+)\}|\[([^|\]]+)\|([^\]]+)\]|([^\s{\[]+)")
LIGA = set("a o as os e de da do das dos em no na um uma pra pro pela pelas pelo que se essa esse mesma mesmo farmácia mais só não por para ela são cada".split())


def analisar(md):
    """Devolve [{id, frases:[[{marca|tela,fala}]]}]."""
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    blocos = []
    for parte in re.split(r"^## bloco:\s*", md, flags=re.M)[1:]:
        ident, corpo = parte.split("\n", 1)
        itens = []
        for m in TOK.finditer(corpo):
            if m[1]: itens.append({"marca": m[1]})
            elif m[2]: itens.append({"tela": m[2], "fala": m[3]})
            elif itens and re.fullmatch(r"[.,;:!?…]+", m[4]) and "tela" in itens[-1]:
                itens[-1]["tela"] += m[4]; itens[-1]["fala"] += m[4]
            else: itens.append({"tela": m[4], "fala": m[4]})
        blocos.append({"id": ident.strip(), "itens": itens})
    return blocos


def pronuncia(t, dic):
    for k, v in dic.items():
        t = re.sub(rf"(?<!\w){re.escape(k)}(?!\w)", v, t, flags=re.I)
    return t


def frases(itens):
    atual, marcas = [], []
    for i in itens:
        if "marca" in i: marcas.append(i["marca"]); continue
        atual.append({**i, "marcas": marcas}); marcas = []
        if re.search(r"[.!?…]$", i["fala"]): yield atual; atual = []
    if atual: yield atual


def sintetizar(bloco, dic, pasta):
    """Sintetiza um bloco inteiro (prosódia contínua) e localiza cada palavra pelos fonemas."""
    v = CFG["voz"]
    fr = list(frases(bloco["itens"]))
    chave = hashlib.sha256(json.dumps([[(p["tela"], p["marcas"], pronuncia(p["fala"], dic)) for p in f] for f in fr] + [v]).encode()).hexdigest()[:16]
    wav, meta = pasta / f"{bloco['id']}.wav", pasta / f"{bloco['id']}.json"
    if wav.exists() and meta.exists() and ler(meta)["chave"] == chave:
        return sf.read(wav)[0], ler(meta)["palavras"], True
    from kokoro_onnx import Kokoro
    global _k
    if "_k" not in globals():
        _k = Kokoro(str(MODELOS / "kokoro/kokoro-v1.0.onnx"), str(MODELOS / "kokoro/voices-v1.0.bin"))
    audio, palavras, base = [], [], 0.0
    for n, f in enumerate(fr):
        texto = " ".join(pronuncia(p["fala"], dic) for p in f)
        fon = _k.tokenizer.phonemize(texto, "pt-br").strip()
        a, sr, ts = _k.create_timed(fon, v["voz"], v["velocidade"], "pt-br", is_phonemes=True,
                                    sentence_pause=0, clause_pause=v["pausa_virgula"])
        # grupos de fonemas separados por espaço -> palavras faladas
        grupos, g = [], []
        for t in ts:
            if t.phoneme.isspace():
                if g: grupos.append(g); g = []
            else: g.append(t)
        if g: grupos.append(g)
        faladas = [len(pronuncia(p["fala"], dic).split()) for p in f]
        exato = sum(faladas) == len(grupos)
        ini = grupos[0][0].start; fim = grupos[-1][-1].end
        pos, letras, tot = 0, 0, sum(len(p["fala"]) + 1 for p in f)
        for p, q in zip(f, faladas):
            if exato: i, e = grupos[pos][0].start, grupos[pos + q - 1][-1].end
            else:  # espeak juntou palavras: distribui pelo tamanho do texto
                i = ini + (fim - ini) * letras / tot; e = ini + (fim - ini) * (letras + len(p["fala"])) / tot
            palavras.append({"t": p["tela"], "ini": round(base + float(i), 3), "fim": round(base + float(e), 3), "marcas": p["marcas"], "frase": n})
            pos += q; letras += len(p["fala"]) + 1
        pausa = np.zeros(int(sr * v["pausa_frase"])) if n < len(fr) - 1 else np.zeros(0)
        audio += [a, pausa]; base += (len(a) + len(pausa)) / sr
    a = np.concatenate(audio)
    sf.write(wav, a, 24000); gravar(meta, {"chave": chave, "palavras": palavras})
    return a, palavras, False


def legendar(palavras, maxc):
    """Quebra cada frase em legendas equilibradas (programação dinâmica), preferindo pontuação."""
    grupos, g = [], []
    for p in palavras:
        if g and p["bloco"] != g[-1]["bloco"]: grupos.append(g); g = []
        g.append(p)
        if re.search(r"[.!?…]$", p["t"]): grupos.append(g); g = []
    if g: grupos.append(g)
    saida = []
    for g in grupos:
        n = len(g); custo = [0] + [1e9] * n; de = [0] * (n + 1)
        alvo = len(" ".join(p["t"] for p in g)); alvo /= max(1, -(-alvo // maxc))
        for f in range(1, n + 1):
            for i in range(f):
                txt = " ".join(p["t"] for p in g[i:f])
                if len(txt) > maxc and f - i > 1: continue
                c = custo[i] + ((len(txt) - alvo) / 10) ** 2 + (0 if g[f - 1]["t"][-1] in ",.;:!?" else 1.5)
                if f < n and g[f - 1]["t"].lower() in LIGA: c += 3
                if c < custo[f]: custo[f], de[f] = c, i
        cortes, f = [], n
        while f: cortes.append((de[f], f)); f = de[f]
        for i, f in reversed(cortes):
            saida.append({"txt": " ".join(p["t"] for p in g[i:f]), "ini": g[i]["ini"], "fim": g[f - 1]["fim"]})
    for a, b in zip(saida, saida[1:]):
        a["fim"] = round(min(b["ini"], a["fim"] + .35), 3)
    saida[-1]["fim"] = round(saida[-1]["fim"] + .4, 3)
    return saida


def srt(leg):
    f = lambda s: f"{int(s//3600):02}:{int(s%3600//60):02}:{int(s%60):02},{int(round(s%1*1000))%1000:03}"
    return "\n".join(f"{i}\n{f(l['ini'])} --> {f(l['fim'])}\n{l['txt']}\n" for i, l in enumerate(leg, 1))


def principal(ep, inicio=0.3, cauda=1.7):
    dic = ler(RAIZ / "configuracoes/pronuncias.json")
    pasta = ep / "narracao/blocos"; pasta.mkdir(parents=True, exist_ok=True)
    sr, partes, t = 24000, [np.zeros(int(24000 * inicio))], inicio
    out = {"blocos": {}, "marcas": {}, "palavras": []}
    for b in analisar((ep / "roteiro.md").read_text("utf-8")):
        a, pal, cache = sintetizar(b, dic, pasta)
        print(f"  {b['id']:<12}{len(a)/sr:6.2f}s {'(cache)' if cache else ''}")
        for p in pal:
            q = {"t": p["t"], "ini": round(p["ini"] + t, 3), "fim": round(p["fim"] + t, 3), "bloco": b["id"]}
            for m in p["marcas"]: out["marcas"][m] = q["ini"]
            out["palavras"].append(q)
        out["blocos"][b["id"]] = [round(t, 3), round(t + len(a) / sr, 3)]
        pausa = np.zeros(int(sr * CFG["voz"]["pausa_bloco"]))
        partes += [a, pausa]; t += (len(a) + len(pausa)) / sr
    partes.append(np.zeros(int(sr * cauda)))
    voz = np.concatenate(partes)
    out["duracao"] = round(int(len(voz) / sr * 30) / 30, 3)
    out["legendas"] = legendar(out["palavras"], 28 if (ep / ".vertical").exists() else 46)
    sf.write(ep / "narracao/narracao.wav", voz, sr)
    gravar(ep / "narracao/tempos.json", out)
    (ep / "legendas/legendas.srt").write_text(srt(out["legendas"]), "utf-8")
    print(f"  duração total {out['duracao']}s, {len(out['palavras'])} palavras, {len(out['legendas'])} legendas")
    return out
