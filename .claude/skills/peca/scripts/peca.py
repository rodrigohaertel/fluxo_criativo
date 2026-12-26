#!/usr/bin/env python3
"""Apoio da skill /peca: brief da peça, estado da pasta e próximos códigos.

Uso:
  py -3 peca.py brief R035 [--diretrizes caminho.html]
      Lê a linha da peça nas Diretrizes do mês (o arquivo mais recente em
      entregas/conteudo-social/Diretrizes_Editoracao_*.html), as peças vizinhas no
      calendário (regra da grade) e os Reels publicados recentes (tema e cor da legenda).
      Carrossel (C012): a mesma linha, mais os carrosséis recentes com o layout de cada um.
      Anúncio (A58) [--briefing caminho.html]: a linha da peça no briefing-{leva}.html mais
      recente de dono-14/entregas/criativos/ e os anúncios recentes (título, nota, Mandala).
      Remarketing (RM001): a linha da peça no briefing-*.html de dono-14/entregas/criativos/RMKT/,
      as outras peças do mesmo briefing e os anúncios recentes da conta.

  py -3 peca.py estado R035 [--nome NomeEmCamelCase] [--renomear NovoNome]
                            [--fase brief] [--brief] [--set chave=valor ...]
      Lê a pasta da peça e a subpasta Edicao/ (o que há dentro e a fase que os arquivos sugerem)
      e o _peca_R035.json, que mora em _estados/ da trilha (reels/_estados/, carrosseis/_estados/,
      criativos/_estados/, criativos/RMKT/_estados/); o antigo, dentro da pasta da peça, é lido e
      migrado na próxima gravação. Reel e anúncio: "fora_do_lugar" lista o que está na raiz além do
      HTML, da capa aprovada e do vídeo aprovado. Com --nome cria a pasta se não existir. Com --fase registra a
      fase no histórico. Com --brief grava o brief das Diretrizes dentro do estado.
      --set aceita chave com ponto (roteiro.nota=9.4) e valor em JSON quando der.

  py -3 peca.py resultados [--trilha R|C|A|RM] [--n 8]
      Conselho versão 4 (18/11/2026): para cada peça, a hipótese, o resultado do 3º e do 7º
      dia, se bateu, o tempo do brief à aprovação (pelo histórico), as versões mostradas e as
      correções do Rodrigo. Lista as peças no ar há 3 ou 7 dias sem leitura e a conta das metas.
      A rodada 0 roda isto antes de propor. O estado recusa --fase programada sem hipotese.texto.

  py -3 peca.py proximo
      Próximo código livre de Reel (R), carrossel (C), estático (E), story (ST), anúncio (A) e
      remarketing (RM), e as peças das Diretrizes que ainda não têm pasta.

  py -3 peca.py registro
      Grava entregas/registro-de-pecas.csv (abre no Excel): uma linha por peça de todas as trilhas,
      com formato, tema, origem (o story que avisa de um carrossel aponta para o C###), número da
      Fábrica, fase, data e hora, hipótese e resultado do 7º dia. Rodar depois de programar ou publicar.

  py -3 peca.py limpar R035 [--apagar] [--trabalho]
      Depois da aprovação do vídeo: lista o que sai da pasta e de Edicao/ (versões anteriores,
      prévias, testes, prévias de capa, cópias de transcrição), o que fica (bruto, final, roteiro,
      capa, telas, legenda, _edicao_*.json, fotos) e, no Reel e no anúncio, o que vai da raiz para
      Edicao/ (na raiz ficam só o HTML, a capa aprovada e o vídeo aprovado). Só apaga e move com
      --apagar; --trabalho remove também a pasta de trabalho da edição no computador.

  py -3 peca.py fechar R035 [--confirmar] [--sem-mover]
      Fase 7. Com a publicação registrada no estado (fase programada ou publicada), manda a
      Edicao/ inteira para a lixeira e move a pasta para Publicados/. Sem --confirmar só lista.

Saída sempre em JSON (UTF-8). Nenhum segredo é lido aqui.
"""
import html as html_mod
import json
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
PRODUTOS = RAIZ / "meus-produtos"
REELS = PRODUTOS / "linha-editorial" / "entregas" / "reels"
CARROSSEIS = PRODUTOS / "linha-editorial" / "entregas" / "carrosseis"
CRIATIVOS = PRODUTOS / "dono-14" / "entregas" / "criativos"
RMKT = CRIATIVOS / "RMKT"
CONTEUDO_SOCIAL = PRODUTOS / "linha-editorial" / "entregas" / "conteudo-social"
# Estático (E###) e Story (ST###) ganharam código próprio em 08/12/2026, a pedido do Rodrigo, para apurar e
# rastrear cada publicação. Story que só avisa de outra peça também leva ST, com "origem" no estado.
ESTATICOS = PRODUTOS / "linha-editorial" / "entregas" / "estaticos"
STORIES = PRODUTOS / "linha-editorial" / "entregas" / "stories"
REGISTRO = PRODUTOS / "linha-editorial" / "entregas" / "registro-de-pecas.csv"
TRILHAS = ("R", "C", "E", "ST", "A", "RM")
NOME_TRILHA = {"R": "Reel", "C": "Carrossel", "E": "Estático", "ST": "Story", "A": "Anúncio", "RM": "Remarketing"}

# "gravada" entrou em 10/11/2026: o Admin tem o status "gravado" e a etapa de gravação.
FASES = ["brief", "angulo", "roteiro_aprovado", "gravada", "editada", "programada", "publicada"]


# ---------------------------------------------------------------- utilidades

def falhar(msg: str) -> None:
    print(json.dumps({"erro": msg}, ensure_ascii=False, indent=2))
    sys.exit(1)


def normalizar(codigo: str) -> str:
    """R35 -> R035, c12 -> C012, e1 -> E001, st4 -> ST004, a58 -> A58, rm1 -> RM001."""
    m = re.fullmatch(r"\s*([Rr][Mm]|[Ss][Tt]|[RrCcAaEe])\s*(\d{1,3})\s*", codigo or "")
    if not m:
        falhar(f"Não entendi o código da peça: {codigo!r}. Esperado R035, C012, E001, ST004, A58 ou RM001.")
    letra, num = m.group(1).upper(), int(m.group(2))
    return f"{letra}{num:03d}" if letra in ("R", "C", "E", "ST", "RM") else f"{letra}{num:02d}"


def trilha(codigo: str) -> str:
    """R, C, E, ST, A ou RM (o remarketing começa com R, então não dá para ler só a primeira letra)."""
    if codigo.startswith("RM"):
        return "RM"
    if codigo.startswith("ST"):
        return "ST"
    return codigo[0]


def numero(codigo: str) -> int:
    return int(re.sub(r"^\D+", "", codigo))


def limpar(texto: str) -> str:
    texto = re.sub(r"<br\s*/?>", " ", texto)
    texto = re.sub(r"<[^>]+>", " ", texto)
    texto = html_mod.unescape(texto)
    return re.sub(r"\s+", " ", texto).strip()


def ler(caminho: Path) -> str:
    return caminho.read_text(encoding="utf-8", errors="replace")


def bases(letra: str):
    if letra == "R":
        return [REELS, REELS / "Publicados"]
    if letra == "C":
        return [CARROSSEIS, CARROSSEIS / "Publicados"]
    if letra == "RM":
        return [RMKT, RMKT / "Publicados"]
    if letra == "E":
        return [ESTATICOS, ESTATICOS / "Publicados"]
    if letra == "ST":
        return [STORIES, STORIES / "Publicados"]
    return [CRIATIVOS, CRIATIVOS / "Publicados"]


