"""Testa as travas de publicação sem rede. Rode: ferramentas/venv/bin/python testes/testar_travas.py"""
import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "automacoes"))
import youtube as y

M = {"titulo": "T", "descricao": "D", "declarar_conteudo_sintetico": False, "contem_publicidade": False, "miniatura": "x.jpg"}
def barra(f, trecho):
    try: f()
    except SystemExit as e: assert trecho in str(e), e; return
    raise AssertionError("deveria ter bloqueado: " + trecho)

assert y.corpo(M)["status"]["privacyStatus"] == "private"
assert y.corpo({**M, "privacyStatus": "public", "privacidade": "public"})["status"]["privacyStatus"] == "private"
barra(lambda: y.corpo({**M, "agendar_utc": "2099-01-01T00:00:00Z"}), "publicacao_autorizada")
barra(lambda: y.corpo({**M, "agendar_utc": "2020-01-01T00:00:00Z", "publicacao_autorizada": True}), "passado")
d = Path(tempfile.mkdtemp()); ep = d / "001-x"; (ep / "saida").mkdir(parents=True); (ep / "revisao").mkdir(); (ep / "saida/001-x.mp4").write_bytes(b"v"); (ep / "publicacao.json").write_text(json.dumps(M))
y.REGISTRO = d / "registro.json"; y.RAIZ = d
(ep / "revisao/relatorio-tecnico.md").write_text("1 FALHA(S)"); barra(lambda: y.publicar(ep), "controle de qualidade")
(ep / "revisao/relatorio-tecnico.md").write_text("APROVADO"); y.publicar(ep); assert not y.REGISTRO.exists()
y.REGISTRO.write_text(json.dumps([{"episodio": "outro", "sha256": y.sha(ep / "saida/001-x.mp4"), "id": "abc", "estado": "privado"}])); barra(lambda: y.publicar(ep, enviar=True), "duplicado")
print("travas ok")
