# Reconstrói os picos estourados do áudio (amostras presas no teto) antes do áudio D.
# Construído no A57 (24/11/2026): o microfone sem fio DJI Mic Mini 2 gravou quente (-12,5 LUFS) e deixou
# 231 trechos presos no teto, de até 7 amostras. A IA de voz transforma esse corte em chiado; refeito o pico
# por interpolação cúbica, a voz sai limpa. Gravação sem pico no teto passa sem mudança.
# Uso: py -3.12 reparar_picos.py entrada.wav saida.wav
import sys
import numpy as np
import soundfile as sf
from scipy.interpolate import CubicSpline

entrada, saida = sys.argv[1], sys.argv[2]
x, sr = sf.read(entrada, dtype="float64")
if x.ndim > 1:
    x = x.mean(axis=1)
topo = np.abs(x).max()
if topo < 0.98:  # nada encostou no teto
    sf.write(saida, x, sr, subtype="PCM_24")
    print("áudio sem picos estourados, nada a reparar")
    sys.exit(0)

lim = topo * 0.9995
preso = np.abs(x) >= lim
trechos, i, n = [], 0, len(x)
while i < n:
    if preso[i]:
        j = i
        while j < n and preso[j]:
            j += 1
        trechos.append((i, j))
        i = j
    else:
        i += 1

y = x.copy()
for a, b in trechos:
    idx = np.r_[max(0, a - 8):a, b:min(n, b + 8)]  # 8 amostras boas de cada lado
    idx = idx[~preso[idx]]
    if len(idx) < 4:
        continue
    refeito = CubicSpline(idx, x[idx])(np.arange(a, b))
    y[a:b] = np.sign(x[a]) * np.maximum(np.abs(refeito), np.abs(x[a:b]))  # nunca abaixo do que foi gravado
y *= 0.5  # 6 dB de folga para o pico refeito; o volume final vem da normalização a -14 LUFS
sf.write(saida, y, sr, subtype="PCM_24")
maior = max(b - a for a, b in trechos)
print(f"{len(trechos)} picos estourados reparados, o maior com {maior} amostras ({maior / sr * 1000:.2f} ms)")
