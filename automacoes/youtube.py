"""Integração com o YouTube. Sem credenciais funciona em modo local (simulação).
Segredos ficam FORA do projeto: ~/.config/estudio-youtube/ (client_secret.json e token.json)."""
import csv, datetime as dt, hashlib, os, sys
from pathlib import Path
from comum import CFG, RAIZ, ler, gravar

SEGREDOS = Path(os.environ.get("ESTUDIO_SEGREDOS", Path.home() / ".config/estudio-youtube"))
B = "https://www.googleapis.com/auth/"
# menor conjunto por função; receita só quando pedida
ESCOPOS = {"leitura": [B + "youtube.readonly", B + "yt-analytics.readonly"], "envio": [B + "youtube.force-ssl", B + "youtube.upload"], "receita": [B + "yt-analytics-monetary.readonly"]}
REGISTRO = RAIZ / "publicacoes/registro.json"


def conectado(): return (SEGREDOS / "token.json").exists()


def credenciais(funcao="leitura"):
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    tk, cs, need = SEGREDOS / "token.json", SEGREDOS / "client_secret.json", ESCOPOS[funcao]; c = Credentials.from_authorized_user_file(str(tk)) if tk.exists() else None
    if c and not set(need) <= set(c.scopes or []): need = sorted(set(need) | set(c.scopes or [])); c = None
    if c and c.expired and c.refresh_token:
        try: c.refresh(Request())
        except RefreshError: print("Autorização expirada ou revogada; é preciso autorizar de novo."); c = None
    if not c or not c.valid:
        if not cs.exists(): sys.exit(f"Falta {cs}. Siga documentacao/conectar-youtube.md (nunca envie senha nem cole segredos no chat).")
        c = InstalledAppFlow.from_client_secrets_file(str(cs), need).run_local_server(port=0, prompt="consent")
    SEGREDOS.mkdir(parents=True, exist_ok=True); fd = os.open(tk, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f: f.write(c.to_json())
    return c


def api(nome="youtube", versao="v3", funcao="leitura"):
    from googleapiclient.discovery import build
    return build(nome, versao, credentials=credenciais(funcao), cache_discovery=False)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 20): h.update(b)
    return h.hexdigest()


def corpo(m):
    s = {"privacyStatus": "private", "selfDeclaredMadeForKids": bool(m.get("feito_para_criancas", False)), "containsSyntheticMedia": bool(m["declarar_conteudo_sintetico"]), "embeddable": True}
    if m.get("agendar_utc"):  # só vale com o vídeo privado; o YouTube publica sozinho no horário
        if not m.get("publicacao_autorizada"): sys.exit("Agendamento torna o vídeo público: exige \"publicacao_autorizada\": true, definido após o OK do dono.")
        if dt.datetime.fromisoformat(m["agendar_utc"].replace("Z", "+00:00")) <= dt.datetime.now(dt.timezone.utc): sys.exit("agendar_utc está no passado: publicaria na hora.")
        s["publishAt"] = m["agendar_utc"]
    return {"snippet": {"title": m["titulo"], "description": m["descricao"], "tags": m.get("tags", []), "categoryId": str(m.get("categoria", 27)), "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"}, "status": s, "paidProductPlacementDetails": {"hasPaidProductPlacement": bool(m["contem_publicidade"])}}


def validar(ep, m):
    e = []
    if not 0 < len(m["titulo"]) <= 100 or set("<>") & set(m["titulo"]): e.append("título inválido (1 a 100 caracteres, sem < >)")
    if len(m["descricao"].encode()) > 5000 or set("<>") & set(m["descricao"]): e.append("descrição inválida (até 5000 bytes, sem < >)")
    if sum(len(t) + (2 if " " in t else 0) + 1 for t in m.get("tags", [])) > 500: e.append("tags acima de 500 caracteres")
    r = ep / "revisao/relatorio-tecnico.md"
    if not r.exists() or "APROVADO" not in r.read_text("utf-8"): e.append("controle de qualidade não aprovado (rode: revisar)")
    return e


