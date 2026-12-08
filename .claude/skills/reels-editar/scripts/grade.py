# Mostra como a capa vertical (9:16) aparece na grade do perfil do Instagram (recorte 3:4 do centro).
# Para cada capa: à esquerda, a capa inteira com a faixa que some na grade escurecida e as linhas do corte;
# à direita, o recorte 3:4 exatamente como o feed mostra.
# Regra (R047, 08/12/2026): todo texto da capa fica entre y 280 e 1640 (o corte vai de 240 a 1680).
# Uso: py -3 grade.py SAIDA.jpg CAPA1.png [CAPA2.png ...]
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

saida, capas = Path(sys.argv[1]), [Path(p) for p in sys.argv[2:]]
W, H = 1080, 1920
TOPO, BASE = (H - W * 4 // 3) // 2, (H + W * 4 // 3) // 2  # 240 e 1680
ESC = 0.4
cw, ch = int(W * ESC), int(H * ESC)
gw, gh = int(W * ESC), int((BASE - TOPO) * ESC)
folha = Image.new("RGB", (len(capas) * (cw + gw + 60) + 40, ch + 110), "#e9e6df")
d = ImageDraw.Draw(folha)
try:
    fonte = ImageFont.truetype("arialbd.ttf", 22)
except OSError:
    fonte = ImageFont.load_default()
x = 40
for p in capas:
    im = Image.open(p).convert("RGB").resize((W, H))
    marcada = im.copy()
    sombra = Image.new("RGB", (W, H), "black")
    for a, b in ((0, TOPO), (BASE, H)):
        faixa = Image.blend(im.crop((0, a, W, b)), sombra.crop((0, a, W, b)), 0.6)
        marcada.paste(faixa, (0, a))
    dm = ImageDraw.Draw(marcada)
    for y in (TOPO, BASE):
        dm.line([(0, y), (W, y)], fill="#ff2d2d", width=6)
    folha.paste(marcada.resize((cw, ch)), (x, 60))
    folha.paste(im.crop((0, TOPO, W, BASE)).resize((gw, gh)), (x + cw + 20, 60))
    d.text((x, 20), p.stem, fill="#14181B", font=fonte)
    d.text((x + cw + 20, 60 + gh + 12), "como fica na grade", fill="#14181B", font=fonte)
    x += cw + gw + 60
folha.save(saida, quality=88)
print(saida)
