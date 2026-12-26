"""Rotina semanal dos públicos de VV (Reels e Anúncio Mentoria).

Acha os Reels R e os anúncios da mentoria (A30 em diante e RM) publicados desde a
última rodada, acrescenta os vídeos novos às regras dos públicos de VV e grava um
relatório. Cada grupo tem um conjunto de públicos que recebe os vídeos novos
("grupo_ativo" no vv-listas.json). Quando um grupo enche, cria-se o "2" e o anterior
fica congelado: desde 23/12/2026 os Reels novos vão para os públicos "VV Reels 2".
 Só ACRESCENTA vídeos: nunca tira vídeo, nunca apaga público.

Uso:
    py -3 atualizar_vv_semanal.py            -> só mostra o que faria (não mexe na conta)
    py -3 atualizar_vv_semanal.py --aplicar  -> grava na conta (autorização permanente
                                                do Rodrigo em 14/12/2026, só para acrescentar)

Fonte de verdade: meus-produtos/_global/trafego/publicos/vv-listas.json
Relatório:        meus-produtos/_global/trafego/publicos/vv-semanal-log.md
O token vem do .env (FB_ACCESS_TOKEN_PERMANENTE) e nunca é impresso.
"""
import datetime as dt
import glob
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

API = "https://graph.facebook.com/v25.0"
RAIZ = Path(__file__).resolve().parents[4]
DADOS = RAIZ / "meus-produtos/_global/trafego/publicos/vv-listas.json"
LOG = RAIZ / "meus-produtos/_global/trafego/publicos/vv-semanal-log.md"
ESTADOS_REELS = RAIZ / "meus-produtos/linha-editorial/entregas/reels/_estados"
BRT = dt.timezone(dt.timedelta(hours=-3))
JANELA_DIAS = 30          # quanto para trás olhar a cada rodada
TOLERANCIA_MIN = 20       # diferença aceita entre o horário programado e o real


def _token():
    t = os.environ.get("FB_ACCESS_TOKEN_PERMANENTE")
    if t:
        return t
    cur = Path(__file__).resolve().parent
    while cur.parent != cur:
        env = cur / ".env"
        if env.exists():
            for linha in env.read_text(encoding="utf-8").splitlines():
                if linha.startswith("FB_ACCESS_TOKEN_PERMANENTE="):
                    return linha.split("=", 1)[1].strip().strip('"').strip("'")
        cur = cur.parent
    raise SystemExit("FB_ACCESS_TOKEN_PERMANENTE não encontrado no .env")


TOKEN = _token()


def _chamar(url, dados=None):
    for tentativa in range(3):
        try:
            req = urllib.request.Request(url, data=dados)
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            corpo = e.read().decode("utf-8", "replace")
            try:
                erro = json.loads(corpo).get("error", {})
            except ValueError:
                erro = {"message": corpo[:300]}
            if erro.get("is_transient") and tentativa < 2:
                time.sleep(20)
                continue
            return {"error": {k: erro.get(k) for k in ("message", "code", "error_subcode", "error_user_msg")}}
        except (urllib.error.URLError, TimeoutError) as e:
            if tentativa < 2:
                time.sleep(20)
                continue
            return {"error": {"message": f"falha de rede: {e}"}}


def get(caminho, params):
    p = dict(params, access_token=TOKEN)
    return _chamar(f"{API}/{caminho}?{urllib.parse.urlencode(p)}")


def post(caminho, params):
    p = dict(params, access_token=TOKEN)
    return _chamar(f"{API}/{caminho}", urllib.parse.urlencode(p).encode("utf-8"))


def paginar(caminho, params, parar=None, max_paginas=30):
    itens, after = [], None
    for _ in range(max_paginas):
        p = dict(params)
        if after:
            p["after"] = after
        r = get(caminho, p)
        if "error" in r:
            raise RuntimeError(f"{caminho}: {r['error']}")
        lote = r.get("data", [])
        itens += lote
        after = r.get("paging", {}).get("cursors", {}).get("after")
        if not after or not r.get("paging", {}).get("next") or (parar and lote and parar(lote[-1])):
            break
    return itens


def _norm(s):
    return re.sub(r"\s+", " ", s or "").strip()[:45]


def _data_hora_estado(pub):
    data, hora = str(pub.get("data") or ""), str(pub.get("hora") or "")
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", data) or None
    if m:
        a, me, d = map(int, m.groups())
    else:
        m = re.match(r"(\d{2})/(\d{2})/(\d{4})", data)
        if not m:
            return None
        d, me, a = map(int, m.groups())
    h = re.match(r"(\d{1,2})\s*[:h]\s*(\d{2})?", hora)
    if not h:
        return None
    return dt.datetime(a, me, d, int(h.group(1)), int(h.group(2) or 0), tzinfo=BRT)


