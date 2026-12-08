# Estilos da legenda, num lugar só: o editar_reel.py (render) e o folhas.py (folha de escolha) usam as mesmas regras,
# para a folha mostrar exatamente o que vai ao ar.
# 05/11 (R034): o Rodrigo pediu mais variedade de tipo e cor.
# 19/11 (R040): "a legenda está ficando muito igual" (do R030 ao R039 só saíram caixa, contorno e pop).
# Entraram quatro estilos: palavra (uma por vez, grande), aparece (a frase surge conforme a fala),
# marca (marca-texto na cor atrás da palavra dita) e sombra (sombra dura na cor, sem contorno).
from pathlib import Path

FONTES = Path(__file__).resolve().parent.parent / "fonts"

# cor em BGR, no formato do ASS
CORES = {"amarelo": "&H0000E6FF&", "verde": "&H0084DC3D&", "vermelho": "&H005A5AFF&", "laranja": "&H00248CFF&",
         "dourado": "&H005AC1E8&", "branco": "&H00FFFFFF&", "lilas": "&H00FFA8C8&", "rosa": "&H00B67AFF&",
         "ciano": "&H00E6E15C&"}

NOMES = {"contorno": "contorno", "caixa": "caixa escura", "pop": "pop", "faixa": "faixa", "suave": "suave",
         "neon": "neon", "palavra": "uma palavra por vez", "aparece": "frase que aparece",
         "marca": "marca-texto", "sombra": "sombra dura",
         # 19/11 (A57): "não gostei de nenhuma legenda, tem que ter mais opções". Entraram três estilos com a
         # Montserrat (caixa branca, contorno colorido, tarja inclinada) e quatro com letras novas, todas com os
         # acentos do português conferidos (fonts/LICENCA.md).
         "branca": "caixa branca", "contorno_cor": "contorno colorido", "tarja": "tarja inclinada",
         "manchete": "manchete (Anton)", "bebas": "limpa e alta (Bebas Neue)",
         "marcador": "marcador (Permanent Marker)", "revista": "revista (DM Serif Display)"}

_bgr = lambda c: c.replace("&H00", "").rstrip("&")


def estilos(cor_video):
    """fonte, tamanho, texto, contorno, fundo/sombra, BorderStyle, contorno (px), sombra (px), maiúscula"""
    return {
        "contorno": ("Montserrat ExtraBold", 62, "&H00FFFFFF", "&H00000000", "&H80000000", 1, 4, 3, True),
        "caixa":    ("Montserrat ExtraBold", 62, "&H00FFFFFF", "&H00000000", "&H80000000", 1, 4, 3, True),
        "marca":    ("Montserrat ExtraBold", 62, "&H00FFFFFF", "&H00000000", "&H80000000", 1, 4, 3, True),
        "pop":      ("Montserrat Black", 74, "&H00FFFFFF", "&H00000000", "&H00000000", 1, 7, 0, True),
        "faixa":    ("Montserrat Black", 58, "&H0012170A", "&H00" + _bgr(cor_video), "&H00000000", 3, 12, 0, True),
        "suave":    ("Montserrat Bold", 62, "&H00FFFFFF", "&H00000000", "&H96000000", 1, 0, 4, False),
        "neon":     ("Montserrat Black", 66, "&H00FFFFFF", "&H00" + _bgr(cor_video), "&H00000000", 1, 5, 0, True),
        "palavra":  ("Montserrat Black", 104, "&H00FFFFFF", "&H00000000", "&H00000000", 1, 8, 0, True),
        "aparece":  ("Montserrat ExtraBold", 64, "&H00FFFFFF", "&H00000000", "&H80000000", 1, 5, 2, True),
        "sombra":   ("Montserrat Black", 70, "&H00FFFFFF", "&H00000000", "&H00" + _bgr(cor_video), 1, 0, 7, True),
        "branca":   ("Montserrat Black", 58, "&H0012170A", "&H00FFFFFF", "&H00000000", 3, 12, 0, True),
        "contorno_cor": ("Montserrat Black", 70, "&H00FFFFFF", "&H00" + _bgr(cor_video), "&H00000000", 1, 7, 0, True),
        "tarja":    ("Montserrat Black", 58, "&H0012170A", "&H00" + _bgr(cor_video), "&H00000000", 3, 12, 0, True),
        "manchete": ("Anton", 100, "&H00FFFFFF", "&H00000000", "&H80000000", 1, 5, 2, True),
        "bebas":    ("Bebas Neue", 112, "&H00FFFFFF", "&H00000000", "&H80000000", 1, 4, 3, True),
        "marcador": ("Permanent Marker", 76, "&H00FFFFFF", "&H00000000", "&H80000000", 1, 4, 2, True),
        "revista":  ("DM Serif Display", 86, "&H00FFFFFF", "&H00000000", "&H96000000", 1, 3, 3, False),
    }


