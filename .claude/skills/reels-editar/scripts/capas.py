# Cinco capas em cinco layouts diferentes, para a rodada 1 única (pedido do Rodrigo de 04/12/2026, no R046:
# "as capas estão ficando todas iguais"). Pesquisa por trás dos layouts: references/capas-layouts.md.
#
# Uso:
#   py -3 capas.py "pasta da peça" capas.json            gera _CAPA5_{n}_R0XX.png e a folha _CAPAS5_R0XX.jpg
#   py -3 capas.py "pasta da peça" capas.json --so 3     gera só a capa 3 (a escolhida) como CAPA_R0XX_Nome.png
#
# capas.json (em Edicao/ ou caminho completo):
# {"foto": "R046_foto_capa.jpg", "rosto": [0.52, 0.30], "tag": "DONO DE RESTAURANTE",
#  "rosto": centro do rosto na foto, em fração da tela (ler na folha; no R046, pose de 152,5 s: [0.52, 0.46])
#  "capas": [
#   {"layout": "bomba",   "linha1": "R$ 40 MIL", "linha2": "EM JANEIRO"},
#   {"layout": "numero",  "numero": "R$ 40 MIL", "rotulo": "DE NOTAS VENCEM JUNTAS", "fundo": "verde"},
#   {"layout": "antes_depois", "cima_rotulo": "DEZEMBRO", "cima": "CAIXA CHEIO", "baixo_rotulo": "JANEIRO",
#                               "baixo": "R$ 40 MIL VENCEM", "riscar_cima": true},
#   {"layout": "faixas",  "linhas": ["COMPRAR A PRAZO", "EM DEZEMBRO", "PESA EM JANEIRO"], "destaque": 2},
#   {"layout": "versus",  "a": "À VISTA", "b": "A PRAZO", "a_sub": "SAI EM DEZEMBRO", "b_sub": "VENCE EM JANEIRO"}]}
#
# Os cinco layouts (todos 1080 x 1920, tag em y 330, texto entre y 285 e 1635, a zona da grade):
#   bomba         rosto grande (close) embaixo e uma ou duas palavras gigantes em cima, na faixa creme  -> rosto
#   numero        o número ocupa a tela, rótulo embaixo e o rosto num selo redondo                       -> número
#   antes_depois  tela dividida ao meio, em cima o antes (riscado) e embaixo o depois                    -> número
#   faixas        a foto inteira, a headline em faixas escuras arredondadas, uma palavra em destaque     -> rosto
#   versus        duas colunas coloridas (o dilema) e o rosto no meio, embaixo                           -> rosto
# Regras de texto (VTSD): afirma, nunca pergunta; sem travessão e sem exclamação; até 5 palavras por linha;
# o número da capa é o mesmo da fala; nunca rosa; base clara por padrão.
import argparse, html, json, re, subprocess, sys
from pathlib import Path
from PIL import Image

FERR = Path(__file__).resolve().parent
sys.path.insert(0, str(FERR))
from ambiente import pasta_da_peca, pasta_edicao
from telas import chrome

ap = argparse.ArgumentParser()
ap.add_argument("pasta"); ap.add_argument("spec"); ap.add_argument("--so", type=int)
a = ap.parse_args()
pasta = pasta_da_peca(a.pasta)
codigo = re.match(r"(RM\d{3}|[RA]\d{2,3})", pasta.name).group(1)
nome = pasta.name.split(" - ", 1)[1].split(" - ")[0] if " - " in pasta.name else codigo
edicao = pasta_edicao(pasta, criar=True)
spec_arq = Path(a.spec) if Path(a.spec).is_absolute() else edicao / a.spec
spec = json.loads(spec_arq.read_text(encoding="utf-8"))
foto = (edicao / spec["foto"]).as_uri()
fx, fy = spec.get("rosto", [0.5, 0.33])
tag = html.escape(spec.get("tag", "DONO DE RESTAURANTE"))
e = lambda s: html.escape(str(s))

CSS = """
:root{--creme:#F7F2E8;--manteiga:#F6E7C4;--tinta:#0A1712;--verde:#0F5C2E;--terracota:#B9532F;--terracota-clara:#E8794F;}
*{box-sizing:border-box;margin:0;padding:0;}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000;}
body{font-family:"Inter","Segoe UI",Arial,sans-serif;}
.art{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--creme);}
.foto{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;}
.tag{position:absolute;left:50%;top:330px;transform:translateX(-50%);z-index:9;white-space:nowrap;background:var(--verde);
     color:var(--manteiga);border-radius:100px;padding:10px 26px 11px;font-size:28px;line-height:1;letter-spacing:.24em;font-weight:800;}
.tag.clara{background:var(--manteiga);color:var(--tinta);}
.c{position:absolute;left:0;right:0;text-align:center;font-weight:900;letter-spacing:-.035em;line-height:.95;z-index:8;}
"""

