#!/usr/bin/env python3
"""Reconstrói o ambiente (Windows, macOS ou Linux). Tudo fica dentro do projeto. Baixa ~700 MB de modelos.
Pré-requisitos no sistema: Python 3.12 a 3.14, Node.js 22.19+, FFmpeg e Google Chrome."""
import hashlib, os, shutil, subprocess, sys, tarfile, time, urllib.request, venv
from pathlib import Path

F = Path(__file__).resolve().parent; M = F / "modelos"
KOKORO = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/"
SOMAS = {"kokoro-v1.0.onnx": "beb0d1848dee9a49da392cc3df26958d46cfa35d321edf434f52949153f0df3a", "voices-v1.0.bin": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d"}
WHISPER = "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2"

def baixar(url, destino, tentativas=5):
    """Baixa para um .parcial e só renomeia no fim; repete se a conexão cair."""
    parcial = destino.with_name(destino.name + ".parcial")
    for i in range(1, tentativas + 1):
        try:
            urllib.request.urlretrieve(url, parcial); parcial.replace(destino); return
        except OSError as e:
            parcial.unlink(missing_ok=True)
            if i == tentativas: sys.exit(f"{destino.name}: download falhou {i} vezes ({e})")
            print(f"{destino.name}: conexão caiu, tentativa {i + 1}", flush=True); time.sleep(3 * i)

falta = [c for c in ("node", "npm", "ffmpeg", "ffprobe") if not shutil.which(c)]
if falta: sys.exit(f"Instale antes: {', '.join(falta)}")
py = F / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
if not py.exists(): venv.create(F / "venv", with_pip=True)
if subprocess.run([str(py), "-m", "pip", "--version"], capture_output=True).returncode: subprocess.check_call([str(py), "-m", "ensurepip"])
subprocess.check_call([str(py), "-m", "pip", "install", "-q", "-r", str(F / "requisitos.txt")])
subprocess.check_call([shutil.which("npm"), "ci", "--no-fund", "--no-audit"], cwd=F / "motor")
subprocess.call([shutil.which("npx"), "hyperframes", "telemetry", "disable"], cwd=F / "motor")
(M / "kokoro").mkdir(parents=True, exist_ok=True); (M / "whisper").mkdir(exist_ok=True)
for n, s in SOMAS.items():
    p = M / "kokoro" / n
    if not p.exists(): print("baixando", n); baixar(KOKORO + n, p)
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 20): h.update(b)
    if h.hexdigest() != s: p.unlink(); sys.exit(f"{n}: arquivo corrompido, rode de novo")
d = M / "whisper/sherpa-onnx-whisper-small"
if not (d / "small-tokens.txt").exists():
    print("baixando Whisper small"); t = M / "w.tar.bz2"; baixar(WHISPER, t)
    with tarfile.open(t) as z: z.extractall(M / "whisper", filter="data")
    t.unlink()
for x in ("small-encoder.onnx", "small-decoder.onnx"): (d / x).unlink(missing_ok=True)  # ficam só os int8
print("Ambiente pronto. Teste: python automacoes/estudio.py vozes")