def publicar(ep, enviar=False):
    m = ler(ep / "publicacao.json"); mp4 = ep / "saida" / f"{ep.name}.mp4"; e = validar(ep, m)
    if e: sys.exit("Não pronto:\n- " + "\n- ".join(e))
    reg = ler(REGISTRO) if REGISTRO.exists() else []; h = sha(mp4); dup = next((r for r in reg if r["sha256"] == h or r["episodio"] == ep.name), None)
    if dup: sys.exit(f"Upload duplicado bloqueado: {ep.name} já consta em publicacoes/registro.json (id {dup.get('id')}, {dup['estado']}).")
    b = corpo(m)
    if not enviar:
        gravar(ep / "saida/pacote-publicacao.json", {"arquivo": str(mp4.relative_to(RAIZ)), "sha256": h, "corpo_api": b, "miniatura": m["miniatura"], "legenda": "legendas/legendas.srt"})
        print(f"SIMULAÇÃO: nada foi enviado. Pacote em {ep.name}/saida/pacote-publicacao.json. Privacidade: {b['status']['privacyStatus']}."); return
    import time, random
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload
    yt = api(funcao="envio"); r = {"episodio": ep.name, "sha256": h, "titulo": m["titulo"], "estado": "enviando", "quando": dt.datetime.now(dt.timezone.utc).isoformat()}; reg.append(r); gravar(REGISTRO, reg)  # registra antes: queda no meio não gera duplicata
    req = yt.videos().insert(part="snippet,status,paidProductPlacementDetails", body=b, media_body=MediaFileUpload(str(mp4), chunksize=8 << 20, resumable=True)); resp, n = None, 0
    while resp is None:
        try: st, resp = req.next_chunk(); n = 0; print(f"  {int(st.progress()*100)}%" if st else "  concluído")
        except (HttpError, OSError) as x:
            if isinstance(x, HttpError) and x.resp.status not in (500, 502, 503, 504) or n >= 6: r["estado"] = "falhou: confira no Studio antes de repetir"; gravar(REGISTRO, reg); raise
            n += 1; time.sleep(2 ** n + random.random())
    r.update(id=resp["id"], estado="privado"); gravar(REGISTRO, reg); v = resp["id"]
    for nome, f in {"miniatura": lambda: yt.thumbnails().set(videoId=v, media_body=str(ep / m["miniatura"])).execute(), "legenda": lambda: yt.captions().insert(part="snippet", body={"snippet": {"videoId": v, "language": "pt-BR", "name": "Português"}}, media_body=str(ep / "legendas/legendas.srt")).execute(), "playlist": lambda: m.get("playlist_id") and yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": m["playlist_id"], "resourceId": {"kind": "youtube#video", "videoId": v}}}).execute()}.items():
        try: f(); print(f"  {nome}: ok")
        except HttpError as x: print(f"  {nome}: falhou ({x.resp.status}); o vídeo já está no ar como privado, refaça só este passo no Studio")
    print(f"Enviado como PRIVADO: https://studio.youtube.com/video/{v}/edit")


def canal():
    r = api().channels().list(part="snippet,statistics,contentDetails", mine=True).execute()["items"]
    for c in r: print(c["id"], c["snippet"]["title"], c["statistics"])
    return r


def buscar(termo, dias=30, n=25):
    """Vídeos públicos comparados com a mediana dos uploads recentes do próprio canal."""
    import statistics as st
    yt = api(); desde = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=dias)).strftime("%Y-%m-%dT%H:%M:%SZ"); ids = [i["id"]["videoId"] for i in yt.search().list(part="id", q=termo, type="video", order="viewCount", publishedAfter=desde, relevanceLanguage="pt", regionCode="BR", maxResults=n).execute()["items"]]
    if not ids: return print("nenhum resultado")
    vs = yt.videos().list(part="snippet,statistics", id=",".join(ids)).execute()["items"]; med = {}; saida = []
    for v in vs:
        c = v["snippet"]["channelId"]
        if c not in med:
            up = yt.playlistItems().list(part="contentDetails", playlistId="UU" + c[2:], maxResults=30).execute()["items"]; rs = yt.videos().list(part="statistics", id=",".join(u["contentDetails"]["videoId"] for u in up)).execute()["items"]; med[c] = st.median([int(x["statistics"].get("viewCount", 0)) for x in rs] or [0])
        w = int(v["statistics"].get("viewCount", 0)); h = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))).total_seconds() / 3600; saida.append([round(w / max(1, med[c]), 2), w, round(w / max(1, h)), int(med[c]), v["snippet"]["channelTitle"], v["snippet"]["title"], "https://youtu.be/" + v["id"]])
    saida.sort(reverse=True); arq = RAIZ / f"tendencias/busca-{dt.date.today()}-{hashlib.md5(termo.encode()).hexdigest()[:6]}.csv"
    with open(arq, "w", newline="", encoding="utf-8-sig") as f: csv.writer(f).writerows([["x_mediana_canal", "views", "views_por_hora", "mediana_canal", "canal", "titulo", "url"], *saida])
    for s in saida[:12]: print(s)
    print(arq)


def analisar(receita=False):
    if not conectado(): sys.exit("Canal ainda não conectado: não há métricas reais para analisar. Veja documentacao/conectar-youtube.md.")
    an = api("youtubeAnalytics", "v2", "receita" if receita else "leitura"); hoje = dt.date.today(); linhas = []; met = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,likes,comments" + (",estimatedRevenue" if receita else "")
    for r in (ler(REGISTRO) if REGISTRO.exists() else []):
        if not r.get("id"): continue
        x = an.reports().query(ids="channel==MINE", startDate=r["quando"][:10], endDate=str(hoje), metrics=met, filters=f"video=={r['id']}").execute(); linhas.append([r["episodio"], r["id"], *(x.get("rows") or [[0] * len(met.split(","))])[0]])
        ret = an.reports().query(ids="channel==MINE", startDate=r["quando"][:10], endDate=str(hoje), metrics="audienceWatchRatio,relativeRetentionPerformance", dimensions="elapsedVideoTimeRatio", filters=f"video=={r['id']}").execute().get("rows", [])
        with open(RAIZ / f"relatorios/retencao-{r['episodio']}-{hoje}.csv", "w", newline="") as f: csv.writer(f).writerows([["posicao", "retencao", "relativa"], *ret])
    cab = ["episodio", "id", *met.split(",")]
    with open(RAIZ / f"relatorios/desempenho-{hoje}.csv", "w", newline="", encoding="utf-8-sig") as f: csv.writer(f).writerows([cab, *linhas])
    aviso = "\n\n**Amostra pequena (menos de 10 vídeos): trate diferenças como hipótese, não conclusão.**" if len(linhas) < 10 else ""
    (RAIZ / f"relatorios/desempenho-{hoje}.md").write_text(f"# Desempenho em {hoje}{aviso}\n\n| " + " | ".join(cab) + " |\n|" + "---|" * len(cab) + "\n" + "\n".join("| " + " | ".join(map(str, l)) + " |" for l in linhas) + "\n", "utf-8"); print(f"{len(linhas)} vídeos -> relatorios/desempenho-{hoje}.md")
