"""Avisa o Admin do docustoaolucro quando a fase de uma peça muda (10/11/2026).

O Admin é a fonte da programação editorial (decisão do Rodrigo, 06/11/2026):
a tabela editorial_pecas mostra o status de cada peça na aba Programação e na
agenda do dia. Até aqui só a tela mudava esse status; agora o /peca avisa
sozinho, pela edge `editorial-ops` (docustoaolucro, supabase/functions).

Regras:
  * Só as trilhas da grade editorial: R (Reels) e C (carrossel). A e RM são
    anúncios do Dono 14% e não estão na programação.
  * A chave de operação (DCAL_OPS_KEY) NÃO é copiada para cá: é lida do
    ambiente ou, na falta, do .env.local do repositório docustoaolucro.
  * Falha de rede ou chave ausente NUNCA derruba o /peca: devolve um aviso e
    o estado local continua gravado.
  * Peça que o Admin ainda não conhece é criada na hora (23/12/2026): ele recusa
    peça nova sem dia, formato e título, e por isso do R056 em diante nenhuma
    entrava sozinha. Os dados saem do estado e do roteiro. Peça que já existe
    recebe só o status: dia e título mudados na tela do Admin ficam como estão.
  * media_id e publicado_em não passam (a ligação automática do servidor faz).
"""
from __future__ import annotations

import html
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

URL = "https://sizhdcrnfylimhsdfdnf.supabase.co/functions/v1/editorial-ops"
ENV_DO_ADMIN = Path(os.environ.get("DCAL_REPO", r"C:\Users\rodri\dev\docustoaolucro")) / ".env.local"

# Fase do /peca -> (status no Admin, etapa de produção marcada como feita).
# O Admin tem: ideia, roteiro, gravado, editado, programado, publicado.
# Etapas: roteiro, gravacao, edicao, capa, programacao, turbinado, julgamento, fechamento.
FASE_PARA_ADMIN: dict[str, tuple[str, list[str]]] = {
    "brief": ("ideia", []),
    "angulo": ("ideia", []),
    "roteiro_aprovado": ("roteiro", ["roteiro"]),
    "gravada": ("gravado", ["gravacao"]),
    "editada": ("editado", ["edicao", "capa"]),
    "programada": ("programado", ["programacao"]),
    # Publicada: o status vem da ligação automática do post (ig-perfil-sync),
    # que também grava o media_id; aqui só se confirma.
    "publicada": ("publicado", []),
}

TRILHAS_DA_GRADE = ("R", "C")


def _chave() -> str | None:
    if os.environ.get("DCAL_OPS_KEY"):
        return os.environ["DCAL_OPS_KEY"].strip()
    try:
        for linha in ENV_DO_ADMIN.read_text(encoding="utf-8").splitlines():
            if linha.startswith("DCAL_OPS_KEY="):
                return linha.split("=", 1)[1].strip().strip('"').strip("'") or None
    except OSError:
        return None
    return None


def _post(corpo: dict, chave: str) -> dict:
    req = urllib.request.Request(
        URL, data=json.dumps(corpo).encode("utf-8"), method="POST",
        headers={"Content-Type": "application/json", "x-ops-key": chave},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        try:
            return {"ok": False, "erro": f"HTTP {e.code}", "corpo": json.loads(e.read().decode("utf-8") or "{}")}
        except ValueError:
            return {"ok": False, "erro": f"HTTP {e.code}"}


def _titulo(estado: dict, pasta: Path | None) -> str:
    """O título como se lê: o do estado, o do brief ou o do YouTube no roteiro (sem as hashtags)."""
    brief = estado.get("brief") if isinstance(estado.get("brief"), dict) else {}
    for t in (estado.get("titulo"), brief.get("titulo")):
        if str(t or "").strip():
            return str(t).strip()
    for h in sorted(pasta.glob("Reels_*.html")) if pasta else []:
        partes = re.split(r"<h2[^>]*>\s*5\b", h.read_text(encoding="utf-8", errors="ignore"), maxsplit=1)   # seção 5, YouTube
        m = re.search(r"<b>\s*T[íi]tulo[^<]*</b>.*?</p>\s*<p[^>]*>(.*?)</p>", partes[-1], re.S) if len(partes) == 2 else None
        if m:
            return re.sub(r"\s*#\w+", "", html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))).strip()
    return ""