# Regra do Rodrigo de 23/11/2026. Antes da publicação, a pasta do Reel e do anúncio fica só com três arquivos:
# o HTML do planejamento, a capa aprovada (CAPA_*.png) e o vídeo aprovado (*_editado.mp4). Todo o resto vai
# para a subpasta Edicao/, que vai para a lixeira depois da publicação (peca.py fechar). O estado da /peca
# guarda a hipótese e as leituras do 3º e do 7º dia, que vêm depois da publicação: por isso ele mora numa
# pasta central da trilha, _estados/, e nunca na pasta da peça nem em Edicao/.
EDICAO = "Edicao"
ESTADOS = "_estados"


def pasta_estados(letra: str) -> Path:
    return bases(letra)[0] / ESTADOS


def arquivo_estado(codigo: str) -> Path:
    """Onde o estado da peça mora: {base da trilha}/_estados/_peca_{codigo}.json."""
    return pasta_estados(trilha(codigo)) / f"_peca_{codigo}.json"


def estado_antigo(codigo: str, pasta):
    """Estado no lugar antigo (dentro da pasta da peça ou de Edicao/), de antes de 23/11/2026."""
    if pasta is None:
        return None
    for d in (pasta, pasta / EDICAO):
        arq = d / f"_peca_{codigo}.json"
        if arq.exists():
            return arq
    return None


def ler_estado(codigo: str, pasta):
    """Lê o estado central; sem ele, o antigo da pasta da peça. Devolve (estado, arquivo lido ou None)."""
    for arq in (arquivo_estado(codigo), estado_antigo(codigo, pasta)):
        if arq and arq.exists():
            try:
                return json.loads(ler(arq)), arq
            except ValueError:
                return {"aviso": "estado anterior ilegível, recomeçado"}, arq
    return {}, None


def gravar_estado(codigo: str, pasta, estado: dict) -> Path:
    """Grava no _estados/ central e apaga o estado antigo da pasta da peça, se houver (migração)."""
    destino = arquivo_estado(codigo)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    antigo = estado_antigo(codigo, pasta)
    if antigo and antigo.resolve() != destino.resolve():
        antigo.unlink()
    return destino


def arquivos_da_peca(pasta: Path):
    """Arquivos da pasta da peça e da subpasta Edicao/ (peça antiga: tudo na raiz)."""
    arqs = [f for f in pasta.iterdir() if f.is_file()]
    if (pasta / EDICAO).is_dir():
        arqs += [f for f in (pasta / EDICAO).iterdir() if f.is_file()]
    return arqs


def glob_peca(pasta: Path, padrao: str):
    """Arquivos de um padrão em Edicao/ e na pasta da peça (Edicao/ primeiro)."""
    saida = []
    for d in (pasta / EDICAO, pasta):
        if d.is_dir():
            saida += sorted(d.glob(padrao))
    return saida


def fica_na_raiz(f: Path, codigo: str) -> bool:
    """Os três arquivos que ficam na pasta do Reel ou do anúncio antes da publicação."""
    n, low = f.name, f.name.lower()
    roteiro = f.suffix.lower() == ".html" and not n.startswith("_") and (
        re.match(r"Reels_\d{3}_", n) is not None or "roteiro" in low)
    capa = n.startswith("CAPA_") and f.suffix.lower() in (".png", ".jpg", ".jpeg")
    final = re.match(rf"{re.escape(codigo)}(?:[VH]|_G\d)?_editado\.(mp4|mov)$", n, re.I) is not None   # _G1 a _G3: as versões por gancho do anúncio
    return roteiro or capa or final


def pasta_bate(nome: str, codigo: str) -> bool:
    letra, num = trilha(codigo), numero(codigo)
    if letra == "RM":
        return re.match(rf"RM0*{num}\b", nome) is not None
    if letra == "R":
        return re.match(rf"R0*{num}\b", nome) is not None
    if letra == "E":
        return re.match(rf"E0*{num}\b", nome) is not None
    if letra == "ST":
        return re.match(rf"ST0*{num}\b", nome) is not None
    if letra == "C":
        return re.match(rf"Carrossel_0*{num}_", nome) is not None
    # anúncio: "A52 - Mentoria - 9x16" ou faixa "A54 a A57 - Mentoria - 9x16"
    m = re.match(r"A(\d+)\s+a\s+A(\d+)\b", nome)
    if m and int(m.group(1)) <= num <= int(m.group(2)):
        return True
    return re.match(rf"A0*{num}\b", nome) is not None


def achar_pasta(codigo: str):
    # A pasta própria do código vence a pasta de leva ("A54 a A57"): uma peça
    # nova pode reaproveitar um código que estava reservado numa leva suspensa.
    faixa = None
    for base in bases(trilha(codigo)):
        if not base.exists():
            continue
        for d in sorted(base.iterdir()):
            if d.is_dir() and d.name != "Publicados" and pasta_bate(d.name, codigo):
                if re.match(r"A\d+\s+a\s+A\d+\b", d.name):
                    faixa = faixa or d
                    continue
                return d
    if faixa:
        return faixa
    return None


def maior_numero(letra: str) -> int:
    maior = 0
    for base in bases(letra):
        if not base.exists():
            continue
        for d in base.iterdir():
            if not d.is_dir():
                continue
            if letra == "RM":
                m = re.match(r"RM(\d{3})\b", d.name)
            elif letra == "R":
                m = re.match(r"R(\d{3})\b", d.name)
            elif letra == "E":
                m = re.match(r"E(\d{3})\b", d.name)
            elif letra == "ST":
                m = re.match(r"ST(\d{3})\b", d.name)
            elif letra == "C":
                m = re.match(r"Carrossel_(\d{3})_", d.name)
            else:
                m = re.match(r"A(\d+)(?:\s+a\s+A(\d+))?\b", d.name)
            if m:
                n = int(m.group(2) or m.group(1)) if letra == "A" else int(m.group(1))
                maior = max(maior, n)
    return maior


# ---------------------------------------------------------------- diretrizes

def arquivo_diretrizes(explicito=None) -> Path:
    if explicito:
        p = Path(explicito)
        if not p.is_absolute():
            p = RAIZ / p
        if not p.exists():
            falhar(f"Arquivo de Diretrizes não encontrado: {p}")
        return p
    candidatos = sorted(CONTEUDO_SOCIAL.glob("Diretrizes_Editoracao_*.html"),
                        key=lambda f: f.stat().st_mtime, reverse=True)
    if not candidatos:
        falhar(f"Nenhum Diretrizes_Editoracao_*.html em {CONTEUDO_SOCIAL}")
    return candidatos[0]


MESES = {"janeiro": 1, "fevereiro": 2, "marco": 3, "março": 3, "abril": 4, "maio": 5, "junho": 6,
         "julho": 7, "agosto": 8, "setembro": 9, "outubro": 10, "novembro": 11, "dezembro": 12}


def ano_do_arquivo(p: Path) -> int:
    m = re.search(r"(20\d{2})", p.name)
    return int(m.group(1)) if m else datetime.now().year


def parse_diretrizes(doc: str, ano: int):
    """Devolve a lista de peças do calendário, na ordem, com a semana de cada uma."""
    pecas, semana = [], ""
    for tr in re.finditer(r"<tr([^>]*)>(.*?)</tr>", doc, flags=re.S):
        attrs, corpo = tr.group(1), tr.group(2)
        if 'class="sem"' in attrs or "colspan" in corpo:
            semana = limpar(corpo)
            continue
        tds = re.findall(r"<td[^>]*>(.*?)</td>", corpo, flags=re.S)
        if len(tds) < 5:
            continue
        pc = re.search(r'<span class="pc">\s*([RCA]\d+)\s*</span>', tds[1])
        if not pc:
            continue
        codigo = normalizar(pc.group(1))
        fmt = re.search(r'<span class="fmt[^"]*">(.*?)</span>', tds[1], flags=re.S)
        titulo = limpar(re.sub(r"<span.*?</span>", "", tds[1], flags=re.S))
        quote = re.search(r'<div class="quote">(.*?)</div>', tds[2], flags=re.S)
        detalhe = limpar(re.sub(r'<div class="quote">.*?</div>', "", tds[2], flags=re.S))
        dia_txt = limpar(tds[0])
        partes = [p.strip() for p in dia_txt.split("·")]
        dia = partes[0] if partes else dia_txt
        hora = partes[1] if len(partes) > 1 else ""
        obs_dia = " · ".join(partes[2:]) if len(partes) > 2 else ""
        data = ""
        md = re.search(r"(\d{1,2})/(\d{1,2})", dia)
        if md:
            data = f"{ano:04d}-{int(md.group(2)):02d}-{int(md.group(1)):02d}"
        pecas.append({
            "codigo": codigo,
            "semana": semana,
            "dia": dia,
            "data": data,
            "hora": hora,
            "obs_dia": obs_dia,
            "formato": limpar(fmt.group(1)) if fmt else "",
            "titulo": titulo,
            "gancho": limpar(quote.group(1)) if quote else "",
            "detalhe": detalhe,
            "fonte": limpar(tds[3]),
            "capa": limpar(tds[4]),
        })
    return pecas


