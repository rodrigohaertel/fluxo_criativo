# Respiração antes das frases: acha os trechos para abaixar (editar_reel.py) e mede o que ficou (conferir.py).
# Separado do editar_reel.py em 30/11/2026 (R044), para a edição e a conferência usarem as mesmas contas.
#
# R044 (30/11/2026): os limites (-28, -40, -45, -60 e -62 dB) são fixos e foram ajustados com o áudio D perto de
# -12,5 LUFS (R030 -11,9; R031 -12,8). O áudio D do R044 saiu em -20,6 LUFS: o ar ficou abaixo dos limites, só
# 6 trechos baixaram e o Rodrigo ouviu a puxada de ar antes das frases. Agora a cópia usada na análise é levada
# a REF_LUFS antes de comparar. O áudio que vai ao ar não muda de volume por causa disso.
import re
import subprocess

import numpy as np

REF_LUFS = -12.5       # volume do áudio em que os limites foram ajustados
GANHO_MAX = 20.0       # proteção: gravação quase muda não vira só ruído amplificado
LIMITE_AR_DB = -60.0   # no vídeo final (-14 LUFS): ar acima disso, antes de uma frase, é reprovado na conferência
DURACAO_AR_MS = 80     # e por este tempo seguido: estalo e resto de palavra duram 20 a 40 ms, e o ar, 200 ms ou mais


def ganho_de_analise(fonte, inicio, fim):
    """Quantos dB somar à cópia de análise para ela ficar em REF_LUFS. Mede só o trecho que vai ao ar:
    barulho de mexer no microfone depois da última frase não pode entrar na conta."""
    med = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{inicio:.3f}", "-t", f"{fim - inicio:.3f}",
                          "-i", str(fonte), "-vn", "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, errors="ignore").stderr
    achados = re.findall(r"I:\s+(-?[\d.]+) LUFS", med)
    if not achados or float(achados[-1]) <= -60:
        return 0.0
    return float(np.clip(REF_LUFS - float(achados[-1]), -GANHO_MAX, GANHO_MAX))


