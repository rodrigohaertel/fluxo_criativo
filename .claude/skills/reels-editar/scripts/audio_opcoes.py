# Quatro versões do áudio do bruto, para o Rodrigo escolher junto com o mockup de cor, legenda e capa
# (pedido do Rodrigo de 04/12/2026, no R046). Todas a -14 LUFS, para a comparação ser só do tratamento:
#   Original  o bruto, só no volume
#   Opção 1   o preset dji de hoje: picos reparados, reduzir ruído (DeepFilterNet) e aprimorar voz 75
#   Opção 2   tirar o eco da sala antes (WPE, o R044 teve eco mesmo com o DJI), reduzir ruído e aprimorar voz 100
#   Opção 3   só reduzir ruído, passa-alta e um compressor leve, sem a IA de voz (a voz mais natural)
# Sai {edicao}/_AUDIO_R0XX_comparacao.mp4 (o mesmo trecho quatro vezes, com o nome na tela) e as quatro versões
# inteiras em {edicao}/R0XX_audio_opcao{0 a 3}.wav; a escolhida entra no JSON como audio_limpo (a 1 é "audio": "dji").
# Uso: py -3 audio_opcoes.py "pasta da peça" --de 15.5 --ate 31.2
import argparse, re, subprocess, sys
from pathlib import Path
S = Path(__file__).resolve().parent
sys.path.insert(0, str(S))
from ambiente import ambiente, deep_filter, TRABALHO, FONTES, glob_na_peca, pasta_da_peca, pasta_edicao
from ambiente import codificador_h264
ap = argparse.ArgumentParser(); ap.add_argument("pasta"); ap.add_argument("--de", type=float, required=True)
ap.add_argument("--ate", type=float, required=True); a = ap.parse_args()
pasta = pasta_da_peca(a.pasta)
codigo = re.match(r"(RM\d{3}|[RA]\d{2,3})", pasta.name).group(1)
P = pasta_edicao(pasta, criar=True)
videos = [v for v in glob_na_peca(pasta, "*.mp4") + glob_na_peca(pasta, "*.mov")
          if not v.name.startswith("_") and "editado" not in v.name.lower()]
if not videos: raise SystemExit("SEM_BRUTO: nenhum vídeo bruto em Edicao/ nem na pasta da peça.")
bruto = max(videos, key=lambda v: v.stat().st_size)
T = TRABALHO / codigo / "audio_opcoes"; T.mkdir(parents=True, exist_ok=True)
DE, ATE = a.de, a.ate
def roda(cmd, **k): return subprocess.run(cmd, cwd=T, check=True, **k)
voz = ambiente()["voz"]
# base comum: bruto em ponto flutuante e picos refeitos (o DJI grava quente)
roda(["ffmpeg", "-v", "error", "-y", "-i", str(bruto), "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_f32le", "bruto_f32.wav"])
roda(["ffmpeg", "-v", "error", "-y", "-i", str(bruto), "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", "op0.wav"])
roda(voz + [str(S / "reparar_picos.py"), "bruto_f32.wav", "reparado.wav"])
roda(["ffmpeg", "-v", "error", "-y", "-i", "reparado.wav", "-c:a", "pcm_s16le", "reparado16.wav"])
# Opção 1: o preset dji de hoje (reduzir ruído + aprimorar voz 75)
(T / "df1").mkdir(exist_ok=True)
roda([deep_filter(), "-D", "-o", "df1", "reparado16.wav"], capture_output=True)
roda(voz + [str(S / "aprimorar_voz.py"), "df1/reparado16.wav", "ia1.wav", "75"], capture_output=True)
roda(["ffmpeg", "-v", "error", "-y", "-i", "ia1.wav", "-af", "highpass=f=70", "-c:a", "pcm_s24le", "op1.wav"])
# Opção 2: tirar o eco da sala antes (o R044 teve eco mesmo com o DJI) + reduzir ruído + aprimorar voz 100
roda(voz + [str(S / "tirar_eco.py"), "reparado16.wav", "sem_eco.wav"])
roda(["ffmpeg", "-v", "error", "-y", "-i", "sem_eco.wav", "-c:a", "pcm_s16le", "sem_eco16.wav"])
(T / "df2").mkdir(exist_ok=True)
roda([deep_filter(), "-D", "-o", "df2", "sem_eco16.wav"], capture_output=True)
roda(voz + [str(S / "aprimorar_voz.py"), "df2/sem_eco16.wav", "ia2.wav", "100"], capture_output=True)
roda(["ffmpeg", "-v", "error", "-y", "-i", "ia2.wav", "-af", "highpass=f=70", "-c:a", "pcm_s24le", "op2.wav"])
# Opção 3: a voz mais natural, só reduzir ruído, passa-alta e um compressor leve, sem a IA de voz
roda(["ffmpeg", "-v", "error", "-y", "-i", "df1/reparado16.wav", "-af",
      "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2", "-c:a", "pcm_s24le", "op3.wav"])
def lufs(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128", "-f", "null", "-"], cwd=T, capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
nomes = ["ORIGINAL", "OPÇÃO 1", "OPÇÃO 2", "OPÇÃO 3"]
fonte = (FONTES / "Montserrat-ExtraBold.ttf").as_posix().replace(":", "\\:")
partes = []
for k in range(4):
    g = -14 - lufs(f"op{k}.wav")
    roda(["ffmpeg", "-v", "error", "-y", "-i", f"op{k}.wav", "-af",
          f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.78:level=false,aresample=48000", "-c:a", "pcm_s24le", f"op{k}_14.wav"])
    saida = f"parte{k}.mp4"
    vf = (f"scale=720:1280,drawbox=x=0:y=60:w=720:h=110:color=0x0A1712@0.9:t=fill,"
          f"drawtext=fontfile='{fonte}':text='{nomes[k]}':fontcolor=0xF6E7C4:fontsize=64:x=(w-tw)/2:y=85")
    roda(["ffmpeg", "-v", "error", "-y", "-ss", f"{DE}", "-to", f"{ATE}", "-i", str(bruto), "-ss", f"{DE}", "-to", f"{ATE}",
          "-i", f"op{k}_14.wav", "-map", "0:v", "-map", "1:a", "-vf", vf, *codificador_h264("previa"),
          "-c:a", "aac", "-b:a", "192k", "-ar", "48000", saida])
    partes.append(saida)
(T / "lista.txt").write_text("".join(f"file '{p}'\n" for p in partes), encoding="utf-8")
roda(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-c", "copy", str(P / f"_AUDIO_{codigo}_comparacao.mp4")])
for k in range(4):  # as versões inteiras ficam na Edicao/, prontas para entrar como audio_limpo
    roda(["ffmpeg", "-v", "error", "-y", "-i", f"op{k}.wav", "-c:a", "pcm_s24le", str(P / f"{codigo}_audio_opcao{k}.wav")])
print(P / f"_AUDIO_{codigo}_comparacao.mp4")