def brief_da_peca(codigo: str, caminho_diretrizes=None):
    arq = arquivo_diretrizes(caminho_diretrizes)
    pecas = parse_diretrizes(ler(arq), ano_do_arquivo(arq))
    idx = next((i for i, p in enumerate(pecas) if p["codigo"] == codigo), None)
    resultado = {"diretrizes": str(arq), "codigo": codigo}
    if idx is None:
        resultado["peca"] = None
        resultado["aviso"] = (f"{codigo} não está nas Diretrizes {arq.name}. Perguntar ao Rodrigo o papel "
                              "do dia (descoberta, aula, notícia) e a data.")
        return resultado, pecas
    resultado["peca"] = pecas[idx]
    anteriores = [p for p in pecas[:idx]][-3:]
    seguintes = [p for p in pecas[idx + 1:]][:2]
    chave = lambda p: {k: p[k] for k in ("codigo", "dia", "hora", "formato", "titulo", "capa")}
    resultado["vizinhas"] = {"antes": [chave(p) for p in anteriores], "depois": [chave(p) for p in seguintes]}
    # regra da grade: as duas publicações anteriores e a seguinte, só pelo tipo de capa.
    # Carrossel entra na grade como capa de número (lâmina 1), pela REGUA-CAPAS-E-GRADE.
    tipo_grade = lambda c: "número (carrossel)" if c.strip().lower() == "carrossel" else c
    tipos = [tipo_grade(p["capa"]) for p in anteriores[-2:]] + ["(esta)"] + [tipo_grade(p["capa"]) for p in seguintes[:1]]
    resultado["grade_em_volta"] = tipos
    resultado["grade_regra"] = ("cada linha de três da grade precisa de pelo menos uma capa de rosto e uma de número, "
                                "e nunca duas iguais lado a lado")
    return resultado, pecas


# ---------------------------------------------------------------- pastas de Reel

def meta_do_roteiro(pasta: Path):
    """Lê do Reels_*.html o essencial: tipo, pilar, publicação, nota, capa."""
    htmls = sorted(pasta.glob("Reels_*.html")) or sorted(pasta.glob("*roteiro*.html"))
    if not htmls:
        return {}
    doc = ler(htmls[0])
    info = {"roteiro": htmls[0].name}
    meta = re.search(r'<div class="meta">(.*?)</div>\s*(?=<(?:div|h2|table|section))', doc, flags=re.S)
    texto_meta = limpar(meta.group(1)) if meta else limpar(doc[:6000])
    for campo in ("Formato", "Tipo", "Publicação", "Pilar", "CTA"):
        m = re.search(rf"{campo}:\s*(.*?)(?=\s(?:Formato|Tipo|Duração|Publicação|Objetivo|Pilar|CTA|De onde vem|Ajuste)\b|$)",
                      texto_meta)
        if m:
            info[campo.lower().replace("ç", "c").replace("ã", "a")] = m.group(1).strip()[:220]
    nota = re.search(r'<div class="nota">.*?(\d{1,2}[,.]\d)\s*/\s*10', doc, flags=re.S)
    if nota:
        info["nota"] = nota.group(1).replace(",", ".")
    tags = re.search(r'<div class="tags">(.*?)</div>', doc, flags=re.S)
    if tags:
        info["tags"] = limpar(tags.group(1))[:200]
    return info


def cor_legenda(pasta: Path):
    for ed in glob_peca(pasta, "_edicao_*.json"):
        try:
            cfg = json.loads(ler(ed))
        except ValueError:
            continue
        if cfg.get("cor_legenda"):
            return cfg["cor_legenda"]
    return None


def inventario(pasta: Path):
    """O que há na pasta de uma peça, pelo nome dos arquivos, somando a subpasta Edicao/.
    Arquivo de Edicao/ aparece como "Edicao/nome"."""
    arqs = arquivos_da_peca(pasta)
    nome = lambda f: f.name if f.parent == pasta else f"{EDICAO}/{f.name}"
    videos = [f for f in arqs if f.suffix.lower() in (".mp4", ".mov")]
    brutos = [nome(f) for f in videos if not f.name.startswith("_") and "editado" not in f.name.lower()
              and not re.search(r"brut[ao]|previa|teste", f.name, re.I)]
    editados = [nome(f) for f in videos if "editado" in f.name.lower() and not f.name.startswith("_")]
    previas = [nome(f) for f in videos if f.name.startswith("_PREVIA")]
    return {
        "roteiro_html": [nome(f) for f in arqs if f.suffix == ".html" and not f.name.startswith("_")
                         and (re.match(r"(Reels|Carrossel)_\d{3}_", f.name) or "roteiro" in f.name.lower())],
        "laminas_png": [nome(f) for f in arqs if re.match(r"Carrossel_\d{3}_.*_\d{2}\.png$", f.name)],
        "fundos": [nome(f) for f in arqs if re.search(r"_fundo_\d+\.(jpg|jpeg|png)$", f.name, re.I)],
        "legenda_txt": [nome(f) for f in arqs if f.name == "legenda.txt"],
        "capa_html": [nome(f) for f in arqs if f.name.startswith("_CAPA_") and f.suffix == ".html"],
        "capa_png": [nome(f) for f in arqs if f.name.startswith("CAPA_") and f.suffix.lower() in (".png", ".jpg", ".jpeg")],
        "telas_html": [nome(f) for f in arqs if f.name.startswith("_TELA") and f.suffix == ".html"],
        "cartoes_png": [nome(f) for f in arqs if f.name.startswith("TELA_") and f.suffix.lower() == ".png"],
        "fotos": [nome(f) for f in arqs if f.suffix.lower() in (".jpg", ".jpeg", ".png")
                  and not f.name.startswith(("CAPA_", "_CAPA_", "TELA_", "_"))],
        "brutos": brutos,
        "editados": editados,
        "previas": previas,
        "edicao_json": [nome(f) for f in arqs if f.name.startswith("_edicao_") and f.suffix == ".json"],
        # estado antigo, ainda dentro da pasta (o atual mora em _estados/; a próxima gravação migra)
        "estado_json": [nome(f) for f in arqs if f.name.startswith("_peca_") and f.suffix == ".json"],
        "edicao_pasta": (pasta / EDICAO).is_dir(),
        "edicao_arquivos": sum(1 for f in arqs if f.parent != pasta),
    }


def fase_pelos_arquivos(pasta, inv) -> str:
    if pasta is None:
        return "sem_pasta"
    if pasta.parent.name == "Publicados":
        return "publicada"
    if inv["editados"]:
        return "editada"
    if inv["brutos"]:
        return "gravada"
    if inv["laminas_png"]:
        return "produzida"   # carrossel com as lâminas exportadas
    if inv["roteiro_html"]:
        return "roteiro"
    return "pasta_vazia"


