# Onde ficam as ferramentas pesadas do editor de Reels, fora do git e fora do OneDrive.
# %LOCALAPPDATA%\reels-editar\
#   bin\deep-filter.exe        reduzir ruído (DeepFilterNet v0.5.6, baixado pelo instalar.py)
#   clearvoice\checkpoints\    modelo MossFormer2_SE_48K do aprimorar voz (baixado na primeira execução)
#   trabalho\R0XX\             arquivos intermediários de cada Reel (áudio, transcrição, quadros)
#   ambiente.json              quais Pythons usar (gravado pelo instalar.py)
import json, os, shutil, subprocess, sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SCRIPTS = SKILL / "scripts"
FONTES = SKILL / "fonts"
BASE = Path(os.environ.get("REELS_EDITAR_HOME") or Path(os.environ.get("LOCALAPPDATA", Path.home() / ".cache")) / "reels-editar")
BIN = BASE / "bin"
CLEARVOICE = BASE / "clearvoice"
TRABALHO = BASE / "trabalho"
ARQ_AMBIENTE = BASE / "ambiente.json"
DEEP_FILTER = BIN / ("deep-filter.exe" if os.name == "nt" else "deep-filter")


# Regra do Rodrigo de 23/11/2026: antes da publicação, a pasta da peça fica só com o HTML do planejamento,
# a capa aprovada (CAPA_*.png) e o vídeo aprovado (*_editado.mp4). Todo o resto (bruto, áudio sem eco,
# folhas, prévias, _edicao_*.json, _CAPA_*.html, _TELA_*.html, TELA_*.png, foto da capa, versões antigas)
# fica na subpasta Edicao/, que vai para a lixeira depois da publicação. Peça antiga, com tudo na raiz,
# continua funcionando: os arquivos são procurados em Edicao/ e depois na pasta da peça.
EDICAO = "Edicao"


def pasta_da_peca(p):
    """A pasta da peça, mesmo quando o caminho aponta para a subpasta Edicao/ (ou para um arquivo dela)."""
    p = Path(p).resolve()
    if p.is_file():
        p = p.parent
    return p.parent if p.name == EDICAO else p


def pasta_edicao(p, criar=False):
    """A subpasta Edicao/ da peça; com criar=True, ela é criada se faltar."""
    d = pasta_da_peca(p) / EDICAO
    if criar:
        d.mkdir(exist_ok=True)
    return d


def bases_da_peca(p, peca_primeiro=False):
    """Onde procurar os arquivos de uma peça: Edicao/ e depois a pasta da peça (ou o contrário)."""
    peca = pasta_da_peca(p)
    ordem = [peca, peca / EDICAO] if peca_primeiro else [peca / EDICAO, peca]
    return [d for d in ordem if d.is_dir()]


def achar_na_peca(nome, p, peca_primeiro=False):
    """Caminho do arquivo pelo nome, em Edicao/ ou na pasta da peça; None se não existir em nenhuma das duas."""
    nome = Path(nome)
    if nome.is_absolute():
        return nome if nome.exists() else None
    for base in bases_da_peca(p, peca_primeiro):
        if (base / nome).exists():
            return base / nome
        if (base / nome.name).exists():
            return base / nome.name
    return None


def glob_na_peca(p, padrao):
    """Arquivos de um padrão, somando Edicao/ e a pasta da peça (Edicao/ primeiro)."""
    return [f for base in bases_da_peca(p) for f in sorted(base.glob(padrao))]


def ambiente():
    """Comandos de Python: 'whisper' (faster-whisper) e 'voz' (ClearerVoice com PyTorch CUDA)."""
    padrao = {"whisper": [sys.executable], "voz": ["py", "-3.12"] if os.name == "nt" else ["python3"]}
    if ARQ_AMBIENTE.exists():
        padrao.update(json.loads(ARQ_AMBIENTE.read_text(encoding="utf-8")))
    return padrao


def deep_filter():
    if DEEP_FILTER.exists():
        return str(DEEP_FILTER)
    achado = shutil.which("deep-filter")
    if achado:
        return achado
    raise SystemExit("deep-filter não encontrado. Rode a instalação de primeira vez: scripts/instalar.py")


# ---------- codificação de vídeo na placa de vídeo (NVENC) ----------
# Pedido do Rodrigo de 14/12/2026: a render ficava toda no processador (libx264) e a GTX 1660 parada.
# Com placa NVIDIA, o vídeo é codificado pelo h264_nvenc e o bruto é lido pela placa (-hwaccel cuda); os filtros
# (cor, zoom, legenda, cartões) continuam no processador, que fica livre só para eles. Sem placa NVIDIA, ou se a
# placa falhar numa render, tudo volta para o libx264 sozinho. VIDEO_SEM_GPU=1 força o processador.
_NVENC = None


def tem_nvenc():
    """True quando o FFmpeg consegue codificar pela NVIDIA (testado uma vez por execução)."""
    global _NVENC
    if _NVENC is None:
        if os.environ.get("VIDEO_SEM_GPU"):
            _NVENC = False
        else:
            r = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=s=320x240:d=0.2", "-frames:v", "1",
                                "-c:v", "h264_nvenc", "-f", "null", "-"], capture_output=True)
            _NVENC = r.returncode == 0
    return _NVENC


# qualidade equivalente: final = x264 medium crf 18; intermediario = x264 fast crf 14; previa = x264 veryfast crf 24
_X264 = {"final": ["-preset", "medium", "-crf", "18"], "intermediario": ["-preset", "fast", "-crf", "14"],
         "previa": ["-preset", "veryfast", "-crf", "24"]}
_NV = {"final": ["-preset", "p5", "-cq", "19"], "intermediario": ["-preset", "p4", "-cq", "16"],
       "previa": ["-preset", "p2", "-cq", "26"]}


def codificador_h264(qualidade="final", gpu=None):
    """Argumentos de -c:v para H.264. gpu=None decide pela placa; True/False força."""
    if gpu is None:
        gpu = tem_nvenc()
    if gpu:
        return (["-c:v", "h264_nvenc", "-tune", "hq", "-rc", "vbr", "-b:v", "0", "-spatial-aq", "1",
                 "-temporal-aq", "1", "-rc-lookahead", "20", "-bf", "3"] + _NV[qualidade])
    return ["-c:v", "libx264"] + _X264[qualidade]


def leitura_gpu(gpu=None):
    """Argumentos para pôr antes do -i de um vídeo: a placa decodifica e entrega os quadros ao processador."""
    if gpu is None:
        gpu = tem_nvenc()
    return ["-hwaccel", "cuda"] if gpu else []


def rodar_ffmpeg(montar, **kw):
    """montar(gpu) devolve o comando. Tenta pela placa de vídeo; se falhar, refaz só no processador."""
    if tem_nvenc():
        r = subprocess.run(montar(True), **kw)
        if r.returncode == 0:
            return r
        print("AVISO: a placa de vídeo falhou nesta render; refazendo no processador (libx264).")
    return subprocess.run(montar(False), check=True, **kw)
