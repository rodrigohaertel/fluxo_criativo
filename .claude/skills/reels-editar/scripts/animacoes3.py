# Famílias novas de motion (R046, 04/12/2026), pedido do Rodrigo: "as montagens ficam muito iguais".
# Mesmo padrão do animacoes2.py: um PNG transparente de 1080 × 1920 por quadro, desenhado por cima do vídeo
# (efeito de tela cheia), com o rosto protegido pela caixa c["_rosto"] que o editar_reel.py preenche.
#
#   "impacto":   uma palavra grande entra com escala, leve rotação e uma tremida de 8 quadros, e assenta.
#                c: texto, y (centro, padrão 360), x (padrão 540), tam (padrão 170), largura (padrão 900),
#                estilo ("tarja": placa na cor com letra escura, padrão; "contorno": letra branca com contorno
#                escuro e sombra dura na cor), cor (amarelo, verde, branco, vermelho, laranja), ang (padrão -3).
#   "traco":     traço feito à mão que se desenha até o alvo, com o tremido de caneta do rough.js.
#                c: forma ("circulo", "sublinhado" ou "seta"), alvo ([x0, y0, x1, y1], ou "legenda" e "palavra",
#                que o editar_reel.py troca pela caixa da legenda daquele instante), de ([x, y], começo da seta),
#                cor (padrão amarelo), espessura (padrão 10), desenha (segundos para desenhar, padrão 0,45).
#   "capitulos": pílula "2 DE 3: A CONTA" com a barra de segmentos que avança, no alto da tela.
#                c: parte, total, rotulo, y (padrão 300), cor (padrão amarelo).
#
# Os tempos das marcas chegam em segundos a partir do início do efeito, como no animacoes.py.
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

TINTA, BRANCO = (10, 23, 18, 255), (255, 255, 255, 255)
CORES = {"amarelo": (242, 193, 78, 255), "verde": (61, 220, 132, 255), "branco": (255, 255, 255, 255),
         "vermelho": (226, 64, 48, 255), "laranja": (255, 140, 36, 255), "dourado": (232, 193, 90, 255)}
TOPO, FUNDO = 285, 1635  # área útil da Meta no Reel


def _fonte(fontes, nome, tam):
    return ImageFont.truetype(str(Path(fontes) / nome), max(8, int(round(tam))))


def _ease(p):
    p = min(max(p, 0.0), 1.0)
    return 1 - (1 - p) ** 3


def _ease_back(p, s=1.6):  # passa um pouco do ponto e volta
    p = min(max(p, 0.0), 1.0) - 1
    return p * p * ((s + 1) * p + s) + 1


def _cor(nome, padrao="amarelo"):
    return CORES.get(nome or padrao, CORES[padrao])


def _colar(im, peca, cx, cy, escala=1.0, alfa=1.0, ang=0.0):
    if escala <= 0.01 or alfa <= 0.01: return
    p = peca
    if abs(escala - 1) > 0.004:
        p = p.resize((max(1, int(p.width * escala)), max(1, int(p.height * escala))), Image.LANCZOS)
    if abs(ang) > 0.05:
        p = p.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alfa < 0.999:
        p = p.copy(); p.putalpha(p.getchannel("A").point(lambda v: int(v * alfa)))
    im.alpha_composite(p, (int(round(cx - p.width / 2)), int(round(cy - p.height / 2))))


def _com_sombra(peca, desloc=(0, 10), raio=14, forca=0.5):
    s = Image.new("RGBA", (peca.width + 80, peca.height + 80), (0, 0, 0, 0))
    s.paste((0, 0, 0, 255), (40 + desloc[0], 40 + desloc[1]), peca.getchannel("A").point(lambda v: int(v * forca)))
    s = s.filter(ImageFilter.GaussianBlur(raio))
    s.alpha_composite(peca, (40, 40))
    return s


