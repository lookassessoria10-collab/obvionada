"""Renderiza com HyperFrames e finaliza com FFmpeg (H.264 + AAC, faststart) e uma prévia leve."""
import json, time
from comum import CFG, MOTOR, ler, gravar, rodar
from montar import montar


def renderizar(ep, inicio=None, fim=None, trabalhadores="auto", teste=False):
    t = montar(ep); saida = ep / "saida"; saida.mkdir(exist_ok=True); t0 = time.time()
    bruto = saida / "_bruto.mp4"; vert = (ep / ".vertical").exists()
    cmd = [MOTOR / "node_modules/.bin/hyperframes", "render", ep / "composicao", "-o", bruto, "--fps", CFG["video"]["fps"], "--crf", CFG["video"]["crf"], "--workers", trabalhadores, "--quiet"]
    if inicio is not None: cmd += ["--start", inicio, "--end", fim]
    rodar(cmd, cwd=MOTOR)
    if teste: print(f"trecho em {time.time()-t0:.0f}s: {bruto}"); return bruto
    final = saida / f"{ep.name}.mp4"
    rodar(["ffmpeg", "-y", "-i", bruto, "-i", ep / "narracao/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-t", t["duracao"], "-movflags", "+faststart", "-metadata:s:a:0", "language=por", final])
    rodar(["ffmpeg", "-y", "-i", final, "-vf", f"scale={'540:-2' if vert else '-2:540'}", "-c:v", "libx264", "-crf", "28", "-preset", "veryfast", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", saida / "previa.mp4"])
    bruto.unlink(); s = round(time.time() - t0); gravar(saida / "render.json", {"segundos_render": s, "duracao": t["duracao"]}); print(f"render em {s}s -> {final}"); return final
