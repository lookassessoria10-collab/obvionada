"""Gera as miniaturas em 3840x2160 (JPEG < 2 MB) e uma folha para conferir leitura em tamanho de celular."""
import shutil
from PIL import Image
from comum import MOTOR, RAIZ, rodar


def gerar(ep, n=3):
    m = ep / "miniaturas"; out = ep / "thumbnails"; out.mkdir(exist_ok=True)
    shutil.copy(RAIZ / "identidade-visual/fontes-tipograficas/archivo-latin-wdth-normal.woff2", m / "archivo.woff2")
    rodar([MOTOR / "node_modules/.bin/esbuild", m / "miniaturas.js", "--bundle", "--minify", "--format=iife", f"--alias:three={(MOTOR/'node_modules/three/build/three.module.js').as_posix()}", f"--outfile={m/'pacote.js'}", "--log-level=error"])
    (m / "index.html").write_text('<!doctype html><meta charset="utf-8"><style>@font-face{font-family:"Archivo Estudio";src:url(archivo.woff2);font-weight:100 900;font-stretch:62% 125%}</style><canvas id="mundo"></canvas><canvas id="grafica"></canvas><script>window.__MINIATURA=1</script><script src="pacote.js"></script>', "utf-8")
    print(rodar(["node", RAIZ / "automacoes/quadros.mjs", m, m / "_png", ",".join(map(str, range(n)))]).stdout.strip())
    mini = Image.new("RGB", (n * 336 + (n + 1) * 16, 221), "#0f0f0f")
    for i in range(n):
        im = Image.open(m / "_png" / f"q_{i:06.2f}.png").convert("RGB"); q = 92; f = out / f"thumb-{'abc'[i]}.jpg"
        while True:
            im.save(f, quality=q, optimize=True)
            if f.stat().st_size < 1_950_000 or q < 60: break
            q -= 4
        mini.paste(im.resize((336, 189), Image.LANCZOS), (16 + i * 352, 16)); print(f"  {f.name} {im.size} {f.stat().st_size//1024} KB")
    mini.save(out / "_leitura-celular.png"); shutil.rmtree(m / "_png")