def abre(est):
    """tag que abre toda linha do estilo"""
    if est == "tarja": return r"{\frz3}"  # a faixa levemente torta, como etiqueta colada
    return r"{\blur6}" if est == "neon" else ""


def tags(est, cor):
    """(tag da palavra dita, tag da palavra-chave, tag que volta ao texto normal)"""
    if est == "pop":
        return r"{\c" + cor + r"\fscx122\fscy122}", r"{\c" + cor + "}", r"{\c&HFFFFFF&\fscx100\fscy100}"
    if est in ("faixa", "tarja"):
        return r"{\c&HFFFFFF&\fscx108\fscy108}", r"{\c&HFFFFFF&}", r"{\c&H12170A&\fscx100\fscy100}"
    if est == "branca":  # caixa branca, letra escura; a palavra dita e a chave vêm na cor
        return r"{\c" + cor + r"\fscx108\fscy108}", r"{\c" + cor + "}", r"{\c&H12170A&\fscx100\fscy100}"
    if est == "contorno_cor":  # letra branca com contorno na cor; a palavra dita inverte (letra na cor, contorno escuro)
        return (r"{\c" + cor + r"\3c&H12170A&\fscx110\fscy110}", r"{\c" + cor + r"\3c&H12170A&}",
                r"{\c&HFFFFFF&\3c" + cor + r"\fscx100\fscy100}")
    if est == "neon":
        return (r"{\c" + cor + r"\3c&HFFFFFF&\bord3\blur0\fscx110\fscy110}", r"{\c" + cor + "}",
                r"{\c&HFFFFFF&\3c" + cor + r"\bord5\blur6\fscx100\fscy100}")
    if est == "sombra":  # a palavra dita troca: letra na cor, sombra escura
        return (r"{\c" + cor + r"\4c&H12170A&\fscx106\fscy106}", r"{\c" + cor + r"\4c&H12170A&}",
                r"{\c&HFFFFFF&\4c" + cor + r"\fscx100\fscy100}")
    if est == "aparece":  # a palavra que acaba de entrar vem na cor e um pouco maior
        return r"{\c" + cor + r"\fscx110\fscy110}", r"{\c" + cor + "}", r"{\c&HFFFFFF&\fscx100\fscy100}"
    return r"{\c" + cor + r"\fscx108\fscy108}", r"{\c" + cor + "}", r"{\c&HFFFFFF&\fscx100\fscy100}"


def pulso_tag(cor, escala=125):
    """Família "pulso" (R046, 04/12/2026): a palavra-chave, no instante em que é dita, cresce de 100 a `escala`%
    em 90 ms, assenta em 112% e troca para a cor do pulso. Os tempos do \\t contam do início do evento, que é o
    início da palavra."""
    meio = 100 + (escala - 100) * 0.48
    return (r"{\c" + cor + r"\fscx100\fscy100\t(0,90,\fscx%d\fscy%d)\t(90,260,\fscx%d\fscy%d)}" % (escala, escala, meio, meio))


def linha(textos, wi, chave_k, cor, est, pulso=None):
    """Texto ASS de um bloco de legenda no instante em que a palavra wi é dita.
    textos: palavras já limpas; chave_k: índices das palavras-chave do bloco.
    pulso: None (padrão, como sempre foi) ou (cor ASS, escala em %): a palavra-chave dita pulsa nessa cor."""
    dita, chv, volta = tags(est, cor)
    if pulso and wi in chave_k and est != "palavra":
        dita = pulso_tag(pulso[0], pulso[1])
        chv = r"{\c" + pulso[0] + "}"
    elif pulso:
        chv = r"{\c" + pulso[0] + "}"
    if est == "palavra":  # só a palavra dita, grande; a palavra-chave vem na cor
        p = textos[wi]
        return (r"{\c" + cor + "}" + p + r"{\c&HFFFFFF&}") if wi in chave_k else p
    out = []
    for k, p in enumerate(textos):
        if est == "aparece" and k > wi:  # a palavra que ainda não foi dita ocupa o lugar, invisível
            out.append(r"{\alpha&HFF&}" + p + r"{\alpha&H00&}")
        elif k == wi:
            out.append(dita + p + volta)
        elif k in chave_k:
            out.append(chv + p + volta)
        else:
            out.append(p)
    return " ".join(out)