def publicados_recentes(quantos=8):
    base = REELS / "Publicados"
    if not base.exists():
        return []
    pastas = [d for d in base.iterdir() if d.is_dir() and re.match(r"R\d{3}\b", d.name)]
    pastas.sort(key=lambda d: int(re.match(r"R(\d{3})", d.name).group(1)), reverse=True)
    saida = []
    for d in pastas[:quantos]:
        item = {"codigo": re.match(r"R\d{3}", d.name).group(0), "pasta": d.name}
        item.update(meta_do_roteiro(d))
        item["cor_legenda"] = cor_legenda(d)
        saida.append(item)
    return saida


def em_andamento():
    """Peças R, C, A e RM fora de Publicados, com a fase que os arquivos sugerem."""
    saida = []
    for base, padrao in ((REELS, r"R\d{3}\b"), (CARROSSEIS, r"Carrossel_(\d{3})_"),
                         (CRIATIVOS, r"A\d{2,3}(?:\s+a\s+A\d{2,3})?\b"), (RMKT, r"RM\d{3}\b")):
        if not base.exists():
            continue
        for d in sorted(base.iterdir()):
            m = re.match(padrao, d.name)
            if d.is_dir() and m:
                inv = inventario(d)
                codigo = f"C{m.group(1)}" if base is CARROSSEIS else m.group(0)
                saida.append({"codigo": codigo, "pasta": d.name,
                              "fase_arquivos": fase_pelos_arquivos(d, inv),
                              "estado": arquivo_estado(codigo).exists() or bool(inv["estado_json"])})
    return saida


# ---------------------------------------------------------------- anúncios (trilha A)

ROTULOS_ANUNCIO = ["Produto", "Mandala", "Estrutura de roteiro", "Fase", "Formato", "Conceito nomeado",
                   "Inimigo concreto", "CTA / Botão", "CTA", "Público", "Fonte", "Duração", "Tema único",
                   "O que muda entre as quatro", "Posicionamento"]


def meta_do_anuncio(pasta: Path):
    """Lê do roteiro do anúncio o essencial: título, nota, Mandala, conceito, inimigo, CTA, duração."""
    htmls = sorted(h for h in pasta.glob("*roteiro*.html") if not h.name.startswith("_"))
    if not htmls:
        return {}
    doc = ler(htmls[0])
    info = {"roteiro": htmls[0].name}
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", doc, flags=re.S)
    if h1:
        info["titulo"] = limpar(h1.group(1))[:160]
    nota = (re.search(r'class="score-big"[^>]*>\s*(\d{1,2}[.,]\d)', doc)
            or re.search(r"(\d{1,2}[.,]\d)\s*/\s*10", doc))
    if nota:
        info["nota"] = nota.group(1).replace(",", ".")
    # o .meta tem divs aninhadas: ler até o próximo h2 ou até o scorecard, não até o primeiro </div>
    meta = re.search(r'<div class="meta">(.*?)(?=<h2|<div class="scorecard"|<section)', doc, flags=re.S)
    texto = limpar(meta.group(1)) if meta else limpar(re.sub(r"<(script|style)[^>]*>.*?</\1>", "", doc[:12000], flags=re.S))
    alvo = "|".join(re.escape(r) for r in ROTULOS_ANUNCIO)
    for campo in ("Mandala", "Conceito nomeado", "Inimigo concreto", "CTA / Botão", "Duração", "Formato"):
        m = re.search(rf"{re.escape(campo)}:\s*(.*?)(?=\s(?:{alvo}):|$)", texto)
        if m:
            chave = campo.lower().replace(" / botão", "").replace(" ", "_").replace("ç", "c").replace("ã", "a")
            info[chave] = m.group(1).strip()[:220]
    return info


def anuncios_recentes(quantos=8):
    """Anúncios mais recentes (em andamento e publicados), para não repetir DNA."""
    pastas = []
    for base in (CRIATIVOS, CRIATIVOS / "Publicados"):
        if base.exists():
            pastas += [d for d in base.iterdir() if d.is_dir() and re.match(r"A\d{2,3}\b", d.name)]

    def maior(d):
        m = re.match(r"A(\d+)(?:\s+a\s+A(\d+))?", d.name)
        return int(m.group(2) or m.group(1))
    pastas.sort(key=maior, reverse=True)
    saida = []
    for d in pastas[:quantos]:
        m = re.match(r"A\d+(?:\s+a\s+A\d+)?", d.name)
        item = {"codigo": m.group(0), "pasta": d.name, "publicado": d.parent.name == "Publicados"}
        item.update(meta_do_anuncio(d))
        saida.append(item)
    return saida


def parse_briefing(doc: str):
    """Linhas da tabela de peças de um briefing-{leva}.html (ver roteiro-anuncio.md, seção 6)."""
    pecas = []
    for tr in re.finditer(r"<tr([^>]*)>(.*?)</tr>", doc, flags=re.S):
        corpo = tr.group(2)
        pc = re.search(r'class="pc"[^>]*>\s*(A\d{2,3}|RM\d{3})\s*<', corpo)
        if not pc:
            continue
        tds = re.findall(r"<td[^>]*>(.*?)</td>", corpo, flags=re.S)
        if len(tds) < 3:
            continue
        codigo = normalizar(pc.group(1))
        titulo = re.sub(rf"^{codigo}\s*", "", limpar(tds[0])).strip()
        quote = re.search(r'<div class="quote">(.*?)</div>', tds[2], flags=re.S)
        pecas.append({
            "codigo": codigo,
            "titulo": titulo,
            "angulo": limpar(tds[1]),
            "gancho": limpar(quote.group(1)) if quote else "",
            "detalhe": limpar(re.sub(r'<div class="quote">.*?</div>', "", tds[2], flags=re.S)),
            "fonte": limpar(tds[3]) if len(tds) > 3 else "",
            "teste_capa": limpar(tds[4]) if len(tds) > 4 else "",
        })
    return pecas


def brief_do_anuncio(codigo: str, caminho=None):
    base = RMKT if trilha(codigo) == "RM" else CRIATIVOS
    if caminho:
        arquivos = [Path(caminho) if Path(caminho).is_absolute() else RAIZ / caminho]
    else:
        arquivos = sorted(base.glob("briefing-*.html"), key=lambda f: f.stat().st_mtime, reverse=True)
    resultado = {"codigo": codigo, "briefing": None, "peca": None}
    for arq in arquivos:
        if not arq.exists():
            continue
        pecas = parse_briefing(ler(arq))
        achada = next((p for p in pecas if p["codigo"] == codigo), None)
        if achada:
            resultado["briefing"] = str(arq)
            resultado["peca"] = achada
            resultado["mesma_leva"] = [p for p in pecas if p["codigo"] != codigo]
            break
    if resultado["peca"] is None:
        resultado["aviso"] = (f"{codigo} não está em nenhum briefing-*.html de {base}. Perguntar ao Rodrigo o ângulo "
                              "e a prova da peça (uma pergunta) e seguir; o formato do briefing está em roteiro-anuncio.md, seção 6.")
    return resultado


def brief_qualquer(codigo: str, caminho=None):
    """Brief de qualquer letra: Diretrizes (R e C) ou briefing de leva (A e RM)."""
    if trilha(codigo) in ("A", "RM"):
        return brief_do_anuncio(codigo, caminho)
    resultado, _ = brief_da_peca(codigo, caminho)
    return resultado


