"""Caminhos, configuração e utilidades compartilhadas."""
import json, os, shutil, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MOTOR = RAIZ / "ferramentas" / "motor"
MODELOS = RAIZ / "ferramentas" / "modelos"
CFG = json.loads((RAIZ / "configuracoes" / "estudio.json").read_text("utf-8"))
AMBIENTE = {**os.environ, "HYPERFRAMES_NO_TELEMETRY": "1", "DO_NOT_TRACK": "1"}


def episodio(nome: str) -> Path:
    """Aceita '001', o nome da pasta ou um caminho."""
    p = Path(nome)
    if p.is_dir() and (p / "roteiro.md").exists():
        return p.resolve()
    achados = sorted((RAIZ / "projetos").glob(f"{nome}*"))
    if len(achados) != 1:
        sys.exit(f"Episódio '{nome}': {len(achados)} pastas encontradas em projetos/")
    return achados[0]


def rodar(cmd, **k):
    cmd = [str(c) for c in cmd]
    cmd[0] = shutil.which(cmd[0]) or cmd[0]  # resolve .cmd no Windows
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=AMBIENTE, **k)
    if r.returncode:
        sys.exit(f"Falhou: {' '.join(cmd)[:300]}\n{r.stdout[-2500:]}\n{r.stderr[-2500:]}")
    return r


def ler(p):
    return json.loads(Path(p).read_text("utf-8"))


def gravar(p, d):
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8")