def pagina(corpo):
    return ("<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'>"
            "<link href='https://fonts.googleapis.com/css2?family=Inter:wght@600;700;800;900&display=swap' rel='stylesheet'>"
            f"<style>{CSS}</style></head><body><div class='art'>{corpo}</div></body></html>")

def tamanho(txt, base, larg=960):
    # encolhe a fonte para a linha caber na largura (Inter 900, cerca de 0,62 da altura por caractere em maiúscula)
    return min(base, int(larg / max(len(txt), 1) / 0.62))

def bomba(c):
    # close: a foto cresce 1,35 vez em volta do rosto e desce, para o rosto ocupar de y 760 a 1635
    l1, l2 = c.get("linha1", ""), c.get("linha2", "")
    s1, s2 = tamanho(l1, 210), tamanho(l2, 150)
    return (f"<img class='foto' src='{foto}' style='transform-origin:{fx*100:.1f}% {fy*100:.1f}%;"
            f"transform:translateY({int(1150 - fy*1920)}px) scale(1.35)'>"
            "<div style='position:absolute;left:0;right:0;top:0;height:760px;background:var(--creme);z-index:5'></div>"
            "<div style='position:absolute;left:0;right:0;top:760px;height:140px;z-index:5;"
            "background:linear-gradient(var(--creme),rgba(247,242,232,0))'></div>"
            f"<div class='tag'>{tag}</div>"
            f"<div class='c' style='top:420px;font-size:{s1}px;color:var(--verde)'>{e(l1)}</div>"
            f"<div class='c' style='top:{420 + s1 + 20}px;font-size:{s2}px;color:var(--terracota)'>{e(l2)}</div>")

def numero(c):
    fundo = c.get("fundo", "creme")
    bg, cor_rot, tag_cls = (("var(--verde)", "var(--manteiga)", "clara") if fundo == "verde"
                            else ("var(--creme)", "var(--tinta)", ""))
    n = c["numero"]; s = tamanho(n, 400, 1000)
    # selo: o rosto recortado num círculo de 300 px; a foto é posicionada para o rosto cair no centro do círculo
    esc = 0.75
    off_x, off_y = 150 - fx * 1080 * esc, 150 - fy * 1920 * esc
    return (f"<div style='position:absolute;inset:0;background:{bg}'></div><div class='tag {tag_cls}'>{tag}</div>"
            f"<div class='c' style='top:{860 - s//2}px;font-size:{s}px;color:var(--terracota)'>{e(n)}</div>"
            f"<div class='c' style='top:{900 + s//2}px;font-size:{tamanho(c.get('rotulo',''), 64)}px;font-weight:800;"
            f"letter-spacing:-.01em;color:{cor_rot}'>{e(c.get('rotulo',''))}</div>"
            "<div style='position:absolute;left:390px;top:1290px;width:300px;height:300px;border-radius:50%;overflow:hidden;"
            "border:10px solid var(--terracota);z-index:8;background:#222'>"
            f"<img src='{foto}' style='position:absolute;left:{off_x:.0f}px;top:{off_y:.0f}px;width:{1080*esc:.0f}px;"
            f"height:{1920*esc:.0f}px;max-width:none'></div>")