def carrosseis_recentes(quantos=6):
    """Carrosséis mais recentes (em andamento e publicados): layout, capa e cor, para a rotação."""
    pastas = []
    for base in (CARROSSEIS, CARROSSEIS / "Publicados"):
        if base.exists():
            pastas += [d for d in base.iterdir() if d.is_dir() and re.match(r"Carrossel_\d{3}_", d.name)]
    pastas.sort(key=lambda d: int(re.match(r"Carrossel_(\d{3})", d.name).group(1)), reverse=True)
    saida = []
    for d in pastas[:quantos]:
        item = {"codigo": f"C{re.match(r'Carrossel_(\d{3})', d.name).group(1)}", "pasta": d.name,
                "publicado": d.parent.name == "Publicados"}
        htmls = [h for h in d.glob("Carrossel_*.html") if not h.name.startswith("_")]
        if htmls:
            doc = ler(htmls[0])
            t = re.search(r"<title>(.*?)</title>", doc, flags=re.S)
            if t:
                item["titulo"] = limpar(t.group(1))
            # o nome do layout fica num comentário do CSS: "/* layout placar: duas colunas... */"
            # (ou, nos antigos, "/* --- Artes 1080 x 1350: layout Caderno do dono --- */")
            lay = re.search(r"/\*[^*]*?\blayout\s+(.+?)\s*\*/", doc, flags=re.S)
            if lay:
                item["layout"] = re.sub(r"[\s\-]+$", "", lay.group(1).strip())[:90]
            capa = re.search(r'<div class="s[^"]*">(.*?)</div>\s*(?=<!--|<div class="s)', doc, flags=re.S)
            if capa:
                item["capa_texto"] = limpar(re.sub(r'<div class="pg">.*?</div>', "", capa.group(1), flags=re.S))[:160]
            cor_capa = re.search(r'<div class="s\s+(esm|creme|terra)', doc)
            if cor_capa:
                item["cor_capa"] = cor_capa.group(1)
            item["laminas"] = len(re.findall(r'<div class="s[\s"]', doc))
            item["com_foto"] = bool(re.search(r"_fundo_0|_foto_capa", doc))
        # o estado da peça (quando ela passou pela /peca) traz linha, tom, layout e fundo escolhidos
        # (em _estados/ desde 23/11/2026; o antigo, dentro da pasta, ainda vale)
        cfg, _ = ler_estado(item["codigo"], d)
        if cfg:
            for k in ("linha", "tom", "fundo"):
                if cfg.get(k):
                    item[k] = cfg[k]
            if cfg.get("layout") and not item.get("layout"):
                item["layout"] = cfg["layout"]
            pub = cfg.get("publicacao") or {}
            if pub.get("data"):
                item["data_publicacao"] = pub["data"]
        saida.append(item)
    return saida


def dica_formato(recentes):
    """Lê a sequência recente (do mais novo ao mais antigo) e diz o que o próximo formato precisa quebrar."""
    if not recentes:
        return None
    seq = [bool(c.get("com_foto")) for c in recentes[:3]]
    layouts = [c.get("layout") for c in recentes[:3] if c.get("layout")]
    linhas = [c.get("linha") for c in recentes[:3] if c.get("linha")]
    dica = []
    if len(seq) >= 2 and all(seq[:3]):
        dica.append("os últimos carrosséis têm foto: propor pelo menos um caminho só em tipografia e cor")
    elif len(seq) >= 2 and not any(seq[:3]):
        dica.append("os últimos carrosséis são sem foto: propor pelo menos um caminho com fotos do Gemini")
    else:
        dica.append("a sequência recente alterna foto e tipografia: manter a alternância")
    if layouts:
        dica.append("layouts a não repetir: " + "; ".join(l.split(":")[0] for l in layouts))
    if linhas:
        dica.append("linhas recentes: " + ", ".join(linhas))
    return dica


# ---------------------------------------------------------------- comandos

def cmd_brief(args):
    codigo = normalizar(args[0] if args else "")
    caminho = None
    for flag in ("--diretrizes", "--briefing"):
        if flag in args:
            caminho = args[args.index(flag) + 1]
    resultado = brief_qualquer(codigo, caminho)
    pasta = achar_pasta(codigo)
    resultado["pasta_existente"] = str(pasta) if pasta else None
    resultado["em_andamento"] = em_andamento()
    if trilha(codigo) == "RM":
        resultado["anuncios_recentes"] = anuncios_recentes()
    elif codigo[0] == "R":
        resultado["publicados_recentes"] = publicados_recentes()
        cores = [p["cor_legenda"] for p in resultado["publicados_recentes"] if p.get("cor_legenda")]
        resultado["cores_legenda_a_evitar"] = cores[:2]
    elif codigo[0] == "C":
        resultado["carrosseis_recentes"] = carrosseis_recentes()
        resultado["sequencia_recente"] = [
            {k: c.get(k) for k in ("codigo", "layout", "com_foto", "linha", "tom", "publicado", "data_publicacao")}
            for c in resultado["carrosseis_recentes"]]
        resultado["layouts_a_evitar"] = [c["layout"] for c in resultado["carrosseis_recentes"] if c.get("layout")][:3]
        resultado["dica_formato"] = dica_formato(resultado["carrosseis_recentes"])
    elif codigo[0] == "A":
        resultado["anuncios_recentes"] = anuncios_recentes()
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


def atribuir(dic: dict, chave: str, valor):
    partes = chave.split(".")
    for p in partes[:-1]:
        dic = dic.setdefault(p, {})
        if not isinstance(dic, dict):
            falhar(f"A chave {chave} atravessa um valor que não é objeto.")
    dic[partes[-1]] = valor


def valor_json(txt: str):
    try:
        return json.loads(txt)
    except ValueError:
        return txt


