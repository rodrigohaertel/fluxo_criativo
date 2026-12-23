# Página de escolhas: o Rodrigo vê, ouve e clica, em vez de responder no chat (padrão desde 19/12/2026, R057:
# "ficou bem melhor, vamos manter isso como novo padrão"). Vale para todo vídeo: Reel (R), anúncio (A) e remarketing (RM).
#
# Uso:  py -3 pagina_escolhas.py "pasta da peça" [_escolhas_R0XX.json]
# Lê o JSON (em Edicao/), prepara as mídias leves e grava Edicao/aprovacao/ (rodada 1) ou Edicao/aprovacao2/ (rodada 2):
# index.html, as mídias e _publicar.json, a lista pronta para o publish_files. Formato e exemplos: references/pagina-de-escolhas.md.
# Roda no máximo dois vídeos por vez.
import json, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

S = Path(__file__).resolve().parent
sys.path.insert(0, str(S))
from ambiente import TRABALHO, achar_na_peca, codificador_h264, glob_na_peca, pasta_da_peca, pasta_edicao
import legenda_estilos as LE
import legenda_hf as LH

pasta = pasta_da_peca(sys.argv[1]); ED = pasta_edicao(pasta, criar=True)
codigo = re.match(r"(RM\d{3}|[RA]\d{2,3})", pasta.name).group(1)
def arq(nome, raiz=False):
    p = Path(nome)
    p = p if p.is_absolute() else achar_na_peca(nome, pasta, peca_primeiro=raiz)
    if not p or not Path(p).exists(): raise SystemExit(f"Não achei {nome} em Edicao/ nem na pasta da peça.")
    return Path(p)
spec = json.loads(arq(sys.argv[2] if len(sys.argv) > 2 else f"_escolhas_{codigo}.json").read_text(encoding="utf-8"))
rodada = int(spec.get("rodada", 1))
SAI = ED / ("aprovacao" if rodada == 1 else f"aprovacao{rodada}"); SAI.mkdir(exist_ok=True)
for f in SAI.iterdir():
    if f.is_file(): f.unlink()
TR = TRABALHO / codigo
ler = lambda p: json.loads(p.read_text(encoding="utf-8")) if p and p.exists() else {}
filtro = ler(TR / "cor_filtro.json").get("filtro", "")
videos = [v for v in glob_na_peca(pasta, "*.mp4") + glob_na_peca(pasta, "*.mov") if not v.name.startswith("_") and "editado" not in v.name.lower()]
bruto = max(videos, key=lambda v: v.stat().st_size) if videos else None
fila = []  # vídeos, gerados no fim em até dois por vez
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
def foto(im, nome, larg=540):
    im = im.convert("RGB")
    if im.width > larg: im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
    im.save(SAI / nome, quality=89); return nome
def som(origem, de, ate, nome):
    ff("-ss", de, "-t", ate - de, "-i", origem, "-ac", 1, "-b:a", "128k", SAI / nome); return nome

