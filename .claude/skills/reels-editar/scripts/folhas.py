# Folhas de escolha da edição, na ordem que o Rodrigo pediu em 19/11/2026 (R040):
# 1) cor, 2) legenda, 3) capa tirada de um quadro do próprio vídeo, já com a cor escolhida.
# Uso:
#   py -3 folhas.py "pasta do Reel" cores   [--t 12.5] [--rosto 0.50,0.42]
#   py -3 folhas.py "pasta do Reel" legendas --frase "a mais cara no quilo sai mais barata no prato" --chave "mais barata"
#                                            [--dita 3] [--t 12.5] [--cor original+frio] [--anterior contorno:laranja]
#   py -3 folhas.py "pasta do Reel" capa    [--de 70] [--ate 88] [--n 8] [--cor original+frio]
#   py -3 folhas.py "pasta do Reel" capa    --t 83.4 --cor original+frio --salvar     (grava R0XX_foto_capa.jpg)
#   py -3 folhas.py "pasta do Reel" motions                (depois do plano do editar_reel.py, antes da render)
#   py -3 folhas.py "pasta do Reel" mockup  --frase "..." --chave "..." [--de 140] [--ate 161] [--tempos 145.2,148.2,...]
# mockup (R046, 04/12/2026, pedido do Rodrigo): UMA folha só, no lugar das três (cor, legenda e capa). São 10 quadros,
# 5 em cada linha;
# cada um tem uma pose do fim do vídeo, uma cor e uma legenda diferentes, com a cor e a legenda escritas embaixo.
# Ele escolhe cada coisa pelo número do quadro ("Cor 2, Legenda 4, Capa 5"); a pose escolhida é refeita na cor
# escolhida com "capa --t {segundo} --cor {cor} --salvar". O mapa de cada número sai em _mockup_R0XX.json.
# motions (R040, 19/11/2026: "sempre antes de renderizar, um mockup dos motions já no quadro onde serão inseridos"):
# título dos 3 s e cada cartão sobre o quadro real do bruto, no instante em que entram, com a tela dividida e a legenda
# daquele instante (a legenda.ass do plano). Sai _MOTIONS_R0XX.jpg. O zoom não aparece no mockup.
# As folhas vão para a subpasta Edicao/ da peça (regra de 23/11/2026): _CORES_R0XX.jpg, _LEGENDAS_R0XX.jpg,
# _CAPAS_R0XX.jpg, _MOTIONS_R0XX.jpg e a R0XX_foto_capa.jpg. O bruto e o _edicao_R0XX.json são procurados em
# Edicao/ e depois na pasta da peça (peça antiga). A pasta pode ser a da peça ou a própria Edicao/.
# A cor usa os mesmos filtros do editar_reel.py (cor.py) e a legenda o mesmo módulo (legenda_estilos.py).
import argparse, json, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FERR = Path(__file__).resolve().parent
sys.path.insert(0, str(FERR))
from ambiente import FONTES, TRABALHO, achar_na_peca, glob_na_peca, pasta_da_peca, pasta_edicao
import cor as COR
import legenda_estilos as LE
import legenda_hf as LH  # 08/12/2026: os seis estilos animados da HyperFrames
NOME_LEG = lambda e: LE.NOMES.get(e) or LH.NOMES[e]

W, H = 1080, 1920
ap = argparse.ArgumentParser()
ap.add_argument("pasta"); ap.add_argument("folha", choices=["cores", "legendas", "capa", "motions", "mockup"])
ap.add_argument("--t", type=float); ap.add_argument("--rosto", default="0.50,0.42")
ap.add_argument("--frase"); ap.add_argument("--chave", default=""); ap.add_argument("--dita", type=int)
ap.add_argument("--cor", default="original"); ap.add_argument("--anterior", default="")
ap.add_argument("--de", type=float); ap.add_argument("--ate", type=float); ap.add_argument("--n", type=int, default=8)
ap.add_argument("--salvar", action="store_true"); ap.add_argument("--legenda_y", type=int, default=1540)
ap.add_argument("--tempos", default="")  # mockup: os 10 segundos das poses, separados por vírgula
ap.add_argument("--tema", default="auto")  # cor sugerida: "alerta", "dinheiro" ou "auto" (lê a fala)
ap.add_argument("--estilos", default="")  # "estilo:cor,estilo:cor" troca a lista padrão da folha de legendas
a = ap.parse_args()