def reels_programados():
    """Código R -> horário programado (BRT), lido dos estados da /peca."""
    out = {}
    for f in glob.glob(str(ESTADOS_REELS / "_peca_R*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (ValueError, OSError):
            continue
        quando = _data_hora_estado(d.get("publicacao") or {})
        if quando and d.get("codigo"):
            out[d["codigo"]] = quando
    return out


def videos_do_criativo(c):
    v = []
    if c.get("video_id"):
        v.append(c["video_id"])
    vd = (c.get("object_story_spec") or {}).get("video_data") or {}
    if vd.get("video_id"):
        v.append(vd["video_id"])
    for x in (c.get("asset_feed_spec") or {}).get("videos", []) or []:
        if x.get("video_id"):
            v.append(x["video_id"])
    return v


def eh_anuncio_mentoria(nome):
    m = re.match(r"\s*A(\d+)\b", nome)
    if m:
        return int(m.group(1)) >= 30
    return bool(re.match(r"\s*RM\d+", nome, re.I))


def main():
    aplicar = "--aplicar" in sys.argv
    D = json.load(open(DADOS, encoding="utf-8"))
    conta, pagina, ig = D["conta"], D["pagina"], D["instagram"]
    lista = {g: list(v) for g, v in D["videos"].items()}
    # Onde cada grupo recebe vídeo novo (ex.: reels -> reels2). O anterior fica congelado.
    ativo = {g: D.get("grupo_ativo", {}).get(g, g) for g in ("reels", "mentoria")}
    # Vídeo já incluído em qualquer geração do grupo (reels, reels2...) não entra de novo.
    ja = {g: {x for k, v in lista.items() if re.fullmatch(g + r"\d*", k) for x in v} for g in ativo}
    ignorados = D.setdefault("ignorados", {})
    agora = dt.datetime.now(BRT)
    corte = agora - dt.timedelta(days=JANELA_DIAS)

    novos = {"reels": [], "mentoria": []}  # (video_id, origem)
    nao_identificados = []

    # 1) Reels R no Instagram: vídeo cujo horário bate com a publicação programada de um R
    programados = reels_programados()
    midias = paginar(f"{ig}/media",
                     {"fields": "id,media_type,media_product_type,timestamp,caption", "limit": 50},
                     parar=lambda i: i["timestamp"] < corte.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"))
    reels_ig_novos = {}
    for m in midias:
        if m.get("media_type") != "VIDEO" or m["id"] in ja["reels"] or m["id"] in ignorados:
            continue
        quando = dt.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(BRT)
        if quando < corte:
            continue
        codigo = None
        for cod, prog in programados.items():
            if abs((quando - prog).total_seconds()) <= TOLERANCIA_MIN * 60:
                codigo = cod
                break
        if codigo:
            reels_ig_novos[m["id"]] = (codigo, _norm(m.get("caption")))
            novos["reels"].append((m["id"], f"{codigo} no Instagram"))
        else:
            ignorados[m["id"]] = f"vídeo de {quando:%d/%m %H:%M} sem Reel R programado no horário (visto em {agora:%d/%m/%Y})"
            nao_identificados.append(f"Instagram {quando:%d/%m %H:%M}: {_norm(m.get('caption'))}")

    # 2) Cópia do Reel na Página do Facebook (mesmo começo de legenda)
    if reels_ig_novos:
        legendas = {leg: cod for cod, leg in reels_ig_novos.values()}
        vids = paginar(f"{pagina}/videos", {"fields": "id,created_time,description,published", "limit": 100},
                       parar=lambda v: v["created_time"] < corte.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), max_paginas=3)
        for v in vids:
            cod = legendas.get(_norm(v.get("description")))
            if cod and v.get("published") and v["id"] not in ja["reels"]:
                novos["reels"].append((v["id"], f"{cod} na Página"))

    # 3) Anúncios: impulsionamento de Reel R e anúncios da mentoria (A30+ e RM)
    ig_dos_reels = ja["reels"] | set(reels_ig_novos)
    status = ["ACTIVE", "PAUSED", "ARCHIVED", "CAMPAIGN_PAUSED", "ADSET_PAUSED", "WITH_ISSUES",
              "DISAPPROVED", "IN_PROCESS", "PENDING_REVIEW"]
    anuncios = paginar(f"{conta}/ads", {
        "fields": "name,created_time,creative{video_id,effective_instagram_media_id,"
                  "object_story_spec{video_data{video_id}},asset_feed_spec{videos{video_id}}}",
        "limit": 100,
        "filtering": json.dumps([{"field": "effective_status", "operator": "IN", "value": status}]),
    })
    for a in anuncios:
        nome, c = a.get("name", ""), a.get("creative") or {}
        vids = videos_do_criativo(c)
        if not vids:
            continue
        if eh_anuncio_mentoria(nome):
            grupo = "mentoria"
        elif re.match(r"\s*R\d{3}", nome) or c.get("effective_instagram_media_id") in ig_dos_reels:
            grupo = "reels"
        else:
            continue
        outro = "reels" if grupo == "mentoria" else "mentoria"
        for v in vids:
            if v not in ja[grupo] and v not in ja[outro] and v not in [x for x, _ in novos[grupo]]:
                novos[grupo].append((v, f"anúncio {nome[:40]}"))

    # 4) Aplicar
    resultado, erros = {}, []
    for grupo, itens in novos.items():
        ids_novos = list(dict.fromkeys(x for x, _ in itens))
        if not ids_novos:
            resultado[grupo] = "nada novo"
            continue
        total = lista[ativo[grupo]] + ids_novos
        if len(total) > D["limite_videos"]:
            erros.append(f"{grupo}: ficaria com {len(total)} vídeos, acima do limite de {D['limite_videos']}. "
                         f"Nada gravado. É hora de criar o próximo conjunto de públicos deste grupo (pedir ao Rodrigo).")
            resultado[grupo] = "parado no limite"
            continue
        if not aplicar:
            resultado[grupo] = f"acrescentaria {len(ids_novos)} vídeos (total {len(total)})"
            continue
        ok = True
        for corte_nome, aud in D["publicos"][ativo[grupo]].items():
            ev = D["eventos"][corte_nome]
            regra = [{"event_name": ev, "object_id": v, "context_id": pagina} for v in total]
            r = post(aud, {"rule": json.dumps(regra, separators=(",", ":"))})
            if "error" in r or not r.get("success", True):
                erros.append(f"{grupo} {corte_nome} ({aud}): {r.get('error', r)}")
                ok = False
                break
        if ok:
            lista[ativo[grupo]] = total
            resultado[grupo] = f"acrescentou {len(ids_novos)} vídeos (total {len(total)})"
        else:
            resultado[grupo] = "erro, lista não atualizada (a próxima rodada tenta de novo)"

    # 5) Conferir tamanho e status depois de gravar
    tamanhos = {}
    if aplicar:
        for grupo, auds in D["publicos"].items():
            for corte_nome, aud in auds.items():
                r = get(aud, {"fields": "approximate_count_lower_bound,approximate_count_upper_bound,"
                                        "operation_status,delivery_status"})
                if "error" in r:
                    tamanhos[f"{grupo} {corte_nome}"] = f"erro na leitura: {r['error'].get('message')}"
                else:
                    tamanhos[f"{grupo} {corte_nome}"] = (f"{r.get('approximate_count_lower_bound')} a "
                                                         f"{r.get('approximate_count_upper_bound')}, entrega "
                                                         f"{r['delivery_status']['code']}, operação "
                                                         f"{r['operation_status']['code']}")
        D["videos"] = lista
        D["ultima_execucao"] = agora.strftime("%Y-%m-%d %H:%M")
        cods = sorted({o.split()[0] for x, o in novos["reels"] if o.startswith("R")} |
                      {D.get("reels_incluidos_ate") or "R000"})
        if cods and "erro" not in resultado.get("reels", ""):
            D["reels_incluidos_ate"] = cods[-1]
        json.dump(D, open(DADOS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # 6) Relatório
    modo = "aplicado na conta" if aplicar else "simulação, nada gravado"
    linhas = [f"\n## {agora:%d/%m/%Y %H:%M} ({modo})\n"]
    for grupo in ("reels", "mentoria"):
        nome = "Reels" if grupo == "reels" else "Anúncio Mentoria"
        if ativo[grupo] != grupo:
            nome += f" (públicos {ativo[grupo].replace(grupo, nome + ' ')})"
        linhas.append(f"- **{nome}:** {resultado.get(grupo)}")
        for v, origem in novos[grupo]:
            linhas.append(f"  - {origem} (vídeo {v})")
    if nao_identificados:
        linhas.append("- **Vídeos do Instagram que não são Reel R (ficaram de fora):**")
        linhas += [f"  - {x}" for x in nao_identificados]
    if erros:
        linhas.append("- **Atenção:**")
        linhas += [f"  - {e}" for e in erros]
    if tamanhos:
        linhas.append("- **Tamanho depois da rodada:**")
        linhas += [f"  - {k}: {v}" for k, v in tamanhos.items()]
    texto = "\n".join(linhas) + "\n"
    if aplicar:
        novo = not LOG.exists()
        with open(LOG, "a", encoding="utf-8") as f:
            if novo:
                f.write("# Rotina semanal dos públicos de VV\n\nToda rodada acrescenta os Reels R e os anúncios "
                        "da mentoria novos aos públicos de VV. Só acrescenta, nunca tira.\n")
            f.write(texto)
    print(texto)
    if not aplicar:
        print("Ignorados novos nesta simulação NÃO foram gravados.")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
