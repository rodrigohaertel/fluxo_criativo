#!/usr/bin/env python3
"""Apoio do conselho da /peca (references/conselho.md, versão 5).

Uso:
  py -3 conselho.py falas --trilha R|C|A|RM [--tema "palavras"] [--n 3]
      Falas reais do Rodrigo, como foram ao ar, para a primeira versão nascer da voz dele.
      Reel e carrossel: a fala publicada de cada Reel (bloco versao-publicada; sem ele, a
      legenda .srt da pasta; sem ela, o teleprompter da seção 2). Referências fixas desde
      23/11/2026: os Reels que fazem seguidor (R027, R031, R028, R037, pela mega análise).
      As anti-referências (R018, R039, R033, R038) nunca entram como "parecidas".
      Anúncio e remarketing: a legenda queimada (.srt) dos anúncios publicados (o A39 sempre
      primeiro, porque é o criativo do dinheiro). Depois da referência, as N falas mais
      parecidas com o tema.

  py -3 conselho.py base --tema "palavras" [--n 25] [--fontes S,M] [--arquivos cenas,dores,objecoes,perguntas,mentoria,mganchos,ganchos,prontos]
      Trechos literais de donos da base de conhecimento, os mais ligados ao tema, com código e
      seção. Desde 23/11/2026 as Sessões Estratégicas (S) e a mentoria (M) vêm primeiro;
      áudios (A) e WhatsApp (W) só completam. Com --fontes S,M, só Sessão e mentoria. Traz
      também a versão da base e quantos dias ela tem; acima de 7 dias, um aviso.

  py -3 conselho.py lingua ARQUIVO --trilha R|C|A|RM
      Confere a fala (arquivo .txt; .html vira texto) contra references/lingua-do-dono.json.
      "proibido" reprova; "conferir" só aponta para o guardião. Trecho entre aspas (citação
      literal de dono) nunca reprova: desce para "conferir".

  py -3 conselho.py fontes --trilha R|C|A|RM
      Onde está cada fonte da rodada 0 (desempenho, Urgências Ocultas, base, Mandala), com a
      data do arquivo, para o ângulo nascer do dado e não do trend.

Saída sempre em JSON (UTF-8). Nenhum segredo é lido aqui.
"""
import html as html_mod
import json
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
RAIZ = Path(__file__).resolve().parents[4]
PRODUTOS = RAIZ / "meus-produtos"
LINHA = PRODUTOS / "linha-editorial"
DONO = PRODUTOS / "dono-14"
REELS_PUB = LINHA / "entregas" / "reels" / "Publicados"
CRIATIVOS = DONO / "entregas" / "criativos"
BASE = LINHA / "base-conhecimento"
REGRAS = SKILL / "references" / "lingua-do-dono.json"

ARQUIVOS_BASE = {
    "cenas": "cenas-para-reel.md",
    "dores": "dores-na-voz-do-dono.md",
    "objecoes": "objecoes-e-por-que-nao-fecha.md",
    "perguntas": "perguntas-da-sessao.md",
    "mentoria": "mentoria-antes-e-depois.md",
    "mganchos": "mentoria-ganchos.md",
    "ganchos": "ganchos-consolidados.md",
    "prontos": "ganchos-prontos.md",
}

# Mega análise da linha de 23/11/2026 (meus-produtos/linha-editorial/trafego/analise/).
REFERENCIAS_LINHA = ["R027", "R031", "R028", "R037"]
ANTI_REFERENCIAS_LINHA = ["R018", "R039", "R033", "R038"]

PARADAS = set("""a o as os um uma uns umas de da do das dos e em no na nos nas para por com sem que se
seu sua seus suas ele ela eles elas eu voce voces ao aos mais menos muito pouco ja nao sim
isso isto esse essa este esta mas ou como quando onde qual quem tem ter foi ser sao era
""".split())


# ---------------------------------------------------------------- utilidades

def falhar(msg: str) -> None:
    print(json.dumps({"erro": msg}, ensure_ascii=False, indent=2))
    sys.exit(1)


