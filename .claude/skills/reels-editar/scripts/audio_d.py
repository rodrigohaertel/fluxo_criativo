# Áudio D do editor: reduzir ruído (DeepFilterNet) + aprimorar voz (ClearerVoice) + passa-alta em 70 Hz.
# Com reparar_picos (preset "dji", A57, 24/11/2026), os picos estourados do bruto são refeitos antes da IA.
# O resultado fica em {trabalho}/audio_d.wav com uma marca do que o gerou (bruto, reparo e intensidade):
# se nada mudou, a próxima render reaproveita, e o filtro de respiração mede o mesmo áudio que vai ao ar.
import json
import subprocess
from pathlib import Path

from ambiente import ambiente, deep_filter

FERR = Path(__file__).resolve().parent


def fazer_audio_d(bruto, trab, reparar_picos=False, intensidade=75):
    trab, bruto = Path(trab), Path(bruto)
    st = bruto.stat()
    marca = {"bruto": str(bruto), "tamanho": st.st_size, "data": int(st.st_mtime),
             "reparar_picos": bool(reparar_picos), "aprimorar_voz": intensidade}
    alvo, arq_marca = trab / "audio_d.wav", trab / "audio_d.json"
    try:
        if alvo.exists() and json.loads(arq_marca.read_text(encoding="utf-8")) == marca:
            return alvo
    except (OSError, ValueError):
        pass

    def roda(cmd, **k):
        subprocess.run(cmd, cwd=trab, check=True, **k)

    if reparar_picos:  # extrai em ponto flutuante para não cortar de novo o que passou do teto
        roda(["ffmpeg", "-v", "error", "-y", "-i", str(bruto), "-vn", "-ac", "1", "-ar", "48000",
              "-c:a", "pcm_f32le", "audio_bruto_f32.wav"])
        roda(ambiente()["voz"] + [str(FERR / "reparar_picos.py"), "audio_bruto_f32.wav", "audio_reparado.wav"])
        roda(["ffmpeg", "-v", "error", "-y", "-i", "audio_reparado.wav", "-c:a", "pcm_s16le", "audio_bruto.wav"])
    else:
        roda(["ffmpeg", "-v", "error", "-y", "-i", str(bruto), "-vn", "-ac", "1", "-ar", "48000",
              "-c:a", "pcm_s16le", "audio_bruto.wav"])
    (trab / "df").mkdir(exist_ok=True)
    roda([deep_filter(), "-D", "-o", "df", "audio_bruto.wav"], capture_output=True)
    roda(ambiente()["voz"] + [str(FERR / "aprimorar_voz.py"), "df/audio_bruto.wav", "audio_ia.wav",
                              str(intensidade)], capture_output=True)
    roda(["ffmpeg", "-v", "error", "-y", "-i", "audio_ia.wav", "-af", "highpass=f=70",
          "-c:a", "pcm_s24le", "audio_d.wav"])
    arq_marca.write_text(json.dumps(marca, ensure_ascii=False), encoding="utf-8")
    print("áudio D pronto (" + ("picos reparados, " if reparar_picos else "") + "reduzir ruído + aprimorar voz)")
    return alvo
