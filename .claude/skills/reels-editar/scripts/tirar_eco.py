# Tirar eco (reverberação da sala) da voz, antes do reduzir ruído. Pedido do Rodrigo no A56 (18/11/2026):
# gravado em casa, de parede lisa, o áudio saiu "com eco", e o aprimorar voz não tira reverberação.
# Método WPE (Weighted Prediction Error, Yoshioka e Nakatani): em cada frequência, prevê a cauda do eco a partir
# dos quadros anteriores (com atraso, para não comer a voz direta) e subtrai. Só numpy e scipy.
# Uso: py -3.12 tirar_eco.py entrada.wav saida.wav [taps 20] [atraso 3] [iterações 3] [nfft 2048]
import sys
import numpy as np
import soundfile as sf
from scipy.signal import stft, istft

entrada, saida = sys.argv[1], sys.argv[2]
K = int(sys.argv[3]) if len(sys.argv) > 3 else 20
D = int(sys.argv[4]) if len(sys.argv) > 4 else 3
ITER = int(sys.argv[5]) if len(sys.argv) > 5 else 3

x, sr = sf.read(entrada, dtype="float64")
if x.ndim > 1:
    x = x.mean(axis=1)
NFFT = int(sys.argv[6]) if len(sys.argv) > 6 else 2048
HOP = NFFT // 4
_, _, Y = stft(x, fs=sr, nperseg=NFFT, noverlap=NFFT - HOP)  # (F, T)
F, T = Y.shape
X = Y.copy()
for f in range(F):
    y = Y[f]
    # matriz dos quadros passados: coluna k = y atrasado de D + k quadros
    Yt = np.zeros((T, K), dtype=complex)
    for k in range(K):
        s = D + k
        Yt[s:, k] = y[:T - s]
    xf = y
    for _ in range(ITER):
        lam = np.maximum(np.abs(xf) ** 2, 1e-10)
        W = Yt / lam[:, None]
        R = W.conj().T @ Yt + 1e-6 * np.eye(K)
        r = W.conj().T @ y
        g = np.linalg.solve(R, r)
        xf = y - Yt @ g
    X[f] = xf
_, out = istft(X, fs=sr, nperseg=NFFT, noverlap=NFFT - HOP)
out = out[:len(x)]
pico = np.max(np.abs(out))
if pico > 0.99:
    out = out * 0.99 / pico
sf.write(saida, out.astype("float32"), sr, subtype="PCM_24")
print(f"eco tirado (WPE, {K} taps, atraso {D}): {saida}")
