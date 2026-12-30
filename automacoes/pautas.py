"""Pontuação de pautas (0 a 100). Entrada: pautas/*.json com notas de 0 a 1 por critério, evidência e fontes."""
import csv
from comum import RAIZ, ler

PESOS = {"crescimento": 20, "acima_da_media": 20, "curiosidade": 15, "comercial": 15, "oportunidade_pt": 10, "originalidade": 10, "facilidade": 5, "longo_prazo": 5}


def pontuar(arq):
    ps = ler(arq)
    for p in ps:
        falta = [k for k in PESOS if p["notas"].get(k) is None]  # sem dado = não pontua e reduz a confiança
        p["pontos"] = round(sum(PESOS[k] * min(1, max(0, p["notas"].get(k) or 0)) for k in PESOS), 1); p["sem_dado"] = falta; p["confianca"] = round(1 - sum(PESOS[k] for k in falta) / 100, 2)
    ps.sort(key=lambda p: -p["pontos"]); md = [f"# Classificação: {arq.stem}", "", "Notas são julgamentos editoriais apoiados nas evidências citadas, não previsões de audiência. Critério sem dado vale 0 e reduz a confiança.", "", "| # | Pauta | Pontos | Confiança | Sem dado |", "|---|---|---|---|---|"]
    for i, p in enumerate(ps, 1): md.append(f"| {i} | {p['titulo']} | {p['pontos']} | {p['confianca']:.0%} | {', '.join(p['sem_dado']) or '-'} |")
    for i, p in enumerate(ps, 1): md += ["", f"## {i}. {p['titulo']} ({p['pontos']})", "", p["justificativa"], "", *[f"- {f}" for f in p.get("fontes", [])]]
    arq.with_suffix(".md").write_text("\n".join(md) + "\n", "utf-8")
    with open(arq.with_suffix(".csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["titulo", "pontos", "confianca", *PESOS]); [w.writerow([p["titulo"], p["pontos"], p["confianca"], *[p["notas"].get(k) for k in PESOS]]) for p in ps]
    for p in ps: print(f"{p['pontos']:5.1f}  conf {p['confianca']:.0%}  {p['titulo']}")
