"""Controle de qualidade do MP4 final: técnico, imagem, texto na tela, áudio, sincronia e pendências editoriais."""
import difflib, json, re, shutil, subprocess, tempfile, unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, scipy.signal as ss, soundfile as sf
from comum import CFG, MODELOS, RAIZ, ler, gravar, rodar

norm = lambda s: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", re.sub(r"(?<=\d)\.(?=\d)", "", s.lower())).encode("ascii", "ignore").decode()).split()


def transcritor():
    """faster-whisper se o modelo estiver disponível; senão Whisper small via sherpa-onnx."""
    fw = MODELOS / "whisper/faster-whisper"
    if (fw / "model.bin").exists():
        from faster_whisper import WhisperModel
        m = WhisperModel(str(fw), compute_type="int8"); return "faster-whisper", lambda a: " ".join(s.text for s in m.transcribe(a.astype("float32"), language="pt")[0])
    import sherpa_onnx
    d = str(MODELOS / "whisper/sherpa-onnx-whisper-small/small-"); r = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + "encoder.int8.onnx", decoder=d + "decoder.int8.onnx", tokens=d + "tokens.txt", language="pt", num_threads=4)
    def f(a): s = r.create_stream(); s.accept_waveform(16000, a.astype("float32")); r.decode_stream(s); return s.result.text
    return "whisper-small (sherpa-onnx)", f


def textos(ep, tempos, passo):
    """Amostra o filme e procura textos cortados ou sobrepostos."""
    ts = [round(x, 2) for x in np.arange(.5, tempos["duracao"], passo)]; tmp = Path(tempfile.mkdtemp())
    def roda(k): rodar(["node", RAIZ / "automacoes/quadros.mjs", ep / "composicao", tmp / str(k), ",".join(map(str, ts[k::3])), "0.12"]); return ler(tmp / str(k) / "quadros.json")
    with ThreadPoolExecutor(3) as ex: res = list(ex.map(roda, range(3)))
    shutil.rmtree(tmp); prob, erros = [], [e for r in res for e in r["erros"]]
    for q in sorted((q for r in res for q in r["quadros"]), key=lambda q: q["t"]):
        cx = q["caixas"]
        for c in cx:
            if c["x"] < q["L"] * .02 or c["y"] < q["A"] * .015 or c["x"] + c["w"] > q["L"] * .98 or c["y"] + c["h"] > q["A"] * .985: prob.append(f"{q['t']}s: '{c['s']}' fora da área segura")
        for i, a in enumerate(cx):
            for b in cx[i + 1:]:
                if min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"]) > 4 and min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"]) > 6: prob.append(f"{q['t']}s: '{a['s']}' sobre '{b['s']}'")
        if q["desvio"] < 6: prob.append(f"{q['t']}s: quadro quase uniforme (desvio {q['desvio']:.1f})")
    return len(ts), prob, erros


