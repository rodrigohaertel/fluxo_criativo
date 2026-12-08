# Sugestão da cor da legenda de cada vídeo (08/12/2026, pedido do Rodrigo: "vc pode sugerir melhores cores para
# cada vídeo?"). Antes, a folha só sorteava as cores. Agora cada cor da paleta ganha uma nota por quatro critérios,
# todos medidos no próprio vídeo:
#   1. contraste com o que fica atrás da legenda (roupa e fundo), em quadros de todo o vídeo, na faixa da legenda;
#      no A52 a camisa verde-água engolia o ciano e o verde, e o dourado se destacava;
#   2. não repetir a cor que domina os cartões e a capa (R028: o verde da legenda brigava com o verde dos preços);
#   3. não repetir a cor do Reel anterior (o feed fica variado sem depender de memória);
#   4. combinar com o assunto: prejuízo e alerta pedem vermelho ou laranja; lucro e dinheiro, verde ou dourado.
# Devolve a paleta em ordem, cada cor com a nota e os motivos em português, para a folha mostrar as três primeiras.
import re
import numpy as np
from PIL import Image

# cores da paleta da legenda, em RGB (as mesmas do legenda_estilos.py; rosa e branco ficam fora: o Rodrigo nunca usa
# rosa, e o branco é a cor do texto)
PALETA = {"amarelo": (255, 230, 0), "dourado": (232, 193, 90), "laranja": (255, 140, 36), "vermelho": (255, 90, 90),
          "verde": (61, 220, 132), "ciano": (92, 225, 230), "lilas": (200, 168, 255)}

ALERTA = r"preju[ií]zo|perd|vermelho|caro|quebr|d[ií]vida|falt|n[aã]o sobra|n[aã]o aparece|afund|risco|erro|multa|imposto|cuidado|nunca"
DINHEIRO = r"lucr|sobr|ganh|dinheiro|margem|caixa|mil\b|reais|fatur|aument|subi|cresc|14%|resultado|pr[oó]-labore|sal[aá]rio"


def _lab(rgb):
    """sRGB (0 a 255, ... x 3) -> CIELAB (D65)."""
    c = np.asarray(rgb, dtype=float) / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ m.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], axis=-1)


def _faixa(quadros, y0, y1, margem=120):
    px = []
    for q in quadros:
        im = Image.open(q).convert("RGB") if not isinstance(q, Image.Image) else q.convert("RGB")
        w, h = im.size
        corte = im.crop((margem, max(0, y0), w - margem, min(h, y1))).resize((120, max(8, (y1 - y0) // 8)))
        px.append(np.asarray(corte).reshape(-1, 3))
    return np.concatenate(px)


def _dominantes(imagens, minimo=0.04):
    """Cores saturadas que ocupam pelo menos 4% de cada imagem (cartões e capa)."""
    achadas = []
    for f in imagens:
        try:
            im = Image.open(f).convert("RGB")
        except OSError:
            continue
        im.thumbnail((240, 240))
        q = im.quantize(colors=10, method=Image.Quantize.MEDIANCUT)
        pal = q.getpalette()[:30]
        total = im.size[0] * im.size[1]
        for cont, idx in q.getcolors():
            rgb = tuple(pal[idx * 3: idx * 3 + 3])
            L, A, B = _lab(rgb)
            if cont / total >= minimo and (A * A + B * B) ** 0.5 > 25:  # só cor de verdade, não cinza nem creme
                achadas.append((rgb, Path_nome(f)))
    return achadas


def Path_nome(f):
    return str(f).replace("\\", "/").split("/")[-1]


def sugerir(quadros, faixa_y, cartoes=(), anteriores=(), texto="", tema=None):
    """quadros: imagens do vídeo (já na cor do vídeo); faixa_y: (y0, y1) da legenda; cartoes: PNGs dos cartões e da
    capa; anteriores: cores dos Reels anteriores (a primeira é a do último); texto: a fala ou a frase do vídeo;
    tema: 'alerta', 'dinheiro' ou None (detectado pelo texto)."""
    px = _lab(_faixa(quadros, *faixa_y))
    dom = _dominantes(cartoes)
    if tema is None:
        t = texto.lower()
        n_al, n_di = len(re.findall(ALERTA, t)), len(re.findall(DINHEIRO, t))
        tema = "alerta" if n_al > n_di * 1.3 and n_al >= 2 else ("dinheiro" if n_di >= 2 and n_di >= n_al else None)
    anteriores = [c for c in anteriores if c]
    saida = []
    for nome, rgb in PALETA.items():
        lab = _lab(rgb)
        de = np.sqrt(((px - lab) ** 2).sum(axis=1))
        p20, p05 = float(np.percentile(de, 20)), float(np.percentile(de, 5))
        nota = 60 * min(1.0, max(0.0, (p20 - 15) / 45)) + 0.05 * min(p20, 90)  # desempate: mais contraste
        motivos = []
        if p20 >= 45: motivos.append("se destaca bem na roupa e no fundo")
        elif p20 >= 30: motivos.append("se destaca na roupa e no fundo")
        else: motivos.append("some em parte da roupa ou do fundo")
        if p05 < 12:
            nota -= 15; motivos.append("quase igual a uma cor do vídeo (a roupa ou a parede)")
        perto = [arq for c, arq in dom if float(np.sqrt(((_lab(c) - lab) ** 2).sum())) < 22]
        if perto:
            nota -= 20; motivos.append(f"mesma cor dos cartões ou da capa ({perto[0]}): podem se confundir")
        elif dom:
            nota += 5; motivos.append("não briga com os cartões e a capa")
        if anteriores and nome == anteriores[0]:
            nota -= 100; motivos.append("foi a cor do Reel anterior")
        elif nome in anteriores[1:3]:
            nota -= 10; motivos.append("usada há pouco tempo")
        if tema == "alerta" and nome in ("vermelho", "laranja"):
            nota += 15; motivos.append("combina com o assunto (alerta, prejuízo)")
        elif tema == "dinheiro" and nome in ("verde", "dourado"):
            nota += 15; motivos.append("combina com o assunto (lucro, dinheiro)")
        saida.append({"cor": nome, "nota": round(nota, 1), "contraste": round(p20, 1), "motivos": motivos})
    saida.sort(key=lambda x: -x["nota"])
    return {"tema": tema, "ranking": saida}


def resumo(sug, n=3):
    """Linhas curtas para o topo da folha: '1. dourado: contraste alto..., combina com o assunto'."""
    out = []
    for k, s in enumerate(sug["ranking"][:n], 1):
        bons = [m for m in s["motivos"] if not m.startswith(("some em parte", "quase igual", "mesma cor", "foi a cor", "usada"))]
        bons.sort(key=lambda m: 0 if m.startswith("combina") else 1)  # o assunto primeiro, quando conta
        out.append(f"{k}. {s['cor']}: " + "; ".join(bons[:2] or s["motivos"][:1]))
    return out