pasta = pasta_da_peca(a.pasta)
codigo = re.match(r"(RM\d{3}|[RA]\d{2,3})", pasta.name).group(1)
edicao = pasta_edicao(pasta, criar=True)  # destino das folhas e da foto da capa
videos = [v for v in glob_na_peca(pasta, "*.mp4") + glob_na_peca(pasta, "*.mov")
          if not v.name.startswith("_") and "editado" not in v.name.lower()]
if not videos:
    raise SystemExit("SEM_BRUTO: nenhum vídeo bruto em Edicao/ nem na pasta da peça.")
bruto = max(videos, key=lambda v: v.stat().st_size)
arq_edicao = achar_na_peca(f"_edicao_{codigo}.json", pasta)  # Edicao/ primeiro; peça antiga: na raiz
arq_edicao = arq_edicao or next(iter(glob_na_peca(pasta, "_edicao_*.json")), None)  # aula: _edicao_R0XXV.json
trab = TRABALHO / codigo / "folhas"; trab.mkdir(parents=True, exist_ok=True)
dur = float(json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(bruto)],
                                      capture_output=True, text=True).stdout)["format"]["duration"])
FONTE = lambda n: ImageFont.truetype(str(FONTES / "Montserrat-ExtraBold.ttf"), n)


def quadro(t, filtro="", nome="q"):
    saida = trab / f"{nome}.png"
    vf = f"scale={W}:{H}" + ("," + filtro if filtro else "")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(bruto), "-frames:v", "1", "-vf", vf, str(saida)],
                   check=True)
    return saida


def filtro_da_cor(nome, t_ref):
    """'original', 'C', 'nenhuma', com ajustes somados por '+': 'original+frio', 'C+claro'.
    R041 (23/11/2026): a capa saiu com a camisa de outra cor que a do vídeo, porque a cor C era medida aqui em
    quadros do bruto inteiro (inclusive as poses do fim) e com o rosto padrão. Agora: se a render ou o plano já
    gravaram o filtro do vídeo (cor_filtro.json), usa ele; senão mede como o editor, só no trecho da fala e no
    rosto do _edicao (ou do --rosto)."""
    salvo = TRABALHO / codigo / "cor_filtro.json"
    if salvo.exists():
        d = json.loads(salvo.read_text(encoding="utf-8"))
        if d.get("cor") == nome:
            print("cor: o mesmo filtro do vídeo (cor_filtro.json)")
            return d["filtro"]
    base, *ajustes = nome.split("+")
    if base == "nenhuma": f = []
    elif base == "original": f = [COR.ORIGINAL]
    else:  # cor C medida no rosto, em quatro quadros do trecho da fala, como no editar_reel.py
        ed = arq_edicao
        cfg_ed = json.loads(ed.read_text(encoding="utf-8")) if ed else {}
        prep = TRABALHO / codigo / "preparo.json"
        ini = cfg_ed.get("inicio") or (json.loads(prep.read_text(encoding="utf-8")).get("inicio_sugerido", 0) if prep.exists() else 0)
        fim = cfg_ed.get("fim") or dur * 0.7  # sem o JSON, fica fora das poses do fim do take
        qs = [str(quadro(ini + (fim - ini) * fr, nome=f"cor_{k}")) for k, fr in enumerate((0.2, 0.4, 0.6, 0.8))]
        fx, fy = cfg_ed.get("rosto") or [float(v) for v in a.rosto.split(",")]
        cx, cy = fx * W, fy * H
        fc, _ = COR.filtro_cor(qs, (int(cx - 70), int(cy - 200), int(cx + 70), int(cy - 20)))
        f = [fc]
    return ",".join(f + [COR.AJUSTES[x] for x in ajustes])