class Caixa:
    """Legenda desenhada (caixa e marca): mede a largura das palavras como o libass mede.
    caixa: fundo verde-escuro arredondado atrás da linha e pílula na cor atrás da palavra dita (R029).
    marca: só a pílula na cor atrás da palavra dita, como marca-texto; o texto ganha contorno (R040)."""

    def __init__(self, W, ts):
        from PIL import ImageFont
        from fontTools.ttLib import TTFont
        os2 = TTFont(str(FONTES / "Montserrat-ExtraBold.ttf"))["OS/2"]
        em = 62 * 1000 / (os2.usWinAscent + os2.usWinDescent)  # o libass mede o tamanho pela altura de linha do Windows
        self.fonte = ImageFont.truetype(str(FONTES / "Montserrat-ExtraBold.ttf"), round(em))
        self.W, self.ts = W, ts

    def larg(self, s):
        return self.fonte.getlength(s) + len(s)  # Spacing 1 do estilo

    @staticmethod
    def ret(x0, y0, x1, y1, r):  # retângulo de cantos redondos em desenho ASS
        return (f"m {x0 + r:.0f} {y0:.0f} l {x1 - r:.0f} {y0:.0f} b {x1:.0f} {y0:.0f} {x1:.0f} {y0:.0f} {x1:.0f} {y0 + r:.0f} "
                f"l {x1:.0f} {y1 - r:.0f} b {x1:.0f} {y1:.0f} {x1:.0f} {y1:.0f} {x1 - r:.0f} {y1:.0f} l {x0 + r:.0f} {y1:.0f} "
                f"b {x0:.0f} {y1:.0f} {x0:.0f} {y1:.0f} {x0:.0f} {y1 - r:.0f} l {x0:.0f} {y0 + r:.0f} b {x0:.0f} {y0:.0f} {x0:.0f} {y0:.0f} {x0 + r:.0f} {y0:.0f}")

    def eventos(self, pal, wi, chave_k, cor, a, b, yb, est="caixa"):
        """pal: palavras limpas; yb = base do texto. Camada 0: caixa; 1: pílula da palavra dita; 2: texto."""
        ts, ret, larg = self.ts, self.ret, self.larg
        esp = larg(" ")
        tw = sum(larg(p) for p in pal) + esp * (len(pal) - 1)
        x0 = self.W / 2 - tw / 2
        topo, base = yb - 50, yb - 14  # do topo da maiúscula até a linha de base
        out = []
        if est == "caixa":
            out.append(f"Dialogue: 0,{ts(a)},{ts(b)},Leg,,0,0,0,,{{\\an7\\pos(0,0)\\p1\\bord0\\shad0\\1c&H12170A&\\1a&H26&}}"
                       + ret(x0 - 30, topo - 14, x0 + tw + 30, base + 14, 26) + "{\\p0}")
        px = x0 + sum(larg(p) + esp for p in pal[:wi])
        out.append(f"Dialogue: 1,{ts(a)},{ts(b)},Leg,,0,0,0,,{{\\an7\\pos(0,0)\\p1\\bord0\\shad0\\1c{cor}\\1a&H00&}}"
                   + ret(px - 12, topo - 4, px + larg(pal[wi]) + 12, base + 4, 16) + "{\\p0}")
        txt = []
        for k, p_ in enumerate(pal):
            if k == wi: txt.append(r"{\c&H12170A&\bord0}" + p_ + (r"{\c&HFFFFFF&\bord4}" if est == "marca" else r"{\c&HFFFFFF&}"))
            elif k in chave_k: txt.append(r"{\c" + cor + "}" + p_ + r"{\c&HFFFFFF&}")
            else: txt.append(p_)
        borda = r"\bord4\shad2\3c&H000000&" if est == "marca" else r"\bord0\shad0"
        out.append(f"Dialogue: 2,{ts(a)},{ts(b)},Leg,,0,0,0,,{{\\an1\\pos({x0:.0f},{yb}){borda}}}" + " ".join(txt))
        return out


def cabecalho(W, H, est, cor_video, leg_y):
    e = estilos(cor_video).get(est) or estilos(cor_video)["contorno"]
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Leg,{e[0]},{e[1]},{e[2]},&H00FFFFFF,{e[3]},{e[4]},0,0,0,0,100,100,1,0,{e[5]},{e[6]},{e[7]},2,60,60,{H - leg_y},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
