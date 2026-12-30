#!/usr/bin/env python3
"""Ponto único de comando do estúdio. Uso: python automacoes/estudio.py <comando> [episodio] [opções]"""
import argparse, os, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VENV = RAIZ / "ferramentas/venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
if VENV.exists() and Path(sys.prefix).resolve() != (RAIZ / "ferramentas/venv").resolve():
    sys.exit(subprocess.call([str(VENV), __file__, *sys.argv[1:]]))
sys.path.insert(0, str(Path(__file__).parent))


def novo(slug, vertical, base):
    import shutil
    ns = [int(p.name[:3]) for p in (RAIZ / "projetos").glob("[0-9][0-9][0-9]-*")]; ep = RAIZ / "projetos" / f"{max(ns, default=0) + 1:03}-{slug}"
    for d in ("composicao", "miniaturas", "narracao", "legendas", "thumbnails", "saida", "revisao"): (ep / d).mkdir(parents=True)
    for f in ("roteiro.md", "sons.json", "fontes.md", "licencas.md", "publicacao.json", "composicao/modelo.txt", "composicao/cena.js"): shutil.copy(RAIZ / "configuracoes/modelo-episodio" / f, ep / f)
    if vertical: (ep / ".vertical").touch()
    if base: (ep / "origem.txt").write_text(base, "utf-8")
    print(ep)


def main():
    a = argparse.ArgumentParser(description=__doc__); s = a.add_subparsers(dest="c", required=True)
    p = s.add_parser("novo", help="cria a pasta de um episódio"); p.add_argument("slug"); p.add_argument("--vertical", action="store_true"); p.add_argument("--base", help="episódio longo de origem (Shorts)")
    for n, h in {"narrar": "gera narração, tempos, SRT e mixagem", "render": "gera o MP4 final e a prévia", "thumbs": "gera miniaturas", "revisar": "controle de qualidade", "tudo": "narrar + render + thumbs + revisar"}.items(): p = s.add_parser(n, help=h); p.add_argument("ep"); p.add_argument("--inicio", type=float); p.add_argument("--fim", type=float)
    p = s.add_parser("quadros", help="inspeciona instantes: quadros 001 1.5,8,20"); p.add_argument("ep"); p.add_argument("ts"); p.add_argument("--escala", default="0.5")
    p = s.add_parser("vozes", help="amostras das vozes pt-BR"); p.add_argument("--texto")
    p = s.add_parser("pontuar", help="classifica pautas/<arquivo>.json"); p.add_argument("arquivo")
    p = s.add_parser("publicar", help="simula o upload; --enviar faz upload PRIVADO"); p.add_argument("ep"); p.add_argument("--enviar", action="store_true")
    p = s.add_parser("canal", help="mostra o canal conectado"); p = s.add_parser("buscar", help="vídeos acima da mediana do próprio canal"); p.add_argument("termo"); p.add_argument("--dias", type=int, default=30)
    p = s.add_parser("analisar", help="relatórios do canal"); p.add_argument("--receita", action="store_true"); x = a.parse_args()
    from comum import episodio, ler, MOTOR, MODELOS, CFG
    if x.c == "novo": return novo(x.slug, x.vertical, x.base)
    if x.c in ("narrar", "tudo"): import narrar, efeitos; ep = episodio(x.ep); efeitos.mixar(ep, narrar.principal(ep))
    if x.c in ("render", "tudo"): import renderizar; renderizar.renderizar(episodio(x.ep), x.inicio, x.fim, teste=x.inicio is not None)
    if x.c in ("thumbs", "tudo") and (episodio(x.ep) / "miniaturas/miniaturas.js").exists(): import thumbs; thumbs.gerar(episodio(x.ep))
    if x.c in ("revisar", "tudo"): import revisar; sys.exit(0 if revisar.revisar(episodio(x.ep)) else 1)
    if x.c == "quadros":
        import montar; from comum import rodar; ep = episodio(x.ep); montar.montar(ep, com_audio=(ep / "narracao/mix.wav").exists()); out = ep / "revisao/quadros"; print(rodar(["node", RAIZ / "automacoes/quadros.mjs", ep / "composicao", out, x.ts, x.escala]).stdout, out)
    if x.c == "vozes":
        import soundfile as sf; from kokoro_onnx import Kokoro; k = Kokoro(str(MODELOS / "kokoro/kokoro-v1.0.onnx"), str(MODELOS / "kokoro/voices-v1.0.bin")); t = x.texto or (RAIZ / "testes/vozes/texto.txt").read_text("utf-8")
        for v in ("pf_dora", "pm_alex", "pm_santa"): w, sr = k.create(t, v, CFG["voz"]["velocidade"], "pt-br"); sf.write(RAIZ / f"testes/vozes/{v}.wav", w, sr); print(v, f"{len(w)/sr:.1f}s")
    if x.c == "pontuar": import pautas; pautas.pontuar(Path(x.arquivo).resolve())
    if x.c in ("publicar", "canal", "buscar", "analisar"):
        import youtube as y; {"publicar": lambda: y.publicar(episodio(x.ep), x.enviar), "canal": y.canal, "buscar": lambda: y.buscar(x.termo, x.dias), "analisar": lambda: y.analisar(x.receita)}[x.c]()


if __name__ == "__main__": main()