def rotulo(img, texto, destaque=False):
    d = ImageDraw.Draw(img); f = FONTE(46)
    larg = d.textlength(texto, font=f) + 48
    d.rounded_rectangle((24, 24, 24 + larg, 108), 22, fill=(200, 164, 77) if destaque else (10, 23, 18))
    d.text((48, 38), texto, font=f, fill=(58, 46, 10) if destaque else (246, 231, 196))
    return img


def montar(imgs, saida, colunas=4, escala=0.36, topo=None):
    """topo: linhas de texto numa faixa acima dos quadros (as cores sugeridas, desde 08/12/2026)."""
    w, h = int(W * escala), int(H * escala)
    linhas = (len(imgs) + colunas - 1) // colunas
    alt_topo = (40 + 52 * len(topo)) if topo else 0
    folha = Image.new("RGB", (colunas * w + (colunas + 1) * 16, linhas * h + (linhas + 1) * 16 + alt_topo), (29, 29, 29))
    if topo:
        d = ImageDraw.Draw(folha)
        for k, t in enumerate(topo):
            d.text((24, 22 + 52 * k), t, font=FONTE(36), fill=(232, 193, 90) if k == 0 else (246, 231, 196))
    for k, im in enumerate(imgs):
        folha.paste(im.convert("RGB").resize((w, h), Image.LANCZOS), (16 + (k % colunas) * (w + 16), alt_topo + 16 + (k // colunas) * (h + 16)))
    folha.save(saida, quality=90); print(saida)


t_ref = a.t if a.t is not None else dur * 0.35


def sugestao_cores():
    """Cores da legenda em ordem para este vídeo (cores_sugeridas.py): contraste na faixa da legenda em seis quadros
    do vídeo, cores dos cartões e da capa, cor dos Reels anteriores (--anterior) e o assunto da fala (--tema)."""
    import cores_sugeridas as CS
    filtro = filtro_da_cor("original", t_ref)
    qs = [quadro(dur * f, filtro, nome=f"sug_{k}") for k, f in enumerate((0.12, 0.27, 0.42, 0.57, 0.72, 0.86))]
    cfg_ed = json.loads(arq_edicao.read_text(encoding="utf-8")) if arq_edicao else {}
    imgs_marca = []
    for c in [cfg_ed.get("capa")] + [x.get("arquivo") for x in cfg_ed.get("cartoes", [])]:
        f = achar_na_peca(c, pasta, peca_primeiro=True) if c else None
        if f and f not in imgs_marca: imgs_marca.append(f)
    for f in glob_na_peca(pasta, "CAPA_*.png"):
        if f not in imgs_marca: imgs_marca.append(f)
    anteriores = [x.partition(":")[2] for x in a.anterior.split(",") if ":" in x]
    texto = (a.frase or "") + " " + (a.chave or "")
    fala = TRABALHO / codigo / "palavras.json"
    if fala.exists():
        texto += " " + " ".join(w.get("w") or w.get("t", "") for w in json.loads(fala.read_text(encoding="utf-8")))
    sug = CS.sugerir(qs, (a.legenda_y - 220, a.legenda_y + 30), imgs_marca, anteriores, texto,
                     None if a.tema == "auto" else a.tema)
    (edicao / f"_cores_sugeridas_{codigo}.json").write_text(json.dumps(sug, ensure_ascii=False, indent=1), encoding="utf-8")
    boas = [r["cor"] for r in sug["ranking"] if r["nota"] >= 30][:4] or [r["cor"] for r in sug["ranking"][:3]]
    topo = ["Cores sugeridas para este vídeo:"] + CS.resumo(sug)
    print(chr(10).join(topo))
    return boas, topo

if a.folha == "cores":
    variacoes = [("nenhuma", "1. Bruto, sem nada"), ("original", "2. Padrão atual"), ("original+frio", "3. Mais frio"),
                 ("original+quente", "4. Mais quente"), ("original+claro", "5. Mais claro"),
                 ("original+sobrio", "6. Sóbrio"), ("original+vivo", "7. Mais vivo"), ("C", "8. Cor medida no rosto")]
    imgs = []
    for k, (nome, txt) in enumerate(variacoes):
        im = Image.open(quadro(t_ref, filtro_da_cor(nome, t_ref), nome=f"cor_v{k}"))
        imgs.append(rotulo(im, txt, nome == "original"))
    montar(imgs, edicao / f"_CORES_{codigo}.jpg")
    print(json.dumps({k + 1: n for k, (n, _) in enumerate(variacoes)}, ensure_ascii=False))

elif a.folha == "legendas":
    fundo = quadro(t_ref, filtro_da_cor(a.cor, t_ref), nome="leg_fundo")
    limpa = lambda s: re.sub(r"(?<!\d)[.,]|[.,](?!\d)|[!?]", "", s).upper()
    pal = [limpa(p) for p in a.frase.split()]
    chave_txt = [limpa(p) for p in a.chave.split()]
    chave_k = set()
    if chave_txt:  # todas as palavras do trecho-chave
        for k in range(len(pal) - len(chave_txt) + 1):
            if pal[k:k + len(chave_txt)] == chave_txt: chave_k = set(range(k, k + len(chave_txt))); break
    # a legenda do vídeo vai em blocos curtos: a folha mostra no máximo 5 palavras, em volta do trecho-chave
    if len(pal) > 5:
        c0 = min(chave_k) if chave_k else 0
        ini = max(0, min(c0 - 2, len(pal) - 5))
        frase_orig = a.frase.split()[ini:ini + 5]; pal = pal[ini:ini + 5]
        chave_k = {k - ini for k in chave_k if ini <= k < ini + 5}
    else:
        frase_orig = a.frase.split()
    dita = a.dita if a.dita is not None else (max(chave_k) if chave_k else len(pal) // 2)
    ant_est, _, ant_cor = a.anterior.partition(":")
    # cada estilo com uma cor; nenhuma repete a combinação do Reel anterior
    # 08/12/2026: os seis animados da HyperFrames entram primeiro ("gostei de vários", amostra do A52)
    combos = [("editorial", "amarelo"), ("corre", "vermelho"), ("impacto", "dourado"), ("pilula", "verde"),
              ("cortina", "amarelo"), ("peso", "ciano"), ("palavra", "amarelo"), ("marca", "amarelo"),
              ("sombra", "vermelho"), ("faixa", "dourado"), ("pop", "laranja"), ("caixa", "verde")]
    combos = [(e, c) for e, c in combos if not (e == ant_est and c == ant_cor)][:12]
    combos = [(e, c) for e, c in combos if c != "rosa"]  # 23/11/2026: o Rodrigo nunca usa rosa; não oferecer
    if a.estilos:  # lista própria, "estilo:cor,estilo:cor" (19/11, A57: folha só com os estilos novos)
        combos = [tuple(x.split(":")) for x in a.estilos.split(",")][:12]
        topo = None
    else:  # 08/12/2026: as cores saem da sugestão deste vídeo, as melhores primeiro
        boas, topo = sugestao_cores()
        combos = [(e, boas[k % len(boas)]) for k, (e, _) in enumerate(combos)]
    ts = lambda s: f"0:00:{s:05.2f}"
    cx = LE.Caixa(W, ts)
    fontsdir = FONTES.as_posix().replace(":", "\\:")
    imgs, hf = [], []
    for k, (est, nome_cor) in enumerate(combos):
        corass = LE.CORES[nome_cor]
        if LH.eh_hf(est):  # fotografado depois, todos de uma vez
            hf.append((k, (str(fundo), est, LH.hexcor(corass), frase_orig, chave_k, dita))); imgs.append(None); continue
        e = LE.estilos(corass)[est]
        textos = pal if e[8] else [re.sub(r"(?<!\d)[.,]|[.,](?!\d)|[!?]", "", p).lower() for p in frase_orig]
        if est in ("caixa", "marca"):
            ev = cx.eventos(pal, dita, chave_k, corass, 0, 5, a.legenda_y, est)
        else:
            ev = [f"Dialogue: 0,{ts(0)},{ts(5)},Leg,,0,0,0,,{LE.abre(est)}" + LE.linha(textos, dita, chave_k, corass, est)]
        ass = trab / f"leg_{k}.ass"
        ass.write_text(LE.cabecalho(W, H, est, corass, a.legenda_y) + "\n".join(ev) + "\n", encoding="utf-8")
        saida = trab / f"leg_{k}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(fundo), "-vf", f"subtitles={ass.name}:fontsdir='{fontsdir}'",
                        "-frames:v", "1", str(saida)], check=True, cwd=trab)
        imgs.append(rotulo(Image.open(saida).convert("RGB"), f"{k + 1}. {LE.NOMES[est]}, {nome_cor}"))
    if hf:
        fotos = LH.folha(trab / "leg_hf", [it for _, it in hf], W, H, a.legenda_y)
        for (k, it), f in zip(hf, fotos):
            imgs[k] = rotulo(Image.open(f).convert("RGB"), f"{k + 1}. {LH.NOMES[it[1]]}, {combos[k][1]}")
    montar(imgs, edicao / f"_LEGENDAS_{codigo}.jpg", topo=topo)
    mapa = {str(k + 1): f"{e}:{c}" for k, (e, c) in enumerate(combos)}  # lido também pela pagina_escolhas.py
    (edicao / f"_legendas_{codigo}.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(mapa, ensure_ascii=False))

elif a.folha == "mockup":
    # dez cores (a C fica de fora: no R046 estourou a camisa vermelha e rosou o rosto) e dez legendas
    cores = [("nenhuma", "bruto"), ("original", "padrão"), ("original+frio", "mais frio"), ("original+quente", "mais quente"),
             ("original+claro", "mais claro"), ("original+sobrio", "sóbrio"), ("original+vivo", "mais vivo"),
             ("original+frio+claro", "frio e claro"), ("original+quente+sobrio", "quente e sóbrio"),
             ("original+frio+sobrio", "frio e sóbrio")]
    # 08/12/2026: metade da folha com os estilos animados da HyperFrames
    combos = [("editorial", "amarelo"), ("faixa", "dourado"), ("corre", "vermelho"), ("pop", "laranja"),
              ("impacto", "dourado"), ("caixa", "verde"), ("pilula", "verde"), ("palavra", "amarelo"),
              ("cortina", "amarelo"), ("peso", "ciano"), ("sombra", "dourado"), ("contorno", "laranja"),
              ("aparece", "verde"), ("marca", "laranja")]
    for ant in a.anterior.split(","):  # "--anterior marca:amarelo,bebas:ciano": nada repete os Reels anteriores
        e0, _, c0 = ant.partition(":")
        combos = [(e, c) for e, c in combos if not (e == e0 and c == c0)]
    topo = None
    if a.estilos: combos = [tuple(x.split(":")) for x in a.estilos.split(",")]
    else:  # 08/12/2026: as cores saem da sugestão deste vídeo, as melhores primeiro
        boas, topo = sugestao_cores()
        combos = [(e, boas[k % len(boas)]) for k, (e, _) in enumerate(combos)]
    combos = [(e, c) for e, c in combos if c != "rosa"][:10]
    if a.tempos:
        tempos = [float(x) for x in a.tempos.split(",")][:10]
    else:
        de = a.de if a.de is not None else dur * 0.85
        ate = a.ate if a.ate is not None else dur - 0.3
        tempos = [de + (ate - de) * k / 9 for k in range(10)]
    limpa = lambda s: re.sub(r"(?<!\d)[.,]|[.,](?!\d)|[!?]", "", s).upper()
    pal = [limpa(p) for p in a.frase.split()]
    chave_txt = [limpa(p) for p in a.chave.split()]
    chave_k = set()
    for k in range(len(pal) - len(chave_txt) + 1):
        if chave_txt and pal[k:k + len(chave_txt)] == chave_txt: chave_k = set(range(k, k + len(chave_txt))); break
    frase_orig = a.frase.split()
    if len(pal) > 5:
        c0 = min(chave_k) if chave_k else 0
        ini = max(0, min(c0 - 2, len(pal) - 5))
        frase_orig = frase_orig[ini:ini + 5]; pal = pal[ini:ini + 5]
        chave_k = {k - ini for k in chave_k if ini <= k < ini + 5}
    dita = a.dita if a.dita is not None else (max(chave_k) if chave_k else len(pal) // 2)
    ts = lambda s: f"0:00:{s:05.2f}"
    cx = LE.Caixa(W, ts)
    fontsdir = FONTES.as_posix().replace(":", "\\:")
    imgs, hf = [], []
    for k in range(10):
        (cor_nome, cor_txt), (est, nome_cor) = cores[k], combos[k]
        fundo = quadro(tempos[k], filtro_da_cor(cor_nome, t_ref), nome=f"mock_{k}")
        corass = LE.CORES[nome_cor]
        if LH.eh_hf(est):  # fotografado depois, todos de uma vez
            hf.append((k, (str(fundo), est, LH.hexcor(corass), frase_orig, chave_k, dita)))
            imgs.append(None); continue
        e = LE.estilos(corass)[est]
        textos = pal if e[8] else [re.sub(r"(?<!\d)[.,]|[.,](?!\d)|[!?]", "", p).lower() for p in frase_orig]
        if est in ("caixa", "marca"):
            ev = cx.eventos(pal, dita, chave_k, corass, 0, 5, a.legenda_y, est)
        else:
            ev = [f"Dialogue: 0,{ts(0)},{ts(5)},Leg,,0,0,0,,{LE.abre(est)}" + LE.linha(textos, dita, chave_k, corass, est)]
        ass = trab / f"mock_{k}.ass"
        ass.write_text(LE.cabecalho(W, H, est, corass, a.legenda_y) + "\n".join(ev) + "\n", encoding="utf-8")
        saida = trab / f"mock_{k}_leg.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", fundo.name, "-vf", f"subtitles={ass.name}:fontsdir='{fontsdir}'",
                        "-frames:v", "1", saida.name], check=True, cwd=trab)
        imgs.append(Image.open(saida).convert("RGB"))
    if hf:
        fotos = LH.folha(trab / "mock_hf", [it for _, it in hf], W, H, a.legenda_y)
        for (k, _), f in zip(hf, fotos): imgs[k] = Image.open(f).convert("RGB")
    for k, im in enumerate(imgs):  # número e rótulo de cada quadro
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((30, 30, 170, 170), 30, fill=(10, 23, 18))
        d.text((100, 100), str(k + 1), font=FONTE(96), fill=(246, 231, 196), anchor="mm")
        d.rounded_rectangle((30, 1720, 1050, 1890), 24, fill=(10, 23, 18))
        d.text((60, 1742), f"Cor: {cores[k][1]}", font=FONTE(48), fill=(246, 231, 196))
        d.text((60, 1812), f"Legenda: {NOME_LEG(combos[k][0])}, {combos[k][1]}", font=FONTE(48), fill=(246, 231, 196))
    # duas linhas de 5 (pedido do Rodrigo no R046: em 3 x 3 a folha ficava alta demais no zoom)
    montar(imgs, edicao / f"_MOCKUP_{codigo}.jpg", colunas=5, escala=0.42, topo=topo)
    mapa = {str(k + 1): {"pose": round(tempos[k], 2), "cor": cores[k][0], "legenda": f"{combos[k][0]}:{combos[k][1]}"}
            for k in range(10)}
    (edicao / f"_mockup_{codigo}.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(mapa, ensure_ascii=False))

elif a.folha == "motions":
    if arq_edicao is None: raise SystemExit(f"Não achei o _edicao_{codigo}.json em Edicao/ nem na pasta da peça.")
    cfg = json.load(open(arq_edicao, encoding="utf-8"))
    plano = json.load(open(TRABALHO / codigo / "plano.json", encoding="utf-8"))
    if "trechos" not in plano: raise SystemExit("Rode o plano do editar_reel.py de novo: o plano.json é antigo e não tem os trechos.")
    def no_bruto(tf):  # instante do vídeo final -> instante do bruto
        for a0, b0, o in plano["trechos"]:
            if tf <= o + (b0 - a0): return a0 + max(tf - o, 0)
        return plano["trechos"][-1][1]
    cor_nome = cfg.get("cor", "original") + ("+" + cfg["cor_ajuste"] if cfg.get("cor_ajuste") else "")
    if cor_nome.startswith("C"): cor_nome = "original" + cor_nome[1:]  # a cor C é medida na render; o mockup usa a original
    filtro = filtro_da_cor(cor_nome, t_ref)
    leg = TRABALHO / codigo / "legenda.ass"
    fontsdir = FONTES.as_posix().replace(":", "\\:")
    div_y, topo = int(cfg.get("div_y", 960)), int(cfg.get("div_topo", 420))
    zc = cfg.get("div_cartao", [300, 940]); larg_max = cfg.get("div_cartao_largura", 950)
    def com_legenda(img, tf, nome):
        base = trab / f"{nome}_base.png"; img.convert("RGB").save(base)
        saida = trab / f"{nome}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(base), "-vf",
                        f"setpts=PTS+{tf:.3f}/TB,subtitles='{leg.as_posix().replace(':', chr(92) + ':')}':fontsdir='{fontsdir}'",
                        "-frames:v", "1", str(saida)], check=True)
        return Image.open(saida).convert("RGB")
    imgs = []
    # 1) a capa (primeiro quadro) e 2) o título dos 3 s sobre o vídeo
    capa = achar_na_peca(cfg["capa"], pasta, peca_primeiro=True) if cfg.get("capa") else None  # capa aprovada: pasta da peça
    if capa and capa.exists(): imgs.append(rotulo(Image.open(capa).convert("RGB").resize((W, H)), "Capa, 1º quadro"))
    q = Image.open(quadro(no_bruto(1.0), filtro, nome="mot_titulo")).convert("RGBA")
    tit = TRABALHO / codigo / "titulo.png"
    if tit.exists(): q.alpha_composite(Image.open(tit).convert("RGBA").resize((W, H)))
    imgs.append(rotulo(com_legenda(q, 1.0, "mot_titulo_leg"), "Título, 0 a 3 s"))
    # 3) cada cartão no instante em que entra, na tela dividida
    for k, (c, (t0, t1)) in enumerate(zip(cfg.get("cartoes", []), plano["cartoes"])):
        tf = t0 + 0.25
        fr = Image.open(quadro(no_bruto(tf), filtro, nome=f"mot_{k}")).convert("RGB")
        tela = Image.new("RGBA", (W, H), (10, 23, 18, 255))
        tela.paste(fr.crop((0, topo, W, topo + H - div_y)), (0, div_y))
        card = Image.open(achar_na_peca(c["arquivo"], pasta) or pasta / Path(c["arquivo"]).name).convert("RGBA")
        esc = min(c.get("largura", larg_max) / card.width, (zc[1] - zc[0]) / card.height)
        card = card.resize((round(card.width * esc), round(card.height * esc)), Image.LANCZOS)
        tela.alpha_composite(card, ((W - card.width) // 2, zc[0] + (zc[1] - zc[0] - card.height) // 2))
        imgs.append(rotulo(com_legenda(tela, tf, f"mot_{k}_leg"), f"{k + 3}. em \"{c['palavra']}\", {t0:.1f} s"))
    montar(imgs, edicao / f"_MOTIONS_{codigo}.jpg")

else:  # capa: quadros do fim do vídeo, já com a cor escolhida
    filtro = filtro_da_cor(a.cor, t_ref)
    if a.salvar:
        destino = edicao / f"{codigo}_foto_capa.jpg"
        Image.open(quadro(a.t, filtro, nome="capa_escolhida")).convert("RGB").save(destino, quality=95)
        print(destino)
    else:
        de = a.de if a.de is not None else dur * 0.80
        ate = a.ate if a.ate is not None else dur - 0.3
        tempos = [de + (ate - de) * k / max(a.n - 1, 1) for k in range(a.n)]
        imgs = [rotulo(Image.open(quadro(t, filtro, nome=f"capa_{k}")), f"{k + 1}. {t:.1f} s") for k, t in enumerate(tempos)]
        montar(imgs, edicao / f"_CAPAS_{codigo}.jpg")
        print(json.dumps({k + 1: round(t, 2) for k, t in enumerate(tempos)}))