def dados_da_peca(trilha: str, estado: dict, pasta: Path | None) -> tuple[dict, list[str]]:
    """O que o Admin pede para criar a peça, e a lista do que falta."""
    pub = estado.get("publicacao") or {}
    brief = estado.get("brief") if isinstance(estado.get("brief"), dict) else {}
    dados: dict = {}
    data = str(pub.get("data") or brief.get("data") or "")
    if m := re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", data):
        dados["dia"] = data
    elif m := re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", data):
        dados["dia"] = f"{m[3]}-{m[2]}-{m[1]}"
    if m := re.fullmatch(r"(\d{1,2})(?:[:h](\d{2})?)?", str(pub.get("hora") or "").strip()):
        dados["hora"] = f"{int(m[1]):02d}:{m[2] or '00'}"
    papel = str(brief.get("formato") or "").lower()
    dados["formato"] = ("carrossel" if trilha == "C" else "reel_aula" if "aula" in papel
                        else "reel_noticia" if "notícia" in papel else "reel_descoberta")
    if titulo := _titulo(estado, pasta):
        dados["titulo"] = titulo
    falta = [nome for campo, nome in (("dia", "a data"), ("titulo", "o título")) if campo not in dados]
    return dados, falta


def avisar_fase(codigo: str, trilha: str, fase: str, estado: dict | None = None, pasta: Path | None = None) -> dict:
    """Manda o status (e as etapas feitas) da peça ao Admin. Devolve o que
    aconteceu, para o /peca mostrar; nunca levanta exceção."""
    if trilha not in TRILHAS_DA_GRADE:
        return {"admin": "fora da grade editorial (anúncio): nada enviado"}
    if fase not in FASE_PARA_ADMIN:
        return {"admin": f"fase {fase} sem correspondente no Admin: nada enviado"}
    chave = _chave()
    if not chave:
        return {"admin": "sem DCAL_OPS_KEY (nem no ambiente, nem no .env.local do docustoaolucro): o Admin não foi avisado"}
    status, etapas = FASE_PARA_ADMIN[fase]
    try:
        r = _post({"acao": "peca", "peca": {"codigo": codigo, "status": status}}, chave)
        if estado and "peça nova" in str((r.get("corpo") or {}).get("erro", "")):
            dados, falta = dados_da_peca(trilha, estado, pasta)
            if falta:
                return {"admin": f"peça ainda não cadastrada no Admin: falta {' e '.join(falta)} no estado "
                                 "(--set titulo=\"...\" e --set publicacao.data=AAAA-MM-DD); entra na próxima fase"}
            r = _post({"acao": "peca", "peca": {"codigo": codigo, "status": status, **dados}}, chave)
            # a peça acabou de nascer lá: as etapas das fases que ela já passou entram junto
            passadas = {h.get("fase") for h in estado.get("historico", [])}
            etapas = [e for f, (_, es) in FASE_PARA_ADMIN.items() if f in passadas or f == fase for e in es]
        resultado = {"admin": "avisado" if r.get("ok", True) and not r.get("erro") else "recusou", "status": status, "resposta": r}
        for etapa in etapas:
            re_ = _post({"acao": "etapa", "codigo": codigo, "etapa": etapa, "feito": True}, chave)
            resultado.setdefault("etapas", []).append({"etapa": etapa, "ok": bool(re_.get("ok", True)) and not re_.get("erro"), "resposta": re_})
        return resultado
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return {"admin": f"sem conexão com o Admin ({e}); o estado local foi gravado"}