def janelas_de_ar(amostras, palavras, inicio, fim, ganho_db=0.0):
    """Trechos (início, fim) com respiração, no tempo do bruto. `amostras` em 16 kHz, de -1 a 1."""
    janelas = []
    amostras = amostras * 10 ** (ganho_db / 20)
    # R031: guiar pelas palavras do Whisper deixava passar a maior parte, porque ele estica a palavra por cima
    # da inspiração. Agora a guia é a própria voz: tudo fora da voz abaixa, menos o "s", "ch" e "f" (chiado agudo)
    # colado numa palavra e o começo e o fim de cada palavra.
    hz = np.fft.rfftfreq(480, 1 / 16000); jan = np.hanning(480)
    tt, nivel_db, vozeado, agudo = [], [], [], []
    for i in range(int(inicio * 16000), min(len(amostras), int(fim * 16000)) - 480, 160):
        q = amostras[i:i + 480]
        db = 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9)
        ac = np.correlate(q, q, "full")[479:]; ac = ac / (ac[0] + 1e-12)
        esp = np.abs(np.fft.rfft(q * jan))
        tt.append(i / 16000 + 0.015); nivel_db.append(db)
        # acima de -28 dB é fala mesmo sem tom regular (vogal arrastada no fim da frase, R031); respiração fica abaixo
        vozeado.append(db > -28 or (db > -40 and ac[40:320].max() > 0.55))
        agudo.append((esp * hz).sum() / (esp.sum() + 1e-12) > 3800)
    n = len(tt); protegido = list(vozeado)
    for k in range(n):
        if vozeado[k]:
            for m in range(max(0, k - 4), min(n, k + 11)):  # 40 ms antes da voz (consoante) e 100 ms depois (cauda)
                protegido[m] = True
    for k in range(n):  # chiado agudo encostado numa palavra (até 350 ms) é consoante, não respiração
        if agudo[k] and nivel_db[k] > -45 and any(vozeado[max(0, k - 35):k + 36]):
            protegido[k] = True
    # A56 (18/11): o "s" final de "pratos" foi abaixado como respiração e a palavra ficou comida. A inspiração vem
    # antes da frase, nunca no fim da palavra: os últimos 350 ms de cada palavra do Whisper ficam protegidos.
    arr_tt = np.array(tt)
    for w in palavras:
        if w.get("p", 1) < 0.5: continue
        a_, b_ = max(w["s"], w["e"] - 0.35), w["e"] + 0.05
        for k in np.nonzero((arr_tt >= a_) & (arr_tt <= b_))[0]:
            protegido[k] = True
    k = 0
    while k < n:
        if protegido[k] or nivel_db[k] < -62:
            k += 1; continue
        m = k
        while m < n and not protegido[m] and nivel_db[m] >= -62: m += 1
        if tt[m - 1] - tt[k] >= 0.05:
            janelas.append((tt[k] - 0.02, tt[m - 1] + 0.02))
        k = m
    # R042 (25/11/2026): a inspiração antes de cada frase ainda passava, porque o Whisper estica a palavra anterior
    # por cima dela e a proteção dos últimos 350 ms da palavra a salvava. Agora, em todo começo de frase (voz depois
    # de 150 ms sem voz), o trecho entre 130 ms depois da última voz e 40 ms antes da nova abaixa, pelo som e não
    # pelo Whisper; só o "s", "ch" ou "f" de ataque (agudo, até 150 ms colado na voz) fica.
    for k in range(15, n):
        if not vozeado[k] or any(vozeado[k - 15:k]):
            continue
        fim_j = k - 4
        j = fim_j
        while j > 0 and not vozeado[j] and k - j < 120:
            j -= 1
        ini_j = j + 13
        f2 = fim_j
        while f2 > ini_j and fim_j - f2 < 15 and agudo[f2 - 1] and nivel_db[f2 - 1] > -55:
            f2 -= 1
        if f2 < fim_j:
            f2 -= 3
        trecho = [m for m in range(ini_j, f2) if nivel_db[m] > -60]
        if len(trecho) >= 12:
            janelas.append((tt[trecho[0]] - 0.02, tt[trecho[-1]] + 0.02))
    return janelas


def ar_antes_das_frases(audio, sr=48000):
    """No vídeo final: o som mais alto na pausa antes de cada começo de frase.
    Devolve (número de começos de frase, [(dB, segundo do som, segundo em que a frase começa, ms seguidos acima de
    LIMITE_AR_DB), ...]). É ar quando os ms chegam a DURACAO_AR_MS.
    Ficam de fora a cauda da palavra anterior (160 ms), o ataque da nova (80 ms) e o "s", "ch" ou "f" colado nela.
    Pausa com menos de 100 ms de miolo não dá para medir: essa só o ouvido confere."""
    n = sr // 50  # janelas de 20 ms
    q = len(audio) // n
    X = audio[:q * n].reshape(q, n)
    nivel = 20 * np.log10(np.sqrt((X ** 2).mean(1)) + 1e-9)
    F = np.abs(np.fft.rfft(X * np.hanning(n), axis=1)) ** 2
    agudo = F[:, np.fft.rfftfreq(n, 1 / sr) > 2000].sum(1) / (F.sum(1) + 1e-12)
    voz = (nivel > -28) & (agudo < 0.5)
    comecos = [i for i in range(8, q) if voz[i] and not voz[i - 8:i].any()]
    medidas = []
    for i in comecos:
        u = i - 1
        while u > 0 and not voz[u] and i - u < 60:
            u -= 1
        a, b = max(u + 8, i - 30), i - 4
        tirados = 0
        while b > a and tirados < 8 and agudo[b - 1] > 0.6 and nivel[b - 1] > -50:
            b -= 1; tirados += 1
        if b - a < 5:
            continue
        m = a + int(np.argmax(nivel[a:b]))
        maior = seguidos = 0
        for j in range(a, b):
            seguidos = seguidos + 1 if nivel[j] > LIMITE_AR_DB else 0
            maior = max(maior, seguidos)
        medidas.append((float(nivel[m]), m * n / sr, i * n / sr, maior * 20))
    return len(comecos), medidas