def antes_depois(c):
    risco = ("<div style='position:absolute;left:90px;right:90px;top:{y}px;height:16px;background:var(--terracota);"
             "transform:rotate(-4deg);z-index:9;border-radius:8px'></div>")
    cima, baixo = c["cima"], c["baixo"]
    sc, sb = tamanho(cima, 170), tamanho(baixo, 190)
    out = ("<div style='position:absolute;left:0;right:0;top:0;height:960px;background:var(--creme)'></div>"
           "<div style='position:absolute;left:0;right:0;top:960px;height:960px;background:var(--verde)'></div>"
           f"<div class='tag'>{tag}</div>"
           f"<div class='c' style='top:470px;font-size:56px;font-weight:800;letter-spacing:.12em;color:var(--terracota)'>{e(c.get('cima_rotulo',''))}</div>"
           f"<div class='c' style='top:560px;font-size:{sc}px;color:var(--tinta)'>{e(cima)}</div>"
           f"<div class='c' style='top:1090px;font-size:56px;font-weight:800;letter-spacing:.12em;color:var(--terracota-clara)'>{e(c.get('baixo_rotulo',''))}</div>"
           f"<div class='c' style='top:1180px;font-size:{sb}px;color:var(--manteiga)'>{e(baixo)}</div>")
    if c.get("riscar_cima"): out += risco.format(y=560 + sc // 2 - 8)
    return out

def faixas(c):
    linhas, d = c["linhas"], c.get("destaque", -1)
    # a foto desce para o rosto cair em y 1250 e as faixas ficarem acima da cabeça (rosto nunca atrás do texto)
    out = ("<div style='position:absolute;inset:0;background:var(--tinta)'></div>"
           f"<img class='foto' src='{foto}' style='transform:translateY({max(0, int(1250 - fy*1920))}px)'>"
           "<div style='position:absolute;inset:0;background:linear-gradient(rgba(10,23,18,.35),rgba(10,23,18,0) 45%)'></div>"
           f"<div class='tag clara'>{tag}</div>")
    y = 430
    for k, l in enumerate(linhas):
        s = tamanho(l, 92, 900)
        cor = "var(--manteiga)" if k == d else "#fff"
        out += (f"<div style='position:absolute;left:0;right:0;top:{y}px;text-align:center;z-index:8'>"
                f"<span style='display:inline-block;background:{'var(--terracota)' if k == d else 'var(--tinta)'};color:{cor};"
                f"font-weight:900;font-size:{s}px;letter-spacing:-.02em;line-height:1;padding:18px 30px 20px;border-radius:22px'>{e(l)}</span></div>")
        y += s + 62
    return out

def versus(c):
    sa, sb = tamanho(c["a"], 120, 470), tamanho(c["b"], 120, 470)
    sub = lambda t, cor: (f"<div style='margin-top:22px;font-size:{tamanho(t, 42, 440)}px;font-weight:800;letter-spacing:-.01em;"
                          f"color:{cor};line-height:1.1'>{e(t)}</div>")
    return (f"<img class='foto' src='{foto}' style='transform-origin:{fx*100:.1f}% {fy*100:.1f}%;"
            f"transform:translateY({int(1300 - fy*1920)}px) scale(1.1)'>"
            "<div style='position:absolute;left:0;top:0;width:540px;height:1060px;background:var(--verde);z-index:5'></div>"
            "<div style='position:absolute;left:540px;top:0;width:540px;height:1060px;background:var(--terracota);z-index:5'></div>"
            "<div style='position:absolute;left:0;right:0;top:1060px;height:120px;z-index:5;"
            "background:linear-gradient(rgba(10,23,18,.85),rgba(10,23,18,0))'></div>"
            f"<div class='tag clara'>{tag}</div>"
            f"<div style='position:absolute;left:0;width:540px;top:520px;text-align:center;z-index:8;color:var(--manteiga)'>"
            f"<div style='font-size:{sa}px;font-weight:900;letter-spacing:-.03em;line-height:.95'>{e(c['a'])}</div>"
            f"{sub(c.get('a_sub',''), 'var(--manteiga)')}</div>"
            f"<div style='position:absolute;left:540px;width:540px;top:520px;text-align:center;z-index:8;color:#fff'>"
            f"<div style='font-size:{sb}px;font-weight:900;letter-spacing:-.03em;line-height:.95'>{e(c['b'])}</div>"
            f"{sub(c.get('b_sub',''), '#fff')}</div>"
            "<div style='position:absolute;left:470px;top:880px;width:140px;height:140px;border-radius:50%;background:var(--tinta);"
            "color:var(--manteiga);z-index:9;display:flex;align-items:center;justify-content:center;font-size:54px;font-weight:900'>OU</div>")

LAYOUTS = {"bomba": bomba, "numero": numero, "antes_depois": antes_depois, "faixas": faixas, "versus": versus}
NOMES = {"bomba": "rosto + palavra gigante", "numero": "número que ocupa a tela", "antes_depois": "antes e depois",
         "faixas": "foto + faixas de texto", "versus": "dilema, um contra o outro"}

def exportar(html_txt, destino):
    arq = edicao / f"_capa5_tmp_{destino.stem}.html"
    arq.write_text(html_txt, encoding="utf-8")
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1920", "--virtual-time-budget=4000", f"--screenshot={destino}", arq.as_uri()],
                   check=True, capture_output=True)
    arq.unlink()
    return destino

capas = spec["capas"]
if a.so:
    c = capas[a.so - 1]
    print(exportar(pagina(LAYOUTS[c["layout"]](c)), pasta / f"CAPA_{codigo}_{nome}.png"))
    sys.exit()

pngs = [exportar(pagina(LAYOUTS[c["layout"]](c)), edicao / f"_CAPA5_{k + 1}_{codigo}.png") for k, c in enumerate(capas)]
# folha: as cinco lado a lado, numeradas, com o nome do layout
from PIL import ImageDraw, ImageFont
from ambiente import FONTES
F = lambda n: ImageFont.truetype(str(FONTES / "Montserrat-ExtraBold.ttf"), n)
esc = 0.42; w, h = int(1080 * esc), int(1920 * esc)
folha = Image.new("RGB", (len(pngs) * w + (len(pngs) + 1) * 16, h + 32 + 70), (29, 29, 29))
d = ImageDraw.Draw(folha)
for k, (p, c) in enumerate(zip(pngs, capas)):
    x = 16 + k * (w + 16)
    folha.paste(Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS), (x, 16))
    d.text((x + 6, h + 30), f"{k + 1}. {NOMES[c['layout']]}", font=F(26), fill=(246, 231, 196))
saida = edicao / f"_CAPAS5_{codigo}.jpg"
folha.save(saida, quality=90); print(saida)