def _encaixe_vertical(c, cy, alt):
    """Regra de 20/11/2026: motion nunca em cima do rosto. Peça larga (no centro) que cruzaria a cabeça sobe para
    cima dela (ou desce para baixo, se foi pedida abaixo) e encolhe se não couber. Devolve (cy, escala)."""
    cy = min(max(cy, TOPO + alt / 2), FUNDO - alt / 2)
    r = c.get("_rosto")
    if not r: return cy, 1.0
    rx, ry, rw, rh = r
    cima, baixo = ry - rh - 14, ry + rh + 14
    if cy + alt / 2 <= cima or cy - alt / 2 >= baixo: return cy, 1.0
    if cy < ry:  # acima da cabeça
        livre = cima - TOPO
        esc = min(1.0, livre / alt) if livre > 0 else 0.5
        return TOPO + alt * esc / 2 + max(0, livre - alt * esc) / 2, esc
    livre = FUNDO - baixo
    esc = min(1.0, livre / alt) if livre > 0 else 0.5
    return baixo + alt * esc / 2, esc


# ----------------------------------------------------------------------------------------------------
# 1. Impacto: a palavra que dói ("R$ 40 MIL", "À VISTA") entra grande e treme
# ----------------------------------------------------------------------------------------------------
def _peca_impacto(fontes, c):
    txt = c["texto"].upper()
    tam, larg = c.get("tam", 170), c.get("largura", 900)
    estilo, cor = c.get("estilo", "tarja"), _cor(c.get("cor"))
    med = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while tam > 60 and med.textlength(txt, font=_fonte(fontes, "Montserrat-Black.ttf", tam)) > larg - (0.9 * tam if estilo == "tarja" else 0):
        tam -= 4
    f = _fonte(fontes, "Montserrat-Black.ttf", tam)
    l, t, r, b = med.textbbox((0, 0), txt, font=f, anchor="ls")
    tw, th = r - l, b - t
    if estilo == "tarja":
        px, py = round(tam * 0.42), round(tam * 0.20)
        im = Image.new("RGBA", (int(tw + 2 * px), int(th + 2 * py)), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=round(tam * 0.16), fill=cor)
        dr.text((px - l, py - t), txt, font=f, fill=TINTA, anchor="ls")
    else:  # contorno: letra branca, contorno escuro grosso e sombra dura na cor
        bd, sd = max(6, round(tam * 0.07)), max(8, round(tam * 0.09))
        im = Image.new("RGBA", (int(tw + 2 * bd + sd + 10), int(th + 2 * bd + sd + 10)), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        x0, y0 = bd + 5 - l, bd + 5 - t
        dr.text((x0 + sd, y0 + sd), txt, font=f, fill=cor, anchor="ls", stroke_width=bd, stroke_fill=cor)
        dr.text((x0, y0), txt, font=f, fill=BRANCO, anchor="ls", stroke_width=bd, stroke_fill=TINTA)
    return _com_sombra(im)


def quadros_impacto(pasta, c, marcas, fps, fontes):
    peca = _peca_impacto(fontes, c)
    ang = c.get("ang", -3.0)
    giro = peca.rotate(ang, resample=Image.BICUBIC, expand=True)
    cx = c.get("x", 540)
    cy, encaixe = _encaixe_vertical(c, c.get("y", 360), giro.height - 60)
    dura = c["dura"]
    entra, treme = 0.22, 8 / fps
    # na entrada a peça cresce até 1,9x: o tamanho máximo para no limite da cabeça (ALERTA no quadro 0 do R046)
    teto, r = 1.9, c.get("_rosto")
    if r:
        meia = (giro.height - 80) / 2 * encaixe
        livre = (cy - (r[1] + r[3]) - 6) if cy > r[1] else ((r[1] - r[3]) - cy - 6)
        teto = max(1.0, min(teto, livre / meia)) if meia > 0 else teto
    for q in range(int(round(dura * fps))):
        t = q / fps
        im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        if t < entra:
            p = t / entra
            esc = teto - (teto - 1) * _ease_back(p, 1.2)
            a = ang - 9 * (1 - _ease(p))
            alfa = 1.0  # sem transparência: branco meio apagado sobre a camisa vermelha virava rosa (R046)
            dx = dy = 0.0
        else:
            u = t - entra
            esc, a, alfa = 1.0, ang, 1.0
            if u < treme:  # tremida amortecida de 8 quadros
                k = u / treme
                amp = 16 * (1 - k)
                dx, dy = amp * math.sin(k * math.pi * 7), amp * 0.6 * math.cos(k * math.pi * 9)
                a = ang + 1.6 * (1 - k) * math.sin(k * math.pi * 6)
            else:
                dx = dy = 0.0
            if t > dura - 0.18:  # sai encolhendo, sem transparência (ver a entrada)
                k = (t - (dura - 0.18)) / 0.18
                esc = max(1 - _ease(k) * 1.0, 0.0)
        _colar(im, peca, cx + dx, cy + dy, esc * encaixe, alfa, a)
        im.save(pasta / f"{q:04d}.png", compress_level=1)
    return pasta


# ----------------------------------------------------------------------------------------------------
# 2. Traço à mão: círculo, sublinhado ou seta que se desenha (tremido de caneta, como o rough.js)
# ----------------------------------------------------------------------------------------------------
def _ruido(seed):
    rnd = random.Random(seed)
    ondas = [(rnd.uniform(1.5, 3.5), rnd.uniform(0, 2 * math.pi), rnd.uniform(0.4, 1.0)) for _ in range(3)]
    return lambda x: sum(a * math.sin(f * x + ph) for f, ph, a in ondas) / 2.4


def _caminho(c):
    x0, y0, x1, y1 = c["_alvo"] if c.get("_alvo") else c["alvo"]
    forma = c.get("forma", "circulo")
    n = _ruido(c.get("semente", 7))
    pts = []
    if forma == "circulo":
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        rx, ry = (x1 - x0) / 2 + 40, (y1 - y0) / 2 + 30
        ini, volta = math.radians(-160), math.radians(385)  # a caneta passa do ponto de partida, como à mão
        for k in range(161):
            th = ini + volta * k / 160
            j = 1 + 0.045 * n(th) + 0.02 * k / 160
            pts.append((cx + rx * j * math.cos(th), cy + ry * j * math.sin(th) - 6 * math.sin(th * 0.5)))
    elif forma == "sublinhado":
        y = min(y1 + 24, FUNDO - 12)
        for k in range(81):
            u = k / 80
            pts.append((x0 - 14 + (x1 - x0 + 28) * u, y - 7 * u + 3.5 * n(u * 6)))
    else:  # seta: do ponto "de" até a borda do alvo, em curva
        tx, ty = (x0 + x1) / 2, y0 - 12
        sx, sy = c.get("de", [min(x1 + 150, 1000), max(y0 - 230, TOPO + 40)])
        mx, my = (sx + tx) / 2 + 90, (sy + ty) / 2 - 40
        for k in range(81):
            u = k / 80
            x = (1 - u) ** 2 * sx + 2 * (1 - u) * u * mx + u * u * tx
            y = (1 - u) ** 2 * sy + 2 * (1 - u) * u * my + u * u * ty
            pts.append((x + 2.5 * n(u * 8), y + 2.5 * n(u * 8 + 3)))
    return pts


def _desenha(dr, pts, larg, cor, esc):
    p = [(x * esc, y * esc) for x, y in pts]
    if len(p) < 2: return
    dr.line(p, fill=cor, width=round(larg * esc), joint="curve")
    r = larg * esc / 2
    for x, y in (p[0], p[-1]):
        dr.ellipse([x - r, y - r, x + r, y + r], fill=cor)


def quadros_traco(pasta, c, marcas, fps, fontes):
    cor = _cor(c.get("cor"))
    larg = c.get("espessura", 10)
    pts = _caminho(c)
    pts2 = [(x + 3, y - 2) for x, y in pts]  # segunda passada da caneta, mais clara
    forma = c.get("forma", "circulo")
    cabeca = None
    if forma == "seta":
        (ax, ay), (bx, by) = pts[-6], pts[-1]
        ang = math.atan2(by - ay, bx - ax)
        cabeca = [[(bx - 46 * math.cos(ang - s * 0.5), by - 46 * math.sin(ang - s * 0.5)), (bx, by)] for s in (1, -1)]
    xs = [x for x, _ in pts]; ys = [y for _, y in pts]
    m = 60
    caixa = (int(max(min(xs) - m, 0)), int(max(min(ys) - m, 0)), int(min(max(xs) + m, 1080)), int(min(max(ys) + m, 1920)))
    bw, bh = caixa[2] - caixa[0], caixa[3] - caixa[1]
    rel = lambda ps: [(x - caixa[0], y - caixa[1]) for x, y in ps]
    dura, des = c["dura"], c.get("desenha", 0.45)
    S = 2  # desenho em 2x e reduzido: o traço do Pillow não tem antisserrilhado
    for q in range(int(round(dura * fps))):
        t = q / fps
        p = _ease(t / des)
        n1 = max(2, int(len(pts) * p))
        cam = Image.new("RGBA", (bw * S, bh * S), (0, 0, 0, 0)); dr = ImageDraw.Draw(cam)
        _desenha(dr, rel(pts)[:n1], larg, cor, S)
        if t > des * 0.35:
            n2 = max(2, int(len(pts2) * _ease((t - des * 0.35) / des)))
            _desenha(dr, rel(pts2)[:n2], larg * 0.55, cor[:3] + (190,), S)
        if cabeca and t > des:
            k = _ease((t - des) / 0.15)
            for (hx, hy), (tx, ty) in cabeca:
                (hx, hy), (tx, ty) = rel([(hx, hy), (tx, ty)])
                _desenha(dr, [(tx, ty), (tx + (hx - tx) * k, ty + (hy - ty) * k)], larg, cor, S)
        cam = cam.resize((bw, bh), Image.LANCZOS)
        cam = _com_sombra(cam, desloc=(0, 4), raio=6, forca=0.55)
        alfa = 1.0 if t < dura - 0.3 else max((dura - t) / 0.3, 0.0)
        im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        _colar(im, cam, caixa[0] + bw / 2, caixa[1] + bh / 2, 1.0, alfa)
        im.save(pasta / f"{q:04d}.png", compress_level=1)
    return pasta


# ----------------------------------------------------------------------------------------------------
# 3. Capítulos: pílula "2 DE 3: A CONTA" e barra de segmentos que avança, no alto da tela
# ----------------------------------------------------------------------------------------------------
def quadros_capitulos(pasta, c, marcas, fps, fontes):
    total, parte = int(c.get("total", 3)), int(c.get("parte", 1))
    cor = _cor(c.get("cor"))
    f = _fonte(fontes, "Montserrat-Black.ttf", c.get("tam", 40))
    num, rot = f"{parte} DE {total}", (": " + c["rotulo"].upper()) if c.get("rotulo") else ""
    med = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    wn, wr = med.textlength(num, font=f), med.textlength(rot, font=f)
    alt_p = round(c.get("tam", 40) * 1.8)
    larg_p = int(wn + wr + 2 * round(c.get("tam", 40) * 0.7))
    barra_w, barra_h, gap = c.get("largura", 760), 16, 14
    seg = (barra_w - gap * (total - 1)) / total
    y0 = c.get("y", 300)
    alt_total = alt_p + 18 + barra_h
    y0, _ = _encaixe_vertical(c, y0 + alt_total / 2, alt_total)
    y0 -= alt_total / 2
    dura = c["dura"]
    enche_ini, enche = 0.15, 0.6
    for q in range(int(round(dura * fps))):
        t = q / fps
        p_in = _ease(t / 0.25)
        dy = -36 * (1 - p_in)
        alfa = p_in if t < dura - 0.3 else max((dura - t) / 0.3, 0.0)
        cam = Image.new("RGBA", (1080, int(alt_total + 40)), (0, 0, 0, 0)); dr = ImageDraw.Draw(cam)
        xp = 540 - larg_p / 2
        dr.rounded_rectangle([xp, 0, xp + larg_p, alt_p], radius=alt_p // 2, fill=(10, 23, 18, 225))
        tx = xp + round(c.get("tam", 40) * 0.7)
        dr.text((tx, alt_p / 2 + 1), num, font=f, fill=cor, anchor="lm")
        dr.text((tx + wn, alt_p / 2 + 1), rot, font=f, fill=BRANCO, anchor="lm")
        yb = alt_p + 18
        x = 540 - barra_w / 2
        for k in range(1, total + 1):
            dr.rounded_rectangle([x, yb, x + seg, yb + barra_h], radius=barra_h // 2, fill=(255, 255, 255, 95))
            if k < parte: cheio = 1.0
            elif k == parte: cheio = _ease((t - enche_ini) / enche)
            else: cheio = 0.0
            if cheio > 0.02:
                dr.rounded_rectangle([x, yb, x + max(seg * cheio, barra_h), yb + barra_h], radius=barra_h // 2, fill=cor)
            x += seg + gap
        cam = _com_sombra(cam, desloc=(0, 6), raio=10, forca=0.45)
        im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        _colar(im, cam, 540, y0 + dy + cam.height / 2 - 40, 1.0, alfa)
        im.save(pasta / f"{q:04d}.png", compress_level=1)
    return pasta
