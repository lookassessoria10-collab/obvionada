"""Empacota a composição (esbuild) e prepara a pasta para o HyperFrames."""
import shutil
from comum import CFG, MOTOR, RAIZ, ler, rodar


def montar(ep, com_audio=True):
    c = ep / "composicao"; a = c / "assets"; (a / "fonts").mkdir(parents=True, exist_ok=True)
    t = ler(ep / "narracao/tempos.json"); L, A = CFG["video"]["short" if (ep / ".vertical").exists() else "longo"]
    shutil.copy(RAIZ / "identidade-visual/fontes-tipograficas/archivo-latin-wdth-normal.woff2", a / "fonts/archivo.woff2")
    if com_audio and (ep / "narracao/mix.wav").exists(): shutil.copy(ep / "narracao/mix.wav", a / "mix.wav")
    for f in c.glob("*.js"):
        rodar([MOTOR / "node_modules/.bin/esbuild", f, "--bundle", "--minify", "--format=iife", f"--alias:three={(MOTOR/'node_modules/three/build/three.module.js').as_posix()}", f"--outfile={a / f.name}", "--log-level=error"])
    html = (c / "modelo.txt").read_text("utf-8")
    for k, v in {"L": L, "A": A, "DUR": t["duracao"]}.items(): html = html.replace("{{%s}}" % k, str(v))
    (c / "index.html").write_text(html, "utf-8"); return t