def cmd_estado(args):
    if not args:
        falhar("Uso: peca.py estado R035 [--nome Nome] [--renomear Novo] [--fase X] [--brief] [--set k=v]")
    codigo = normalizar(args[0])
    letra = trilha(codigo)
    opcoes = args[1:]

    def opcao(flag):
        return opcoes[opcoes.index(flag) + 1] if flag in opcoes else None

    nome, renomear, fase = opcao("--nome"), opcao("--renomear"), opcao("--fase")
    sets = [opcoes[i + 1] for i, a in enumerate(opcoes) if a == "--set" and i + 1 < len(opcoes)]
    gravar_brief = "--brief" in opcoes
    if fase and fase not in FASES:
        falhar(f"Fase desconhecida: {fase}. Fases: {', '.join(FASES)}")

    pasta = achar_pasta(codigo)
    if pasta is None and nome:
        if letra == "R":
            pasta = REELS / f"{codigo} - {nome}"
        elif letra == "C":
            pasta = CARROSSEIS / f"Carrossel_{codigo[1:]}_{nome}"
        elif letra == "RM":
            pasta = RMKT / f"{codigo} - {nome}"
        elif letra == "E":
            pasta = ESTATICOS / f"{codigo} - {nome}"
        elif letra == "ST":
            pasta = STORIES / f"{codigo} - {nome}"
        else:
            pasta = CRIATIVOS / f"{codigo} - {nome}"
        pasta.mkdir(parents=True, exist_ok=True)
    if pasta is not None and renomear:
        if pasta.parent.name == "Publicados":
            falhar("Peça publicada não é renomeada.")
        if letra == "R":
            nova = pasta.parent / f"{codigo} - {renomear}"
        elif letra == "C":
            nova = pasta.parent / f"Carrossel_{codigo[1:]}_{renomear}"
        else:
            nova = pasta.parent / f"{codigo} - {renomear}"
        if nova.exists():
            falhar(f"Já existe {nova.name}.")
        pasta.rename(nova)
        pasta = nova

    # o estado mora em {base da trilha}/_estados/ (23/11/2026); o antigo, na pasta da peça, é lido e
    # migrado na próxima gravação
    estado, estado_lido = ler_estado(codigo, pasta)
    estado_arq = estado_lido

    mudou = False
    aviso_admin = None
    if pasta is not None and (fase or sets or gravar_brief or nome or renomear):
        estado.setdefault("codigo", codigo)
        estado.setdefault("trilha", letra)
        estado["pasta"] = str(pasta.relative_to(RAIZ)).replace("\\", "/")
        estado["nome"] = re.sub(r"^(RM\d{3} - |R\d{3} - |Carrossel_\d{3}_|A\d+ - )", "", pasta.name)
        estado.setdefault("historico", [])
        if fase:
            estado["fase"] = fase
            estado["historico"].append({"fase": fase, "em": datetime.now().strftime("%Y-%m-%dT%H:%M:%S")})
        if gravar_brief:
            resultado = brief_qualquer(codigo)
            estado["brief"] = resultado.get("peca") or {"aviso": resultado.get("aviso", "")}
            if resultado.get("grade_em_volta"):
                estado["grade_em_volta"] = resultado["grade_em_volta"]
        for item in sets:
            if "=" not in item:
                falhar(f"--set espera chave=valor, recebi {item!r}")
            k, v = item.split("=", 1)
            atribuir(estado, k.strip(), valor_json(v.strip()))
        # Conselho versão 4 (18/11/2026): nenhuma peça é programada sem a hipótese escrita.
        if fase == "programada" and not str((estado.get("hipotese") or {}).get("texto", "")).strip():
            falhar("A peça não vai para 'programada' sem a hipótese (conselho, seção 12). "
                   "Grave junto: --set hipotese.texto=\"o que deve trazer e por quê\" "
                   "--set hipotese.metrica=custo_por_seguidor|salvamentos|cpl_perfil|sessoes --set hipotese.alvo=...")
        estado["atualizado_em"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        estado_arq = gravar_estado(codigo, pasta, estado)
        mudou = True
        # O Admin do docustoaolucro é a fonte da programação (06/11/2026): a fase
        # nova vira o status da peça lá. Falha nunca derruba o /peca.
        if fase:
            from admin_dcal import avisar_fase
            aviso_admin = avisar_fase(codigo, letra, fase, estado, pasta)

    inv = inventario(pasta) if pasta else {}
    saida = {
        "codigo": codigo,
        "trilha": letra,
        "pasta": str(pasta) if pasta else None,
        "publicada": bool(pasta and pasta.parent.name == "Publicados"),
        "fase_arquivos": fase_pelos_arquivos(pasta, inv) if pasta else "sem_pasta",
        "fase_registrada": estado.get("fase"),
        "arquivos": inv,
        "estado_arquivo": str(estado_arq) if estado_arq else str(arquivo_estado(codigo)),
        "estado_no_lugar_antigo": bool(estado_arq and estado_arq.parent.name != ESTADOS),
        "estado": estado if estado else None,
        "estado_gravado_agora": mudou,
        "admin": aviso_admin,
    }
    if pasta and letra in ("R", "A", "RM") and pasta.parent.name != "Publicados":
        # regra de 23/11/2026: na raiz só o HTML, a capa aprovada e o vídeo aprovado; o resto vai para Edicao/
        raiz = sorted(f for f in pasta.iterdir() if f.is_file())
        saida["raiz"] = [f.name for f in raiz]
        # o estado antigo não entra aqui: ele é migrado para _estados/ (estado_no_lugar_antigo), não vai para Edicao/
        saida["fora_do_lugar"] = [f.name for f in raiz if not fica_na_raiz(f, codigo) and not f.name.startswith("_peca_")]
    if pasta and letra == "R":
        saida["roteiro_meta"] = meta_do_roteiro(pasta)
        saida["cor_legenda"] = cor_legenda(pasta)
    elif pasta and letra in ("A", "RM"):
        saida["roteiro_meta"] = meta_do_anuncio(pasta)
        saida["cor_legenda"] = cor_legenda(pasta)
    print(json.dumps(saida, ensure_ascii=False, indent=2))


TRABALHO_EDICAO = (Path(os.environ.get("REELS_EDITAR_HOME") or Path(os.environ.get("LOCALAPPDATA", Path.home() / ".cache")) / "reels-editar")) / "trabalho"


def referenciados_na_pasta(pasta: Path, arqs):
    """Nomes de arquivo que o JSON de edição ou os HTML da peça (raiz e Edicao/) usam (ficam sempre)."""
    nomes = {f.name for f in arqs}
    usados = set()
    for ed in glob_peca(pasta, "_edicao_*.json"):
        try:
            cfg = json.loads(ler(ed))
        except ValueError:
            continue

        def coletar(v):
            if isinstance(v, str):
                # o JSON pode guardar o caminho inteiro (com barras de Windows): vale o nome do arquivo
                nome = v.replace("\\", "/").split("/")[-1]
                if nome in nomes:
                    usados.add(nome)
            elif isinstance(v, dict):
                for x in v.values():
                    coletar(x)
            elif isinstance(v, list):
                for x in v:
                    coletar(x)
        coletar(cfg)
    for h in glob_peca(pasta, "*.html"):
        for ref in re.findall(r"""(?:src|href)=["']([^"']+)["']""", ler(h)):
            nome = ref.split("/")[-1].split("?")[0]
            if nome in nomes:
                usados.add(nome)
    return usados


def cmd_limpar(args):
    """Depois da aprovação: lista (e com --apagar executa) a arrumação da pasta da peça.

    Saem (apagados): versões anteriores, prévias, testes, prévias de capa, cópias de transcrição, na raiz e
    em Edicao/, e, com --trabalho, a pasta de trabalho da edição no computador.
    Ficam: o bruto, o vídeo final, o roteiro e os HTML, capa e telas, legenda, o _edicao_*.json (reedição),
    as fotos e tudo que o JSON de edição ou um HTML usa.
    Reel e anúncio (regra de 23/11/2026): do que fica, só o HTML do planejamento, a capa aprovada e o vídeo
    aprovado continuam na raiz; o resto é movido para Edicao/ (vai_para_edicao). O estado antigo, se ainda
    estiver na pasta, é migrado para _estados/ antes.
    """
    if not args:
        falhar("Uso: peca.py limpar R035 [--apagar] [--trabalho]")
    codigo = normalizar(args[0])
    apagar, trabalho = "--apagar" in args, "--trabalho" in args
    pasta = achar_pasta(codigo)
    if pasta is None:
        falhar(f"Pasta do {codigo} não encontrada.")
    regra_tres = trilha(codigo) in ("R", "A", "RM")
    arqs = arquivos_da_peca(pasta)
    usados = referenciados_na_pasta(pasta, arqs)
    rotulo = lambda f: f.name if f.parent == pasta else f"{EDICAO}/{f.name}"
    fica, sai, mover = [], [], []
    for f in arqs:
        n, low = f.name, f.name.lower()
        if n.startswith("_peca_"):
            continue   # estado: mora em _estados/ (o antigo é migrado abaixo), nunca apagado aqui
        final = re.match(rf"{codigo}(?:_G\d)?_editado.*\.mp4$", n, re.I) is not None
        bruto = (f.suffix.lower() in (".mp4", ".mov") and not n.startswith("_") and "editado" not in low
                 and not re.search(r"previa|teste", low))
        sempre = (n in usados or final or bruto or f.suffix.lower() == ".html" or n == "legenda.txt"
                  or n.startswith(("_edicao_", "_CAPA_", "_TELA", "CAPA_", "TELA_")))
        if not sempre and (n.startswith("_") or re.search(r"_previa|_PREVIA|_teste", n)):
            sai.append(f)
            continue
        fica.append(rotulo(f))   # fotos e imagens do celular: nunca se apagam sem pedido
        if regra_tres and f.parent == pasta and not fica_na_raiz(f, codigo):
            mover.append(f)
    tamanho = sum(f.stat().st_size for f in sai)
    pastas_trab = [TRABALHO_EDICAO / c for c in (codigo, codigo + "V", codigo + "H") if (TRABALHO_EDICAO / c).exists()]
    tam_trab = sum(f.stat().st_size for p in pastas_trab for f in p.rglob("*") if f.is_file())
    apagados, movidos, avisos = [], [], []
    if apagar:
        if estado_antigo(codigo, pasta):
            estado, _ = ler_estado(codigo, pasta)
            gravar_estado(codigo, pasta, estado)
            avisos.append(f"estado migrado para {arquivo_estado(codigo)}")
        for f in sai:
            f.unlink()
            apagados.append(rotulo(f))
        if mover:
            destino = pasta / EDICAO
            destino.mkdir(exist_ok=True)
            for f in mover:
                if (destino / f.name).exists():
                    avisos.append(f"{f.name} ficou na raiz: já existe um arquivo com esse nome em Edicao/")
                    continue
                shutil.move(str(f), str(destino / f.name))
                movidos.append(f.name)
        if trabalho:
            for p in pastas_trab:
                shutil.rmtree(p, ignore_errors=True)
                apagados.append(str(p))
    print(json.dumps({
        "codigo": codigo,
        "pasta": str(pasta),
        "sai": [rotulo(f) for f in sai],
        "fica": fica,
        "vai_para_edicao": [f.name for f in mover],
        "liberado_mb": round(tamanho / 1e6, 1),
        "trabalho_edicao": [str(p) for p in pastas_trab],
        "trabalho_mb": round(tam_trab / 1e6, 1),
        "apagado": apagar,
        "apagados": apagados,
        "movidos_para_edicao": movidos,
        "avisos": avisos,
        "aviso": None if apagar else ("Nada foi apagado nem movido: rode de novo com --apagar (e --trabalho para a "
                                      "pasta de trabalho) depois do ok do Rodrigo."),
    }, ensure_ascii=False, indent=2))


PUBLICACAO_REGISTRADA = ("programada", "publicada")


def mandar_para_lixeira(alvo: Path) -> str:
    """Manda a pasta para a lixeira (nunca apaga de vez): send2trash, se instalado; no Windows, pelo PowerShell."""
    try:
        from send2trash import send2trash
        send2trash(str(alvo))
        return "send2trash"
    except ImportError:
        pass
    if os.name != "nt":
        falhar("Sem o send2trash instalado (py -3 -m pip install send2trash), a Edicao/ não vai para a lixeira. "
               "Nada foi apagado.")
    import subprocess
    comando = ("Add-Type -AssemblyName Microsoft.VisualBasic; "
               "[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteDirectory($env:PECA_LIXEIRA, "
               "'OnlyErrorDialogs', 'SendToRecycleBin')")
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", comando],
                       env={**os.environ, "PECA_LIXEIRA": str(alvo)}, capture_output=True, text=True)
    if r.returncode != 0 or alvo.exists():
        falhar(f"A Edicao/ não foi para a lixeira: {(r.stderr or r.stdout).strip()[:400]}")
    return "lixeira do Windows (PowerShell)"


