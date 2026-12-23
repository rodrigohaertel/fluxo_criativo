# Vídeos de 5 s de cada legenda, com a fala de verdade (pedido do Rodrigo em 23/12/2026, no R061: "só pelo print
# fica difícil de eu analisar"). A página de escolhas usa estes vídeos no lugar das fotos da folha.
#
# Uso:  py -3 legendas_video.py "pasta da peça" --de 58.0 --ate 63.2 [--audio R0XX_audio_opcao1.wav] [--estilos corre:dourado,pop:ciano]
# De e até em segundos do bruto: 5 s com uma frase inteira e um trecho das palavras_chave do _edicao_R0XX.json dentro.
# Sem --estilos, usa os da folha (_legendas_R0XX.json). Grava Edicao/_legendas_video/{n}.mp4.
# Os blocos, os tempos e as cores saem do próprio editar_reel.py: o que o vídeo mostra é o que vai ao ar.
import argparse, json, re, subprocess, sys
from pathlib import Path

S = Path(__file__).resolve().parent
sys.path.insert(0, str(S))
from ambiente import FONTES, TRABALHO, achar_na_peca, codificador_h264, pasta_da_peca, pasta_edicao
import legenda_hf as LH

ap = argparse.ArgumentParser()
ap.add_argument("pasta"); ap.add_argument("--de", type=float, required=True); ap.add_argument("--ate", type=float, required=True)
ap.add_argument("--audio"); ap.add_argument("--estilos", default="")
a = ap.parse_args()
pasta = pasta_da_peca(a.pasta); ED = pasta_edicao(pasta, criar=True)
codigo = re.match(r"(RM\d{3}|[RA]\d{2,3})", pasta.name).group(1)
TR = TRABALHO / codigo; T = TR / "legvid"; T.mkdir(parents=True, exist_ok=True)
SAI = ED / "_legendas_video"; SAI.mkdir(exist_ok=True)
base = json.loads((ED / f"_edicao_{codigo}.json").read_text(encoding="utf-8"))
if a.estilos:
    mapa = {str(k + 1): x for k, x in enumerate(a.estilos.split(","))}
    (ED / f"_legendas_{codigo}.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding="utf-8")
else:
    mapa = json.loads((ED / f"_legendas_{codigo}.json").read_text(encoding="utf-8"))
absoluto = lambda n: str(achar_na_peca(n, pasta) or n)
palavras = base.get("palavras") or str(TR / "palavras.json")
norm = lambda s: re.sub(r"[^\w ]", "", s.lower()).split()
dentro = [norm(w["w"])[0] for w in json.loads(Path(palavras).read_text(encoding="utf-8")) if a.de - 0.05 <= w["s"] < a.ate and norm(w["w"])]
def na_fala(fr):
    f = norm(fr); return any(dentro[k:k + len(f)] == f for k in range(len(dentro)))
DUR = a.ate - a.de

# o editor roda só o plano (sem render) para cada letra, no trecho de 5 s; nos estilos animados, as aparições são capturadas
PLANO = """import json, runpy, sys
sys.path.insert(0, sys.argv[1]); saida, cfg = sys.argv[2], sys.argv[3]
import legenda_hf as LH
LH.montar = lambda destino, estilo, ap, *r, **k: open(saida, "w", encoding="utf-8").write(json.dumps(ap))
sys.argv = [sys.argv[1] + "/editar_reel.py", cfg]
runpy.run_path(sys.argv[0], run_name="__main__")
"""
(T / "plano.py").write_text(PLANO, encoding="utf-8")
def plano(n, est, cor):
    d = T / n; d.mkdir(exist_ok=True)
    c = {k: v for k, v in base.items() if k not in ("titulo", "titulo_da_capa", "tag_fixa", "telas", "tela_html", "cores_legenda", "punch", "remover", "audio_limpo", "audio")}
    c.update(trabalho=str(d), audio16k=str(TR / "audio16k.wav"), palavras=palavras, bruto=absoluto(base["bruto"]), capa=None, saida=str(d / "x.mp4"),
             inicio=a.de, fim=a.ate, remover=[], zoom=[], cartoes=[], contadores=[], titulo=["X"], titulo_ate=0.01, legenda_desde=0,
             palavras_chave=[f for f in base.get("palavras_chave", []) if na_fala(f)], legenda_estilo=est, cor_legenda=cor,
             quebra_antes=[f for f in base.get("quebra_antes", []) if na_fala(f)], trocas_frase=[t for t in base.get("trocas_frase", []) if na_fala(t[0])])
    (d / "e.json").write_text(json.dumps(c, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run([sys.executable, str(T / "plano.py"), str(S), str(d / "ap.json"), str(d / "e.json")], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if not ((d / "ap.json") if LH.eh_hf(est) else (d / "legenda.ass")).exists(): raise SystemExit(f"plano da legenda {n} falhou:\n{r.stdout[-800:]}\n{r.stderr[-1500:]}")
    return d

ff = lambda *x, cwd=None: subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, x)], check=True, cwd=cwd)
filtro = json.loads((TR / "cor_filtro.json").read_text(encoding="utf-8")).get("filtro", "") if (TR / "cor_filtro.json").exists() else ""
som = ["-ss", a.de, "-t", DUR, "-i", absoluto(a.audio)] if a.audio else []
fundo = T / "fundo.mp4"
ff("-ss", a.de, "-t", DUR, "-i", absoluto(base["bruto"]), *som, "-vf", (filtro + "," if filtro else "") + "scale=720:1280,fps=30", "-map", "0:v", "-map", "1:a" if som else "0:a",
   *codificador_h264("previa"), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", fundo)
fim_v = [*codificador_h264("previa"), "-maxrate", "2500k", "-bufsize", "5000k", "-profile:v", "main", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart"]
fontes = FONTES.as_posix().replace(":", "\\:")
animadas = []
for n, ec in mapa.items():
    est, cor = ec.split(":"); d = plano(n, est, cor)
    if LH.eh_hf(est): animadas.append((n, est, json.loads((d / "ap.json").read_text(encoding="utf-8")))); continue
    ff("-i", fundo, "-vf", f"subtitles=legenda.ass:fontsdir='{fontes}'", *fim_v, SAI / f"{n}.mp4", cwd=d)
    print("pronta", n, ec, flush=True)
if animadas:   # todas numa gravação só, uma depois da outra (abrir a HyperFrames uma vez custa menos que seis)
    P = DUR + 0.2; cena = LH._Cena(1080, 1920)
    for k, (n, est, lista) in enumerate(animadas):
        for x in lista:
            x = dict(x, ini=x["ini"] + k * P, fim=min(x["fim"], DUR) + k * P, proxima=x["proxima"] + k * P, palavras=[dict(p, s=p["s"] + k * P, e=p["e"] + k * P) for p in x["palavras"]])
            cena.aparicao(est, x, x["cor"])
    LH._escrever(T / "hf", cena, round(P * len(animadas), 3)); LH.gravar(T / "hf", T / "hf.mov")
    for k, (n, est, _) in enumerate(animadas):
        ff("-i", fundo, "-ss", round(k * P, 3), "-t", DUR, "-i", T / "hf.mov", "-filter_complex", "[1:v]scale=720:1280,setpts=PTS-STARTPTS[l];[0:v][l]overlay=format=auto:eof_action=pass[v]",
           "-map", "[v]", "-map", "0:a", *fim_v, SAI / f"{n}.mp4")
        print("pronta", n, mapa[n], flush=True)
