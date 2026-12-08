"""Atualiza o Quadro.html da Fábrica de Conteúdo lendo as pastas.

Uso:  python3 atualizar_quadro.py "<caminho da Fábrica>"
(no Windows, se python3 não existir:  py -3 atualizar_quadro.py "<caminho>")

Lê 3. Peças-filhas (A fazer, Prontos, Publicados) e 1. Matéria-prima, monta a
foto dos dados e troca só o bloco <script id="dados"> do Quadro.html. Se o
Quadro.html não existir, copia o modelo desta skill. Usa só a biblioteca padrão.
"""
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

COLUNAS = ["A fazer", "Prontos", "Publicados"]
SECOES_ORG = ["Roteiro", "Legenda"]
SECOES_ADS = ["Roteiro", "Texto principal", "Título", "Descrição"]
MODELO = Path(__file__).resolve().parent.parent / "quadro.html"


def ler_texto(caminho):
    try:
        return caminho.read_text(encoding="utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    except (OSError, UnicodeDecodeError):
        return ""


def ler_post(md, nome_pasta, coluna):
    linhas = md.split("\n")

    def campo(n):
        m = re.search(r"^- " + re.escape(n) + r":\s*(.*)$", md, re.M)
        return m.group(1).strip() if m else ""

    def secao(n):
        try:
            i = next(k for k, l in enumerate(linhas) if l.strip() == "## " + n)
        except StopIteration:
            return ""
        fim = next((k for k in range(i + 1, len(linhas)) if linhas[k].startswith("## ")), len(linhas))
        return "\n".join(linhas[i + 1:fim]).strip()

    t = re.search(r"^# (.*)$", md, re.M)
    titulo = t.group(1) if t else ""
    numero = campo("Número")
    if not numero:
        m = re.match(r"^(ORG|ADS) \d+", nome_pasta)
        numero = m.group(0) if m else ""
    tipo = "ads" if numero.startswith("ADS") else "org"
    mae = campo("Texto-mãe")
    return {
        "pasta": nome_pasta,
        "coluna": coluna,
        "numero": numero,
        "tipo": tipo,
        "formato": campo("Formato"),
        "gancho": re.sub(r"^(ORG|ADS) \d+\s*·\s*", "", titulo),
        "familia": "Sem texto-mãe" if not mae or re.search(r"post direto", mae, re.I) else mae,
        "angulo": re.sub(r"\s*\(.*\)$", "", campo("Ângulo")),
        "objetivo": campo("Objetivo"),
        "referencia": campo("Referência"),
        "secoes": {n: secao(n) for n in (SECOES_ADS if tipo == "ads" else SECOES_ORG)},
    }


def chave_numero(p):
    m = re.match(r"(ORG|ADS) (\d+)", p["numero"])
    return (m.group(1), int(m.group(2))) if m else ("ZZZ", 0)


def main():
    if len(sys.argv) < 2:
        sys.exit("Informe o caminho da Fábrica de Conteúdo.")
    raiz = Path(sys.argv[1]).expanduser()
    pecas = raiz / "3. Peças-filhas"
    if not pecas.is_dir():
        sys.exit(f"Não achei a pasta 3. Peças-filhas em {raiz}")

    posts = []
    for coluna in COLUNAS:
        c = pecas / coluna
        c.mkdir(exist_ok=True)
        for d in sorted(c.iterdir()):
            if d.is_dir() and not d.name.startswith("."):
                posts.append(ler_post(ler_texto(d / "post.md"), d.name, coluna))
    posts.sort(key=chave_numero)

    ideias = []
    mp = raiz / "1. Matéria-prima"
    if mp.is_dir():
        for f in mp.iterdir():
            if f.is_file() and not f.name.startswith("."):
                n = f.stem
                if n not in ideias:
                    ideias.append(n)
    ideias.sort()

    dados = {"atualizado": date.today().strftime("%d/%m/%Y"), "posts": posts, "ideias": ideias}
    bloco = json.dumps(dados, ensure_ascii=False, indent=2).replace("</", "<\\/")

    quadro = raiz / "Quadro.html"
    if not quadro.exists():
        shutil.copyfile(MODELO, quadro)
    html = quadro.read_text(encoding="utf-8")
    padrao = re.compile(r'(<script id="dados" type="application/json">)([\s\S]*?)(</script>)')
    if not padrao.search(html):
        sys.exit("O Quadro.html não tem o bloco de dados. Copie de novo o quadro.html da skill.")
    html = padrao.sub(lambda m: m.group(1) + "\n" + bloco + "\n" + m.group(3), html, count=1)
    quadro.write_text(html, encoding="utf-8")
    por_coluna = {c: sum(1 for p in posts if p["coluna"] == c) for c in COLUNAS}
    print(f"Quadro atualizado: {len(posts)} posts ({', '.join(f'{v} {k}' for k, v in por_coluna.items())}), {len(ideias)} ideias.")


if __name__ == "__main__":
    main()