def revisar(ep, passo=1.0):
    mp4 = ep / "saida" / f"{ep.name}.mp4"; t = ler(ep / "narracao/tempos.json"); L, A = CFG["video"]["short" if (ep / ".vertical").exists() else "longo"]
    linhas, falhas = [], 0
    def item(nome, ok, det):
        nonlocal falhas; falhas += not ok; linhas.append(f"| {'✅' if ok else '❌'} | {nome} | {det} |"); print(("  ok   " if ok else "  FALHA ") + f"{nome}: {det}")
    i = json.loads(rodar(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", mp4]).stdout); v = next(s for s in i["streams"] if s["codec_type"] == "video"); a = next((s for s in i["streams"] if s["codec_type"] == "audio"), None)
    item("Vídeo", (v["codec_name"], v["width"], v["height"], v["r_frame_rate"], v["pix_fmt"]) == ("h264", L, A, "30/1", "yuv420p"), f"{v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} {v['pix_fmt']}, {int(i['format']['bit_rate'])/1e6:.1f} Mb/s, {int(i['format']['size'])/1e6:.1f} MB")
    item("Áudio", bool(a) and a["codec_name"] == "aac", f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']} canais" if a else "AUSENTE")
    d = float(i["format"]["duration"]); item("Duração", abs(d - t["duracao"]) < .15 and abs(float(v["duration"]) - float(a["duration"])) < .15, f"{d:.2f}s (previsto {t['duracao']}s), vídeo e áudio com diferença de {abs(float(v['duration'])-float(a['duration'])):.2f}s")
    r = rodar(["ffmpeg", "-hide_banner", "-i", mp4, "-vf", "blackdetect=d=0.15:pix_th=0.06,freezedetect=n=0.0008:d=1.5", "-af", "silencedetect=n=-50dB:d=1.5,ebur128=peak=true", "-f", "null", "-"]).stderr
    n = re.findall(r"black_start:([\d.]+)", r); item("Telas pretas", not n, f"{len(n)} {n}"); n = re.findall(r"freeze_start: ([\d.]+)", r); item("Imagem congelada", not n, f"{len(n)} {n}"); n = re.findall(r"silence_start: ([\d.]+)", r); item("Silêncios > 1,5 s", not n, f"{len(n)} {n}")
    lu = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]); pk = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]); item("Volume", abs(lu - CFG["audio"]["lufs"]) < 1.2 and pk < -.5, f"{lu} LUFS, pico real {pk} dBTP")
    q, prob, erros = textos(ep, t, passo); item("Textos na tela", not prob, f"{q} instantes verificados; " + ("; ".join(prob[:8]) or "sem corte ou sobreposição")); item("Erros de execução", not erros, "; ".join(erros[:3]) or "nenhum")
    # sincronia: cada bloco é recortado do MP4 final pelo tempo previsto e transcrito
    tmp = Path(tempfile.mkdtemp()) / "a.wav"; rodar(["ffmpeg", "-y", "-i", mp4, "-ac", "1", "-ar", "16000", tmp]); au, _ = sf.read(tmp); nome, f = transcritor(); notas = {}
    for b, (x, y) in t["blocos"].items():
        dito = ""; pal = [p for p in t["palavras"] if p["bloco"] == b]; ini = x
        while ini < y - .3:  # janelas de até 28 s (limite do Whisper)
            fim = min(y, ini + 28); dito += " " + f(au[int(max(0, ini - .1) * 16000):int((fim + .15) * 16000)]); ini = fim
        notas[b] = round(difflib.SequenceMatcher(None, norm(" ".join(p["t"] for p in pal)), norm(dito)).ratio(), 2)
    item("Fala x roteiro x tempo", min(notas.values()) > .75, f"{nome}, semelhança por bloco: {notas}")
    leg = t["legendas"]; vel = max(len(l["txt"]) / (l["fim"] - l["ini"]) for l in leg if len(l["txt"]) > 12); item("Legendas", all(a["fim"] <= b["ini"] + .001 for a, b in zip(leg, leg[1:])) and vel < 27, f"{len(leg)} blocos, sem sobreposição; mais rápida {vel:.0f} caracteres/s")
    item("Registro de fontes", (ep / "fontes.md").exists(), "fontes.md"); item("Licenças", (ep / "licencas.md").exists(), "licencas.md"); th = list((ep / "thumbnails").glob("thumb-*.jpg")); item("Miniaturas", len(th) >= 3 or (ep / ".vertical").exists(), f"{len(th)} arquivos"); item("Metadados", (ep / "publicacao.json").exists(), "publicacao.json")
    rev = ep / "revisao"; rev.mkdir(exist_ok=True); n = 24; rodar(["ffmpeg", "-y", "-i", mp4, "-vf", f"fps={n/d},scale={'270:-2' if L < A else '480:-2'},tile={'8x3' if L < A else '4x6'}", "-frames:v", "1", rev / "folha-de-contato.jpg"])
    rj = ep / "saida/render.json"; extra = f"\nRenderização: {ler(rj)['segundos_render']} s. Custo de APIs: R$ 0,00.\n" if rj.exists() else ""
    (rev / "relatorio-tecnico.md").write_text(f"# Relatório técnico: {ep.name}\n\nResultado: **{'APROVADO' if not falhas else f'{falhas} FALHA(S)'}**\n{extra}\n| | Verificação | Detalhe |\n|---|---|---|\n" + "\n".join(linhas) + "\n", "utf-8")
    print("APROVADO" if not falhas else f"{falhas} falha(s)"); return falhas == 0