def video(v, nome):
    """v: {"arquivo"} (vídeo pronto), {"de","ate"} (trecho do bruto) ou {"trechos": [[a,b],...]}; "audio" troca o som; "poster" em segundos."""
    cods = codificador_h264("previa"); saida = SAI / nome
    if "arquivo" in v:
        ent = arq(v["arquivo"], raiz=True); partes = [[v.get("de", 0), v.get("ate") or dur(ent)]]; cor = ""
    else:
        ent = bruto; partes = v.get("trechos") or [[v["de"], v["ate"]]]; cor = filtro + "," if filtro else ""
        if ent is None: raise SystemExit("SEM_BRUTO: nenhum vídeo bruto na peça.")
    total = sum(b - a for a, b in partes)
    taxa = min(1800, int(25 * 8192 / total) - 128)      # cabe em 25 MB, o limite do envio é 32 MB por arquivo
    def faz():
        ins, fc = [], ""
        for a, b in partes: ins += ["-ss", a, "-t", b - a, "-i", ent]
        n = len(partes)
        if v.get("audio"):
            for a, b in partes: ins += ["-ss", a, "-t", b - a, "-i", arq(v["audio"])]
        for k in range(n):
            fc += f"[{k}:v]{cor}scale=540:-2,fps=30,setpts=PTS-STARTPTS[v{k}];[{k + (n if v.get('audio') else 0)}:a]aresample=48000,asetpts=PTS-STARTPTS[a{k}];"
        fc += "".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
        ff(*ins, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", *cods, "-maxrate", f"{taxa}k", "-bufsize", f"{taxa * 2}k",
           "-profile:v", "main", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", saida)
        ff("-ss", v.get("poster", min(1.5, total / 2)), "-i", saida, "-frames:v", 1, "-q:v", 4, SAI / f"p_{saida.stem}.jpg")
    fila.append(faz); return nome

def pronto(origem, nome, poster):
    """Vídeo que já está leve: só copia e tira o quadro de espera."""
    shutil.copy(origem, SAI / nome); ff("-ss", poster, "-i", origem, "-frames:v", 1, "-q:v", 4, SAI / f"p_{Path(nome).stem}.jpg"); return nome

def celulas(folha, n, colunas, escala):
    """Recorta os quadros de uma folha do folhas.py (grade de 16 px; a faixa das cores sugeridas, se houver, fica no alto)."""
    im = Image.open(arq(folha)).convert("RGB"); w, h = int(1080 * escala), int(1920 * escala); linhas = (n + colunas - 1) // colunas
    topo = im.height - (linhas * h + (linhas + 1) * 16)
    return [im.crop((x, y, x + w, y + h)) for x, y in ((16 + (k % colunas) * (w + 16), topo + 16 + (k // colunas) * (h + 16)) for k in range(n))]

def a_audio(q):
    de, ate = q["de"], q["ate"]
    t = [("1", "Versão 1", "Tira quase todo o barulho do lugar."), ("2", "Versão 2", "Tira o barulho e também o eco."),
         ("3", "Versão 3", "Limpeza leve, a voz mais natural."), ("0", "Original", "Como saiu do microfone.")]
    return dict(id="audio", titulo="O som da sua voz", sub="É a mesma frase nas quatro versões. Repare no barulho entre as palavras.", largura=230,
                opcoes=[dict(k=k, nome=n, desc=d, a=som(arq(f"{codigo}_audio_opcao{k}.wav"), de, ate, f"audio{k}.mp3")) for k, n, d in t])
def a_cor(q):
    n = ["Bruto", "Padrão", "Mais frio", "Mais quente", "Mais claro", "Sóbrio", "Mais vivo", "Medida no rosto"]
    d = {1: "Sem tratamento", 2: "A dos últimos vídeos"}
    op = [dict(k=str(k + 1), nome=n[k], desc=d.get(k + 1, ""), i=foto(im.crop((0, int(im.height * .275), im.width, im.height)), f"cor{k + 1}.jpg"))
          for k, im in enumerate(celulas(f"_CORES_{codigo}.jpg", 8, 4, .36))]
    return dict(id="cor", titulo="A cor da imagem", sub="O mesmo instante do vídeo em oito tratamentos.", largura=150, opcoes=op)
def a_legenda(q):
    mapa = ler(ED / f"_legendas_{codigo}.json"); mock = not mapa   # sem a folha de legendas, recorta o mockup
    if mock: mapa = {k: v["legenda"] for k, v in ler(ED / f"_mockup_{codigo}.json").items()}
    if not mapa: raise SystemExit("Rode antes: folhas.py legendas (ou mockup).")
    vid = ED / "_legendas_video"   # 5 s de cada letra, com a fala (legendas_video.py; padrão desde 23/12/2026, R061)
    if not mock and all((vid / f"{n}.mp4").exists() for n in mapa):
        op = [dict(k=n, nome=f"{(LE.NOMES.get(ec.split(':')[0]) or LH.NOMES[ec.split(':')[0]]).capitalize()}, {ec.split(':')[1]}", desc="", v=pronto(vid / f"{n}.mp4", f"leg{n}.mp4", 4.2)) for n, ec in mapa.items()]
        return dict(id="legenda", titulo="A legenda", sub="A mesma frase, 5 segundos em cada letra. Toque para ver em movimento.", largura=210, opcoes=op)
    print("AVISO: legenda só em foto. Rode antes o legendas_video.py: o Rodrigo pediu vídeo de 5 s de cada letra.")
    cel = celulas(f"_MOCKUP_{codigo}.jpg", len(mapa), 5, .42) if mock else celulas(f"_LEGENDAS_{codigo}.jpg", len(mapa), 4, .36)
    op = []
    for k, (n, ec) in enumerate(mapa.items()):
        e, c = ec.split(":"); nome = (LE.NOMES.get(e) or LH.NOMES[e]).capitalize()
        im = cel[k]; op.append(dict(k=n, nome=f"{nome}, {c}", desc="", i=foto(im.crop((0, int(im.height * .41), im.width, int(im.height * .89))), f"leg{n}.jpg")))
    sub = "Olhe só para a letra. A pose e a cor da foto mudam de um quadro para o outro, mas não fazem parte desta escolha." if mock else "A mesma cena com letras diferentes."
    return dict(id="legenda", titulo="A legenda", sub=sub, largura=210, opcoes=op)
def a_capa(q):
    arqs = q.get("arquivos") or [f"_CAPA5_{k}_{codigo}.png" for k in range(1, 6)]; nomes = q.get("nomes", [])
    return dict(id="capa", titulo="A capa", sub="A pose vem junto com a capa. A foto final recebe a cor que você escolher acima.", largura=160,
                opcoes=[dict(k=str(k + 1), nome=(nomes[k] if k < len(nomes) else [f"Capa {k + 1}"])[0], desc=(nomes[k] + [""])[1] if k < len(nomes) else "",
                             i=foto(Image.open(arq(f)), f"capa{k + 1}.jpg")) for k, f in enumerate(arqs)])
SEGUIR = [["ok", "Pode seguir"], ["ajustar", "Quero ajustar"]]
def a_cortes(q):
    plano = ler(TR / "plano.json")
    if "trechos" not in plano: raise SystemExit("Rode antes o plano do editar_reel.py: os cortes saem dele.")
    tr = [[a, b] for a, b, *_ in plano["trechos"]]; s = sum(b - a for a, b in tr)
    som_ = q.get("audio") or (f"{codigo}_audio_opcao1.wav" if (ED / f"{codigo}_audio_opcao1.wav").exists() else None)
    v = dict(trechos=tr); v.update({"audio": som_} if som_ else {})
    return dict(id="cortes", titulo="Os cortes", sub=f"O vídeo inteiro já cortado, com {round(s)} segundos. Aqui ainda não há legenda, zoom nem desenhos.", largura=300, sugestao="ok",
                opcoes=[dict(k="ok", nome="Vídeo cortado", desc="", v=video(v, "cortado.mp4"), botoes=SEGUIR)])
def a_final(q):
    nome = q.get("arquivo", f"{codigo}_editado.mp4")
    return dict(id="final", titulo="O vídeo pronto", sub=f"A versão final, com {round(dur(arq(nome, True)))} segundos. A imagem aqui é mais leve que a do arquivo.", largura=300,
                opcoes=[dict(k="ok", nome="Vídeo final", desc="", v=video(dict(arquivo=nome, poster=q.get("poster", 4)), "final.mp4"), botoes=[["ok", "Aprovar"], ["ajustar", "Quero ajustar"]])])
def a_capa_final(q):
    c = glob_na_peca(pasta, f"CAPA_{codigo}_*.png")
    if not c: raise SystemExit("A capa final ainda não está na pasta da peça.")
    return dict(id="capa-final", titulo="A capa pronta", sub="Já na pose e na cor que você escolheu.", largura=300,
                opcoes=[dict(k="ok", nome="Capa final", desc="", i=foto(Image.open(c[0]), "capa_final.jpg"), botoes=[["ok", "Aprovar"], ["ajustar", "Quero ajustar"]])])
def a_poses(q):
    """As poses do fim da gravação, para ele dizer quais entram no banco (R059, 23/12/2026). Lê _poses_{codigo}.json do banco."""
    banco = next((p / "banco-de-poses" for p in pasta.parents if (p / "banco-de-poses").is_dir()), None)
    lista = ler(banco / f"_poses_{codigo}.json") if banco else []
    if not lista: raise SystemExit("Grave antes as poses e o catálogo em banco-de-poses/ (ver o LEIA-ME de lá).")
    op = []
    for x in lista:
        k = x["arquivo"].split("_")[1]
        op.append(dict(k=k, nome=f"{k}. {x['pose'].capitalize()}", desc=x.get("motivo") or "Serve para: " + x["usos"], sug=x.get("sugestao", ""), i=foto(Image.open(banco / x["arquivo"]), f"poses_{k}.jpg")))
    if any(not o["sug"] for o in op): print('AVISO: pose sem "sugestao" (fica ou tirar) e "motivo" no catálogo: ele quer a minha opinião em cada uma.')
    return dict(id="poses", titulo="As poses para o banco", sub=f"São {len(op)} poses do fim desta gravação. As que ficarem servem para capas, carrosséis e stories.", largura=190, itens=True, opcoes=op)
def a_motions(q):
    """O cardápio de motions (cardapio_motions.py). "usar": os que eu usaria neste vídeo; os que ele mandou tirar não voltam."""
    C = next(p for p in pasta.parents if p.name == "meus-produtos") / "_cardapio-motions"; usar = q.get("usar", {})
    L = [x for x in ler(C / "cardapio.json") or [] if x.get("decisao") != "tirar" and (C / f"{x['k']}.mp4").exists()]
    if not L: raise SystemExit("Rode antes o cardapio_motions.py.")
    L.sort(key=lambda x: x["k"] not in usar)
    return dict(id="motions", titulo="O cardápio de motions", sub="Efeitos que você ainda não usou. Marque os que entram neste vídeo e os que ficam guardados para os próximos.", largura=230, itens=True,
                botoes=[["usar", "Usar neste"], ["fica", "Guardar"], ["tirar", "Tirar"], ["ajustar", "Ajustar"]],
                opcoes=[dict(k=x["k"], nome=x["nome"], desc=usar.get(x["k"]) or x["serve"], sug="usar" if x["k"] in usar else "fica", v=pronto(C / f"{x['k']}.mp4", f"mo_{x['k']}.mp4", 3)) for x in L])
AUTO = dict(motions=a_motions, poses=a_poses, audio=a_audio, cor=a_cor, legenda=a_legenda, capa=a_capa, cortes=a_cortes, final=a_final, capa_final=a_capa_final)

perguntas = []
for q in spec["perguntas"]:
    if q.get("auto"):
        p = AUTO[q["auto"]](q); p.update({k: q[k] for k in ("titulo", "sub", "sugestao", "largura") if k in q})
    else:
        p = {k: q[k] for k in ("id", "titulo", "sub", "sugestao", "largura", "itens") if k in q}; p["opcoes"] = []
        for o in q["opcoes"]:
            n = dict(k=str(o["k"]), nome=o["nome"], desc=o.get("desc", ""), sug=o.get("sug", "")); base = f"{q['id']}_{o['k']}"
            if "botoes" in o: n["botoes"] = o["botoes"]
            if "video" in o: n["v"] = video(o["video"], base + ".mp4")
            elif "som" in o: n["a"] = som(arq(o["som"]["arquivo"]), o["som"].get("de", 0), o["som"]["ate"], base + ".mp3")
            elif "imagem" in o: n["i"] = foto(Image.open(arq(o["imagem"], True)), base + ".jpg", 720)
            else: raise SystemExit(f"A opção {base} não tem video, som nem imagem.")
            p["opcoes"].append(n)
    if p.get("itens"): p.pop("sugestao", None)
    elif p.get("sugestao"):  # a sugestão vem primeiro; sem botões próprios, precisa existir
        p["sugestao"] = str(p["sugestao"]); ks = [o["k"] for o in p["opcoes"]]
        if p["sugestao"] not in ks: raise SystemExit(f"Sugestão {p['sugestao']} não existe em {p['id']}: {ks}")
        p["opcoes"].sort(key=lambda o: o["k"] != p["sugestao"])
    perguntas.append(p)
ids = [p["id"] for p in perguntas]
if len(set(ids)) != len(ids): raise SystemExit(f"Pergunta repetida: {ids}")
with ThreadPoolExecutor(2) as ex:
    for r in [ex.submit(f) for f in fila]: r.result()

dados = dict(codigo=codigo, rodada=rodada, colecao="respostas" if rodada == 1 else f"rodada{rodada}", perguntas=perguntas,
             titulo=spec.get("titulo") or (f"{codigo}: escolha a edição com cliques" if rodada == 1 else f"{codigo}: confira o vídeo pronto"),
             abertura=spec.get("abertura", ""))
modelo = (S.parent / "references" / "pagina-escolhas.html").read_text(encoding="utf-8")
(SAI / "index.html").write_text(modelo.replace("{{CODIGO}}", codigo).replace("{{DADOS}}", json.dumps(dados, ensure_ascii=False).replace("<", "\\u003c")), encoding="utf-8")
lista = [{"as": f.name, "path": str(f)} for f in sorted(SAI.iterdir()) if not f.name.startswith("_")]
(SAI / "_publicar.json").write_text(json.dumps(lista, ensure_ascii=False), encoding="utf-8")
grandes = [f.name for f in SAI.iterdir() if f.stat().st_size > 31 * 2**20]
print(f"{len(perguntas)} perguntas, {len(lista)} arquivos, {sum(f.stat().st_size for f in SAI.iterdir()) / 2**20:.1f} MB" + (f" | GRANDES DEMAIS: {grandes}" if grandes else ""))
print(SAI / "index.html")