def sem_acento(t: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn").lower()


def limpar_html(t: str) -> str:
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<br\s*/?>|</p>|</li>|</div>|</h\d>", "\n", t, flags=re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html_mod.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t).strip()


def ler(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig", errors="replace")


def radicais(tema: str):
    """Palavras do tema sem acento, sem palavras vazias, cortadas em 5 letras."""
    palavras = re.findall(r"[a-z0-9]+", sem_acento(tema or ""))
    return sorted({p[:5] for p in palavras if p not in PARADAS and len(p) > 2})


def pontuar(texto: str, rads) -> int:
    if not rads:
        return 0
    tokens = {w[:5] for w in re.findall(r"[a-z0-9]+", sem_acento(texto))}
    return sum(1 for r in rads if r in tokens)


def contar_palavras(t: str) -> int:
    return len(re.findall(r"\w+", t))


def args_opcoes(args, chaves):
    opc, resto = {}, []
    i = 0
    while i < len(args):
        a = args[i]
        if a.startswith("--") and a[2:] in chaves:
            opc[a[2:]] = args[i + 1] if i + 1 < len(args) else ""
            i += 2
        else:
            resto.append(a)
            i += 1
    return opc, resto


def trilha_ok(t: str) -> str:
    t = (t or "").upper()
    if t not in ("R", "C", "A", "RM"):
        falhar("Informe --trilha R, C, A ou RM.")
    return t


# ---------------------------------------------------------------- falas

def fala_do_teleprompter(t: str):
    m = re.search(r'<div class="teleprompter">(.*?)</div>', t, flags=re.S)
    if not m:
        return None
    texto = re.sub(r"\s+", " ", limpar_html(m.group(1))).strip()
    return texto if contar_palavras(texto) > 40 else None


def fala_publicada(pasta: Path, html_path: Path):
    """A fala como foi ao ar: bloco versao-publicada; sem ele, a legenda .srt da pasta (ou de
    Edicao/); sem ela, o teleprompter da seção 2 do roteiro."""
    f = fala_do_reel(html_path)
    if f:
        return f, "versao-publicada"
    for lugar in (pasta, pasta / "Edicao"):
        srts = sorted(lugar.glob("*.srt")) if lugar.exists() else []
        if srts:
            f = fala_do_srt(srts[0])
            if f and contar_palavras(f) > 40:
                return f, "legenda do vídeo (.srt)"
    f = fala_do_teleprompter(ler(html_path))
    if f:
        return f, "teleprompter do roteiro"
    return None, None


def fala_do_reel(html_path: Path):
    t = ler(html_path)
    i = t.find('id="versao-publicada"')
    if i < 0:
        return None
    bloco = t[i:i + 20000]
    fim = re.search(r"O que mudou|Legenda publicada", bloco)
    if fim:
        bloco = bloco[:fim.start()]
    j = bloco.find("Fala publicada")
    trecho = bloco[j:] if j >= 0 else bloco
    italicos = re.findall(r"<i>(.*?)</i>", trecho, flags=re.S)
    if italicos:
        texto = max(italicos, key=len)
    else:
        pars = re.findall(r"<p>(.*?)</p>", trecho, flags=re.S)
        texto = max(pars, key=len) if pars else trecho
    texto = limpar_html(texto).replace("\n", " ")
    return texto if contar_palavras(texto) > 40 else None


def fala_do_srt(srt: Path):
    linhas = [l.strip() for l in ler(srt).splitlines()]
    linhas = [l for l in linhas if l and not re.fullmatch(r"\d+", l) and "-->" not in l]
    texto = re.sub(r"\s+", " ", " ".join(linhas)).strip().lower()
    return texto[:1].upper() + texto[1:] if texto else None


def codigo_da_pasta(nome: str):
    m = re.match(r"(RM\d{3}|R\d{3}|A\d{2,3})", nome)
    return m.group(1) if m else nome


def coletar_falas(trilha: str):
    falas = []
    if trilha in ("R", "C"):
        for pasta in sorted(REELS_PUB.glob("R*")):
            for h in pasta.glob("Reels_*.html"):
                f, fonte = fala_publicada(pasta, h)
                if f:
                    falas.append({"codigo": codigo_da_pasta(pasta.name), "fonte": fonte, "texto": f})
    else:
        for base in (CRIATIVOS / "Publicados", CRIATIVOS / "RMKT" / "Publicados"):
            for pasta in sorted(base.glob("*")):
                srts = sorted(pasta.glob("*.srt"))
                if srts:
                    f = fala_do_srt(srts[0])
                    if f and contar_palavras(f) > 40:
                        falas.append({"codigo": codigo_da_pasta(pasta.name), "fonte": "legenda do vídeo (.srt)", "texto": f})
    for f in falas:
        f["palavras"] = contar_palavras(f["texto"])
    return falas


def cmd_falas(args):
    opc, _ = args_opcoes(args, {"trilha", "tema", "n"})
    trilha = trilha_ok(opc.get("trilha"))
    n = int(opc.get("n", 3))
    # Referências fixas. Linha (desde 23/11/2026, mega análise): os Reels que fazem seguidor
    # mais barato, que abrem com uma coisa do restaurante do dono, com "seu" ou "sua", e
    # deixam uma decisão na mão dele. O R009 saiu: abre com "Se você tem restaurante", que
    # está proibido desde 24/09. Anúncio: A39 (o criativo do dinheiro) e A51 (a fórmula
    # vencedora do caderno do Ultron).
    referencias = REFERENCIAS_LINHA if trilha in ("R", "C") else ["A39", "A51"]
    falas = coletar_falas(trilha)
    if trilha in ("R", "C"):
        # As anti-referências da mega análise nunca entram como modelo.
        falas = [f for f in falas if f["codigo"] not in ANTI_REFERENCIAS_LINHA]
    if trilha in ("R", "C"):
        # Aula longa não serve de modelo para Reel de descoberta nem para carrossel.
        falas = [f for f in falas if f["palavras"] <= 300]
    if not falas:
        falhar("Nenhuma fala publicada encontrada.")
    rads = radicais(opc.get("tema", ""))
    ref = [f for f in falas if f["codigo"] in referencias]
    outras = [f for f in falas if f["codigo"] not in referencias]
    for f in outras:
        f["afinidade"] = pontuar(f["texto"], rads)
    outras.sort(key=lambda f: (f["afinidade"], f["codigo"]), reverse=True)
    saida = {
        "trilha": trilha,
        "referencias": ref,
        "parecidas": outras[:n],
        "total_falas_disponiveis": len(falas),
        "uso": "Escrever a primeira versão no ritmo e no vocabulário destas falas. Copiar o jeito, nunca as frases.",
    }
    if trilha in ("R", "C"):
        saida["nao_copiar"] = {
            "codigos": ANTI_REFERENCIAS_LINHA,
            "por_que": ("Fim do ranking de seguidor (mega análise de 23/11/2026): abrem com a frase de outro dono "
                        "(R018, R039), com jogo abstrato (R033) ou com o trend do dia (R038)."),
        }
    print(json.dumps(saida, ensure_ascii=False, indent=2))


# ---------------------------------------------------------------- base

def versao_da_base():
    readme = BASE / "README.md"
    if not readme.exists():
        return None, None
    m = re.search(r"Vers[aã]o (\d+), de (\d{2}/\d{2}/\d{4})", ler(readme))
    if not m:
        return None, None
    data = datetime.strptime(m.group(2), "%d/%m/%Y")
    return f"v{m.group(1)} de {m.group(2)}", (datetime.now() - data).days


def trechos_do_arquivo(nome_curto: str, arquivo: Path):
    secao = ""
    for linha in ler(arquivo).splitlines():
        if linha.startswith("#"):
            secao = linha.lstrip("# ").strip()
            continue
        l = linha.strip()
        if not l.startswith(("-", "*", "|")) or '"' not in l and "“" not in l:
            continue
        codigos = re.findall(r"\b(S\d{2}|A\d{3}|W\d{2,3}|M\d{2}|D\d{2,3})\b", l)
        if not codigos:
            continue
        texto = re.sub(r"^[-*|]\s*", "", l).strip(" |")
        yield {"arquivo": arquivo.name, "secao": secao, "codigos": sorted(set(codigos)), "texto": texto[:500], "_tipo": nome_curto}


def cmd_base(args):
    opc, _ = args_opcoes(args, {"tema", "n", "arquivos", "fontes"})
    if not opc.get("tema"):
        falhar("Informe --tema com as palavras do assunto da peça.")
    n = int(opc.get("n", 25))
    escolhidos = [a.strip() for a in opc.get("arquivos", "cenas,dores,objecoes,perguntas,mentoria,mganchos").split(",") if a.strip()]
    so_fontes = [f.strip().upper() for f in opc.get("fontes", "").split(",") if f.strip()]
    rads = radicais(opc["tema"])
    achados = []
    for curto in escolhidos:
        nome = ARQUIVOS_BASE.get(curto)
        if not nome or not (BASE / nome).exists():
            continue
        for t in trechos_do_arquivo(curto, BASE / nome):
            t["afinidade"] = pontuar(t["texto"] + " " + t["secao"], rads)
            # Sessão Estratégica (S) e mentoria (M) são a fonte principal desde 23/11/2026.
            t["sessao_ou_mentoria"] = any(c[0] in "SM" for c in t["codigos"])
            if so_fontes and not any(c[0] in so_fontes for c in t["codigos"]):
                continue
            if t["afinidade"]:
                achados.append(t)
    achados.sort(key=lambda t: (t["sessao_ou_mentoria"], t["afinidade"]), reverse=True)
    # no máximo 3 trechos da mesma seção, para a amostra não ficar num território só
    por_secao, final = {}, []
    for t in achados:
        k = (t["arquivo"], t["secao"])
        if por_secao.get(k, 0) >= 3:
            continue
        por_secao[k] = por_secao.get(k, 0) + 1
        t.pop("_tipo", None)
        final.append(t)
        if len(final) >= n:
            break
    versao, dias = versao_da_base()
    saida = {
        "tema": opc["tema"],
        "radicais": rads,
        "base": versao,
        "dias_da_base": dias,
        "aviso": (f"A base tem {dias} dias. Sessões, mentorias e WhatsApp mais novos não estão aqui. "
                  "Propor ao Rodrigo atualizar a base (15 a 20 minutos).") if dias is not None and dias > 7 else None,
        "de_sessao_ou_mentoria": sum(1 for t in final if t["sessao_ou_mentoria"]),
        "uso": ("A cena da peça nasce de um trecho de Sessão (S) ou de mentoria (M), transposta para o "
                "restaurante de quem assiste, em segunda pessoa e no presente. O trecho nunca abre o "
                "Reel como citação (\"um dono me disse\")."),
        "trechos": final,
    }
    print(json.dumps(saida, ensure_ascii=False, indent=2))


# ---------------------------------------------------------------- língua do dono

def dentro_de_aspas(texto: str, pos: int) -> bool:
    antes = texto[:pos]
    retas = antes.count('"') % 2 == 1
    curvas = antes.count("“") > antes.count("”")
    return retas or curvas


def cmd_lingua(args):
    opc, resto = args_opcoes(args, {"trilha"})
    trilha = trilha_ok(opc.get("trilha"))
    if not resto:
        falhar("Informe o arquivo com a fala (.txt).")
    arq = Path(resto[0])
    if not arq.exists():
        falhar(f"Arquivo não encontrado: {arq}")
    texto = ler(arq)
    if arq.suffix.lower() in (".html", ".htm"):
        texto = limpar_html(texto)
    regras = json.loads(ler(REGRAS))["regras"]
    achados = []
    for r in regras:
        if trilha not in r["trilhas"]:
            continue
        for m in re.finditer(r["padrao"], texto, flags=re.I):
            tipo = r["tipo"]
            citacao = dentro_de_aspas(texto, m.start())
            if citacao and tipo == "proibido":
                tipo = "conferir"
            ini, fim = max(0, m.start() - 50), min(len(texto), m.end() + 50)
            achados.append({
                "regra": r["id"],
                "tipo": tipo,
                "achou": m.group(0),
                "trecho": re.sub(r"\s+", " ", texto[ini:fim]).strip(),
                "troca": r["troca"],
                "motivo": r["motivo"],
                "em_citacao": citacao,
            })
    proibidos = [a for a in achados if a["tipo"] == "proibido"]
    saida = {
        "arquivo": str(arq),
        "trilha": trilha,
        "palavras": contar_palavras(texto),
        "aprovado": not proibidos,
        "proibidos": proibidos,
        "conferir": [a for a in achados if a["tipo"] == "conferir"],
        "lembrete": "O que não é troca de palavra (uma promessa só, fio, o qual? de sentido, salário do dono no preço) fica com o guardião.",
    }
    print(json.dumps(saida, ensure_ascii=False, indent=2))


# ---------------------------------------------------------------- fontes da rodada 0

def info(p: Path, papel: str):
    if not p.exists():
        return {"papel": papel, "caminho": str(p.relative_to(RAIZ)), "existe": False}
    data = datetime.fromtimestamp(p.stat().st_mtime)
    return {"papel": papel, "caminho": str(p.relative_to(RAIZ)), "existe": True,
            "atualizado": data.strftime("%d/%m/%Y"), "dias": (datetime.now() - data).days}


def mais_recente(pasta: Path, padrao: str):
    arqs = sorted(pasta.glob(padrao), key=lambda p: p.stat().st_mtime, reverse=True) if pasta.exists() else []
    return arqs[0] if arqs else pasta / padrao


def cmd_fontes(args):
    opc, _ = args_opcoes(args, {"trilha"})
    trilha = trilha_ok(opc.get("trilha"))
    skills = RAIZ / ".claude" / "skills"
    fontes = []
    if trilha in ("A", "RM"):
        fontes += [
            info(DONO / "resumo-produto.md", "Quadro, Furadeira, Decorados, as 70 Urgências Ocultas (dores, dúvidas, desejos) e as objeções"),
            info(DONO / "ultron" / "caderno.md", "Desempenho: ficha de A30 a A57 e RM (seção 4), o que vende (5), o que não vende (6), conferência da próxima peça (7)"),
            info(DONO / "trafego" / "reguas-criativos.md", "Régua de veredito (o Jarvis vale por cima dela)"),
            info(skills / "mandala-de-anuncios" / "SKILL.md", "Os 18 tipos da Mandala e os 3 extras"),
            info(skills / "anuncios-video" / "SKILL.md", "Estrutura e tempos do anúncio em vídeo"),
            info(DONO / "entregas" / "criativos" / "conselho-donos-reais.md", "Quem compra, quem não compra e quem não marca (seções 1 a 4)"),
        ]
    else:
        fontes += [
            info(LINHA / "resumo-produto.md", "Quadro, Furadeira, Decorados e as 70 Urgências Ocultas da Linha Editorial"),
            info(mais_recente(LINHA / "trafego" / "analise" / "perfil-diario", "*.md"), "Desempenho do perfil: relatório diário mais recente (seguidor, salvamento, alcance por peça)"),
            info(mais_recente(LINHA / "trafego" / "analise", "mega-analise-*.html"), "Leitura por formato: o que faz seguidor e o que faz salvamento"),
            info(skills / "conteudo" / "SKILL.md", "Formatos de Reels e carrosséis, ganchos que funcionam e os que são clichê"),
            info(skills / "mandala-de-anuncios" / "SKILL.md", "Os 18 tipos da Mandala, para diferenciar a peça das vizinhas"),
        ]
    for curto, nome in ARQUIVOS_BASE.items():
        fontes.append(info(BASE / nome, f"Base de conhecimento ({curto}): falas literais de donos"))
    versao, dias = versao_da_base()
    saida = {
        "trilha": trilha,
        "base": versao,
        "dias_da_base": dias,
        "fontes": fontes,
        "antes_de_tudo": f"py -3 .claude/skills/peca/scripts/peca.py resultados --trilha {trilha}: o que as últimas peças deram contra a hipótese delas (conselho, seção 3).",
        "fora_da_rodada_0": ("Os trends do dia (linha-editorial/trends/) não entram, nem como porta. Notícia só quando "
                             "muda a rotina da cozinha do dono com data marcada e vira uma decisão dele (6x1, escala); "
                             "notícia sobre a empresa de outro (promoção de aplicativo, imposto da cervejaria) fica fora."),
        "fonte_principal": ("Linha editorial (23/11/2026): as Urgências Ocultas e os Desejos do resumo, mais as Sessões "
                            "Estratégicas (S) e a mentoria (M) da base. Use conselho.py base --tema \"...\" --fontes S,M."),
    }
    print(json.dumps(saida, ensure_ascii=False, indent=2))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    comando, args = sys.argv[1], sys.argv[2:]
    acoes = {"falas": cmd_falas, "base": cmd_base, "lingua": cmd_lingua, "fontes": cmd_fontes}
    if comando not in acoes:
        falhar(f"Comando desconhecido: {comando}. Use falas, base, lingua ou fontes.")
    acoes[comando](args)


if __name__ == "__main__":
    main()