def cmd_fechar(args):
    """Fase 7: com a publicação registrada no estado, manda a Edicao/ para a lixeira e move a pasta para Publicados/.

    Sem --confirmar, só lista. Recusa se o estado não estiver na fase programada ou publicada. Com --sem-mover,
    só manda a Edicao/ para a lixeira. O estado continua em _estados/ (as leituras do 3º e do 7º dia entram nele).
    """
    if not args:
        falhar("Uso: peca.py fechar R035 [--confirmar] [--sem-mover]")
    codigo = normalizar(args[0])
    confirmar, sem_mover = "--confirmar" in args, "--sem-mover" in args
    pasta = achar_pasta(codigo)
    if pasta is None:
        falhar(f"Pasta do {codigo} não encontrada.")
    estado, lido = ler_estado(codigo, pasta)
    fase = estado.get("fase")
    registrada = fase in PUBLICACAO_REGISTRADA
    edicao = pasta / EDICAO
    tam = sum(f.stat().st_size for f in edicao.rglob("*") if f.is_file()) if edicao.is_dir() else 0
    ja_publicada = pasta.parent.name == "Publicados"
    leva = re.match(r"A\d+\s+a\s+A\d+\b", pasta.name) is not None  # pasta de leva: não se move por uma peça só
    destino = None if (sem_mover or ja_publicada or leva) else pasta.parent / "Publicados" / pasta.name
    saida = {
        "codigo": codigo,
        "pasta": str(pasta),
        "fase_registrada": fase,
        "publicacao_registrada": registrada,
        "edicao": str(edicao) if edicao.is_dir() else None,
        "edicao_mb": round(tam / 1e6, 1),
        "raiz_fica": sorted(f.name for f in pasta.iterdir() if f.is_file()),
        "mover_para": str(destino) if destino else None,
        "confirmado": confirmar,
    }
    if not confirmar:
        if registrada:
            saida["aviso"] = ("Nada foi feito: com o ok do Rodrigo, rode de novo com --confirmar. A Edicao/ vai para "
                              "a lixeira (dá para restaurar de lá) e a pasta vai para Publicados/.")
        else:
            saida["aviso"] = (f"A publicação não está registrada no estado (fase {fase!r}). Grave a fase programada "
                              "ou publicada antes de fechar.")
        print(json.dumps(saida, ensure_ascii=False, indent=2))
        return
    if not registrada:
        falhar(f"A Edicao/ do {codigo} só vai para a lixeira depois da publicação registrada no estado "
               f"(fase programada ou publicada; está {fase!r}). Nada foi feito.")
    if lido and lido.parent.name != ESTADOS:  # estado antigo dentro da pasta: migrar antes de mexer nela
        gravar_estado(codigo, pasta, estado)
        saida["estado_migrado"] = str(arquivo_estado(codigo))
    if edicao.is_dir():
        saida["lixeira"] = mandar_para_lixeira(edicao)
    if destino:
        if destino.exists():
            falhar(f"Já existe {destino}. A Edicao/ já foi para a lixeira; a pasta não foi movida.")
        destino.parent.mkdir(exist_ok=True)
        shutil.move(str(pasta), str(destino))
        estado["pasta"] = str(destino.relative_to(RAIZ)).replace("\\", "/")
    if not isinstance(estado.get("edicao"), dict):
        estado["edicao"] = {}
    estado["edicao"]["lixeira_em"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    estado["atualizado_em"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    gravar_estado(codigo, destino or pasta, estado)
    saida["pasta_final"] = str(destino or pasta)
    print(json.dumps(saida, ensure_ascii=False, indent=2))


def cmd_proximo(_args):
    saida = {
        "proximo_reel": f"R{maior_numero('R') + 1:03d}",
        "proximo_carrossel": f"C{maior_numero('C') + 1:03d}",
        "proximo_estatico": f"E{maior_numero('E') + 1:03d}",
        "proximo_story": f"ST{maior_numero('ST') + 1:03d}",
        "proximo_anuncio": f"A{maior_numero('A') + 1:02d}",
        "proximo_remarketing": f"RM{maior_numero('RM') + 1:03d}",
        "em_andamento": em_andamento(),
    }
    try:
        arq = arquivo_diretrizes()
        pecas = parse_diretrizes(ler(arq), ano_do_arquivo(arq))
        saida["diretrizes"] = str(arq)
        saida["sem_pasta_nas_diretrizes"] = [
            {k: p[k] for k in ("codigo", "dia", "hora", "formato", "titulo", "capa")}
            for p in pecas if achar_pasta(p["codigo"]) is None
        ]
    except SystemExit:
        saida["diretrizes"] = None
    print(json.dumps(saida, ensure_ascii=False, indent=2))


# ---------------------------------------------------------------- resultados (conselho v4)

INICIO_V4 = "2026-11-19"  # a partir daqui, toda peça publicada precisa do resultado do 7º dia


def _data_iso(txt):
    """Aceita 2026-11-16 ou 16/11/2026 e devolve a data, ou None."""
    if not txt:
        return None
    txt = str(txt).strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(txt[:10], fmt).date()
        except ValueError:
            continue
    return None


def _primeiro(historico, fase):
    for h in historico or []:
        if h.get("fase") == fase:
            try:
                return datetime.strptime(h["em"], "%Y-%m-%dT%H:%M:%S")
            except (KeyError, ValueError):
                return None
    return None


def _linha_resultado(arq: Path, hoje):
    try:
        est = json.loads(ler(arq))
    except ValueError:
        return None
    codigo = est.get("codigo") or arq.stem.replace("_peca_", "")
    pub = est.get("publicacao") or {}
    data_pub = _data_iso(pub.get("data")) if isinstance(pub, dict) else None
    data_pub = data_pub or _data_iso((est.get("brief") or {}).get("data"))
    hist = est.get("historico") or []
    inicio = _primeiro(hist, "brief") or _primeiro(hist, "angulo")
    aprovado = _primeiro(hist, "roteiro_aprovado")
    minutos = round((aprovado - inicio).total_seconds() / 60) if inicio and aprovado and aprovado >= inicio else None
    cons = est.get("conselho") or {}
    hip = est.get("hipotese") or {}
    res = est.get("resultado") or {}
    fase = est.get("fase")
    no_ar = fase in ("programada", "publicada")
    dias = (hoje - data_pub).days if (data_pub and no_ar) else None
    pendente = None
    if dias is not None and dias >= 7 and not res.get("d7"):
        pendente = "ler o 7º dia"
    elif dias is not None and dias >= 3 and not res.get("d3") and not res.get("d7"):
        pendente = "ler o 3º dia"
    return {
        "codigo": codigo,
        "trilha": est.get("trilha") or trilha(codigo),
        "nome": est.get("nome"),
        "fase": fase,
        "no_ar_desde": data_pub.isoformat() if (data_pub and no_ar) else None,
        "dias_no_ar": dias,
        "minutos_brief_a_aprovacao": minutos,
        "versoes_mostradas": cons.get("versoes_mostradas"),
        "intervencoes_rodrigo": cons.get("intervencoes_rodrigo"),
        "conselho_versao": cons.get("versao"),
        "hipotese": hip or None,
        "resultado_d3": res.get("d3"),
        "resultado_d7": res.get("d7"),
        "bateu": res.get("bateu"),
        "licao": res.get("licao"),
        "pendente": pendente,
    }


def cmd_resultados(args):
    """Hipótese e resultado das peças, para a rodada 0 ler antes de propor (conselho, seção 3)."""
    letra = None
    n = 8
    if "--trilha" in args:
        letra = args[args.index("--trilha") + 1].upper()
        if letra not in ("R", "C", "A", "RM"):
            falhar("Trilha: R, C, E, ST, A ou RM.")
    if "--n" in args:
        n = int(args[args.index("--n") + 1])
    hoje = datetime.now().date()
    linhas = []
    # primeiro os estados centrais (_estados/, desde 23/11/2026), depois os antigos dentro das pastas
    arquivos = []
    for l in TRILHAS:
        if pasta_estados(l).is_dir():
            arquivos += sorted(pasta_estados(l).glob("_peca_*.json"))
    for raiz in (REELS, CARROSSEIS, ESTATICOS, STORIES, CRIATIVOS):
        if raiz.exists():
            arquivos += [a for a in raiz.rglob("_peca_*.json") if a.parent.name != ESTADOS]
    for arq in arquivos:
        linha = _linha_resultado(arq, hoje)
        if linha and (letra is None or linha["trilha"] == letra):
            linhas.append(linha)
    vistos = {}
    for l in linhas:  # uma linha por código (cópia antiga em outra pasta não conta duas vezes)
        vistos.setdefault(l["codigo"], l)
    linhas = sorted(vistos.values(), key=lambda l: (l["no_ar_desde"] or "9999", l["codigo"]), reverse=True)
    no_ar = [l for l in linhas if l["no_ar_desde"]]
    em_curso = [l for l in linhas if not l["no_ar_desde"]]
    desde_v4 = [l for l in no_ar if l["no_ar_desde"] >= INICIO_V4 and (l["dias_no_ar"] or 0) >= 7]
    com_d7 = [l for l in desde_v4 if l["resultado_d7"]]
    tempos = [l["minutos_brief_a_aprovacao"] for l in linhas[: n * 2] if l["minutos_brief_a_aprovacao"] is not None]
    interv = [l["intervencoes_rodrigo"] for l in linhas[: n * 2] if isinstance(l["intervencoes_rodrigo"], (int, float))]
    saida = {
        "trilha": letra or "todas",
        "hoje": hoje.isoformat(),
        "pendentes_de_leitura": [{"codigo": l["codigo"], "no_ar_desde": l["no_ar_desde"], "dias_no_ar": l["dias_no_ar"], "falta": l["pendente"]}
                                 for l in no_ar[:3] if l["pendente"]],  # só as três mais recentes: a rodada 0 não vira mutirão
        "metas_v4": {
            "ciclo_fechado": f"{len(com_d7)} de {len(desde_v4)} peças publicadas desde {INICIO_V4} com 7 dias têm o resultado do 7º dia",
            "minutos_brief_a_aprovacao_recentes": tempos[:n],
            "meta_minutos": {"C": 60, "R": 90, "A": 90, "RM": 90}.get(letra) if letra else "C 60, R/A/RM 90",
            "media_intervencoes_recentes": round(sum(interv) / len(interv), 1) if interv else None,
            "meta_intervencoes": 1.5,
        },
        "no_ar": no_ar[:n],
        "em_curso": em_curso,
    }
    print(json.dumps(saida, ensure_ascii=False, indent=2))


def cmd_registro(_args):
    """Uma linha por peça de todas as trilhas, para apurar e rastrear (08/12/2026)."""
    import csv
    linhas = {}
    for l in TRILHAS:
        if not pasta_estados(l).is_dir():
            continue
        for arq in sorted(pasta_estados(l).glob("_peca_*.json")):
            try:
                e = json.loads(ler(arq))
            except ValueError:
                continue
            cod = e.get("codigo") or arq.stem.replace("_peca_", "")
            pub = e.get("publicacao") or {}
            hip = e.get("hipotese") or {}
            res = e.get("resultado") or {}
            d7 = res.get("d7") if isinstance(res, dict) else None
            linhas[cod] = {
                "codigo": cod,
                "formato": NOME_TRILHA.get(trilha(cod), trilha(cod)),
                "nome": e.get("nome", ""),
                "tema": e.get("tema", ""),
                "origem": e.get("origem", ""),
                "fabrica": e.get("fabrica", ""),
                "fase": e.get("fase", ""),
                "data": pub.get("data", ""),
                "hora": pub.get("hora", ""),
                "redes": ", ".join(pub.get("redes", [])) if isinstance(pub.get("redes"), list) else pub.get("redes", ""),
                "hipotese": hip.get("texto", ""),
                "metrica": hip.get("metrica", ""),
                "alvo": hip.get("alvo", ""),
                "resultado_d7": json.dumps(d7, ensure_ascii=False) if isinstance(d7, (dict, list)) else (d7 or ""),
            }
    ordem = sorted(linhas.values(), key=lambda x: (x["data"] or "0000", x["hora"] or "", x["codigo"]), reverse=True)
    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    with REGISTRO.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ordem[0].keys()) if ordem else ["codigo"], delimiter=";")
        w.writeheader()
        w.writerows(ordem)
    contagem = {}
    for x in ordem:
        contagem[x["formato"]] = contagem.get(x["formato"], 0) + 1
    print(json.dumps({"registro": str(REGISTRO), "pecas": len(ordem), "por_formato": contagem}, ensure_ascii=False, indent=2))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    comando, args = sys.argv[1], sys.argv[2:]
    if comando == "brief":
        cmd_brief(args)
    elif comando == "estado":
        cmd_estado(args)
    elif comando == "proximo":
        cmd_proximo(args)
    elif comando == "limpar":
        cmd_limpar(args)
    elif comando == "resultados":
        cmd_resultados(args)
    elif comando == "fechar":
        cmd_fechar(args)
    elif comando == "registro":
        cmd_registro(args)
    else:
        falhar(f"Comando desconhecido: {comando}. Use brief, estado, resultados, proximo, registro, limpar ou fechar.")


if __name__ == "__main__":
    main()
