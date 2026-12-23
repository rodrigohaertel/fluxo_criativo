# Legendas animadas pela HyperFrames (08/12/2026, amostra do A52 aprovada pelo Rodrigo: "gostei de vários").
# Seis estilos que o ASS não faz, porque cada palavra tem movimento próprio:
#   editorial  ênfase editorial: linha fina em Inter e a palavra-chave grande em Playfair itálico, na cor do vídeo
#   corre      fundo que corre: bloco na cor do vídeo desliza atrás de cada palavra dita (a palavra-chave fica marcada)
#   impacto    palavra no impacto: uma palavra por vez, grande (League Gothic), entrando de lados alternados
#   pilula     karaokê em pílula: frase numa cápsula clara, a palavra dita escurece (a chave ganha fundo na cor)
#   cortina    cortina por palavra: cada palavra é revelada da esquerda para a direita; a chave fica na cor
#   peso       peso que muda: letra fina que fica grossa na hora em que é dita; a chave fica na cor
# O editar_reel.py monta as aparições (os mesmos blocos e posições da legenda ASS), este módulo escreve o projeto
# HyperFrames e grava uma camada transparente (MOV ProRes 4444) que a render sobrepõe no lugar da legenda.ass.
# O folhas.py usa o mesmo módulo para as folhas de escolha (o que a folha mostra é o que vai ao ar).
import html, json, re, shutil, subprocess
from pathlib import Path

NOMES = {"editorial": "ênfase editorial", "corre": "fundo que corre", "impacto": "palavra no impacto",
         "pilula": "karaokê em pílula", "cortina": "cortina por palavra", "peso": "peso que muda"}
MAIUSCULA = {"corre", "impacto", "cortina"}
GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"


def eh_hf(estilo):
    return estilo in NOMES


def cli():
    """Caminho do plugin-cli.mjs da HyperFrames instalada (a versão mais nova do cache de plugins)."""
    base = Path.home() / ".claude/plugins/cache/hyperframes/hyperframes"
    achados = sorted(base.glob("*/skills/hyperframes/scripts/plugin-cli.mjs"),
                     key=lambda p: [int(x) if x.isdigit() else 0 for x in p.parts[-5].split(".")])
    if not achados:
        raise SystemExit("SEM_HYPERFRAMES: a HyperFrames não está instalada (plugin hyperframes). "
                         "Instale o plugin ou escolha um estilo de legenda do ASS.")
    return str(achados[-1])


def hexcor(ass):
    """'&H00BBGGRR&' (cor do ASS) -> '#RRGGBB'."""
    v = ass.replace("&H00", "").replace("&H", "").rstrip("&")[-6:]
    return f"#{v[4:6]}{v[2:4]}{v[0:2]}"


def clara(hx):
    r, g, b = (int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.5


def _limpa(t, maiuscula):
    t = re.sub(r"(?<!\d)[.,]|[.,](?!\d)|[!?]", "", t)
    return t.upper() if maiuscula else t


def _esc(t):
    return html.escape(t, quote=False)


CSS = """
#root { position: absolute; inset: 0; font-family: Montserrat, sans-serif; }
#root .lh-sec { position: absolute; inset: 0; }
#root .lh-fundo { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
#root .lh-ap { position: absolute; left: 60px; right: 60px; }
#root .lh-grupo { opacity: 0; }
/* ênfase editorial */
#root .ed-l1, #root .ed-l2 { display: flex; width: max-content; gap: 16px; align-items: baseline; white-space: nowrap; }
#root .ed-l2 { margin-top: 4px; }
#root .ed-w { display: inline-block; color: #f7f2e8; font-family: Inter, sans-serif; font-weight: 500; font-size: 62px;
  transform-origin: 0% 100%; text-shadow: 0 2px 12px rgba(0,0,0,0.6), 0 4px 24px rgba(0,0,0,0.35); }
#root .ed-e { font-family: "Playfair Display", serif; font-style: italic; font-weight: 800; font-size: 128px; line-height: 0.95; }
/* fundo que corre */
#root .hl-g { display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 10px; }
#root .hl-w { position: relative; display: inline-block; padding: 6px 14px 10px; font-weight: 800; font-size: 74px;
  line-height: 1; text-shadow: 0 6px 18px rgba(0,0,0,0.45); }
#root .hl-bg { position: absolute; inset: 0; border-radius: 12px; transform-origin: 0% 50%; opacity: 0; }
#root .hl-t { position: relative; }
/* palavra no impacto */
#root .sl-w { position: absolute; left: 0; right: 0; text-align: center; font-family: "League Gothic", sans-serif;
  font-weight: 400; font-size: 210px; line-height: 1; letter-spacing: 0.02em; color: #fff; opacity: 0;
  text-shadow: 0 0 6px rgba(0,0,0,0.8), 0 8px 30px rgba(0,0,0,0.7); }
/* karaokê em pílula */
#root .pk-g { display: flex; justify-content: center; }
#root .pk-p { max-width: 960px; padding: 18px 44px 22px; border-radius: 26px; background: #ece9e3; text-align: center;
  font-weight: 700; font-size: 64px; line-height: 1.15; color: #a7a39c; box-shadow: 0 10px 30px rgba(0,0,0,0.25); }
#root .pk-w { display: inline-block; padding: 0 6px; border-radius: 12px; }
/* cortina por palavra */
#root .cw-g { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px 22px; }
#root .cw-w { display: inline-block; font-weight: 800; font-size: 80px; color: #fff; line-height: 1.05;
  clip-path: inset(0% 100% 0% 0%); text-shadow: 0 6px 18px rgba(0,0,0,0.5); }
/* peso que muda */
#root .ws-g { text-align: center; font-weight: 300; font-size: 78px; line-height: 1.12; letter-spacing: -0.02em;
  text-shadow: 0 0 5px rgba(0,0,0,0.75), 0 3px 14px rgba(0,0,0,0.6); }
#root .ws-c { position: relative; display: inline-block; }
#root .ws-f { visibility: hidden; font-weight: 900; }
#root .ws-t { position: absolute; left: 0; right: 0; top: 0; text-align: center; color: rgba(255,255,255,0.85); font-weight: 300; }
"""


def _css(escala=1.0):
    """O CSS dos estilos com a letra na escala pedida (só o font-size muda; posição e tempo ficam iguais)."""
    if abs(escala - 1.0) < 1e-6:
        return CSS
    return re.sub(r"font-size: (\d+)px", lambda m: f"font-size: {round(int(m.group(1)) * escala)}px", CSS)


class _Cena:
    def __init__(self, W, H):
        self.W, self.H, self.n = W, H, 0
        self.html, self.js, self.fit = [], [], []

    def id(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def aparicao(self, est, ap, cor):
        """ap: {"ini", "fim", "y", "ancora": "base"|"centro", "entra": bool, "palavras": [{"t","s","e","chave"}],
        "proxima": início da palavra seguinte ao bloco (para a palavra no impacto)}"""
        ini, fim, W = ap["ini"], ap["fim"], self.W
        larg = W - 120
        pos = (f"bottom:{self.H - ap['y']}px" if ap.get("ancora", "base") == "base"
               else f"top:{ap['y']}px;transform:translateY(-50%)")
        g = self.id("g")
        pal = [dict(p, t=_limpa(p["t"], est in MAIUSCULA)) for p in ap["palavras"]]
        pal = [p for p in pal if p["t"].strip()]
        if not pal:
            return
        txt = " ".join(p["t"] for p in pal)
        js, h = self.js, []
        escura = "#0a1712"
        entra = ap.get("entra", True)

        if est == "editorial":
            ks = [k for k, p in enumerate(pal) if p.get("chave")] or [len(pal) - 1]
            k0 = ks[0]
            l1, l2 = pal[:k0], pal[k0:]
            ids1 = [self.id("w") for _ in l1]; ids2 = [self.id("w") for _ in l2]; i2 = self.id("l")
            w1 = "".join(f'<span id="{i}" class="ed-w">{_esc(p["t"])}</span>' for i, p in zip(ids1, l1))
            w2 = "".join(f'<span id="{i}" class="ed-w{" ed-e" if (p.get("chave") or k0 + k in ks) else ""}"'
                         f'{" style=\"color:" + cor + "\"" if (p.get("chave") or k0 + k in ks) else ""}>{_esc(p["t"])}</span>'
                         for k, (i, p) in enumerate(zip(ids2, l2)))
            h.append(f'<div id="{g}" class="lh-grupo"><div class="ed-l1">{w1}</div><div id="{i2}" class="ed-l2">{w2}</div></div>')
            # cada linha encolhe até caber na largura (a fonte da chave é a Playfair itálica, mais larga)
            self.fit.append(f'caber("#{g} .ed-l1", {larg}); caber("#{i2}", {larg - 40});')
            for i, p in zip(ids1, l1):
                js.append(f'tl.fromTo("#{i}", {{opacity: 0, scale: 1.12}}, {{opacity: 1, scale: 1, duration: 0.12, ease: "power2.out"}}, {p["s"]:.3f});')
            js.append(f'tl.fromTo("#{i2}", {{opacity: 0, x: -700}}, {{opacity: 1, x: 0, duration: 0.24, ease: "power3.out"}}, {l2[0]["s"]:.3f});')
            self.html.append(f'<div class="lh-ap" style="{pos};left:70px;right:70px">{"".join(h)}</div>')

        elif est == "corre":
            fg = escura if clara(cor) else "#ffffff"
            spans, ids = [], []
            for p in pal:
                b = self.id("b"); t = self.id("t"); ids.append((b, t, p))
                spans.append(f'<span class="hl-w"><span id="{b}" class="hl-bg" style="background:{cor}"></span>'
                             f'<span id="{t}" class="hl-t" style="color:#fff">{_esc(p["t"])}</span></span>')
            h.append(f'<div id="{g}" class="lh-grupo hl-g">{"".join(spans)}</div>')
            self.fit.append(f'caberLinhas("#{g}", ".hl-w", {larg}, 2);')
            for b, t, p in ids:
                d = max(0.05, min(0.15, p["e"] - p["s"]))
                js.append(f'tl.fromTo("#{b}", {{opacity: 0, scaleX: 0}}, {{opacity: 1, scaleX: 1, duration: {d:.2f}, ease: "power2.out"}}, {p["s"]:.3f});')
                js.append(f'tl.to("#{t}", {{color: "{fg}", duration: 0.06}}, {p["s"]:.3f});')
                if not p.get("chave"):
                    js.append(f'tl.to("#{b}", {{opacity: 0, duration: 0.1, ease: "power2.in"}}, {max(p["e"], p["s"] + d + 0.02):.3f});')
                    js.append(f'tl.to("#{t}", {{color: "#ffffff", duration: 0.1}}, {max(p["e"], p["s"] + d + 0.02):.3f});')
            self.html.append(f'<div class="lh-ap" style="{pos}">{"".join(h)}</div>')

        elif est == "impacto":
            # uma palavra por vez; cada uma fica até a próxima começar (no máximo 0,35 s depois de terminar)
            for k, p in enumerate(pal):
                a = max(p["s"] - 0.03, ini)
                prox = pal[k + 1]["s"] if k + 1 < len(pal) else ap.get("proxima", fim)
                b = min(prox - 0.04, p["e"] + 0.35, fim) if k + 1 < len(pal) else min(fim, max(p["e"] + 0.35, prox - 0.04))
                if b - a < 0.08 or a >= fim:
                    continue
                i = self.id("s")
                cor_w = f' style="color:{cor}"' if p.get("chave") else ""
                h.append(f'<div id="{i}" class="sl-w"{cor_w}>{_esc(p["t"])}</div>')
                self.fit.append(f'caberUma("#{i}", {larg});')
                modo = k % 4
                de = ["{y: -120, opacity: 0}", "{x: -300, opacity: 0}", "{x: 300, opacity: 0}", "{scale: 0.4, opacity: 0}"][modo]
                dur = round(max(0.04, min([0.22, 0.2, 0.2, 0.24][modo], (b - a) - 0.1)), 3)
                para = ["{y: 0, opacity: 1, duration: %s, ease: \"back.out(1.7)\"}", "{x: 0, opacity: 1, duration: %s, ease: \"expo.out\"}",
                        "{x: 0, opacity: 1, duration: %s, ease: \"expo.out\"}", "{scale: 1, opacity: 1, duration: %s, ease: \"back.out(2.2)\"}"][modo] % dur
                js.append(f'tl.fromTo("#{i}", {de}, {para}, {a:.3f});')
                js.append(f'tl.to("#{i}", {{opacity: 0, duration: 0.06, ease: "power2.in"}}, {b - 0.06:.3f});')
            # a palavra fica centrada na linha da legenda (a altura da League Gothic a 210 px é cerca de 210)
            topo = ap["y"] - 230 if ap.get("ancora", "base") == "base" else ap["y"] - 105
            self.html.append(f'<div class="lh-ap" style="top:{topo}px;height:230px;left:0;right:0">{"".join(h)}</div>')
            return  # sem grupo: cada palavra tem a própria janela

        elif est == "pilula":
            ids = []
            for p in pal:
                i = self.id("p"); ids.append((i, p))
            ws = " ".join(f'<span id="{i}" class="pk-w">{_esc(p["t"])}</span>' for i, p in ids)
            h.append(f'<div id="{g}" class="lh-grupo pk-g"><div class="pk-p">{ws}</div></div>')
            self.fit.append(f'caberLinhas("#{g} .pk-p", ".pk-w", {larg - 100}, 2);')
            for i, p in ids:
                if p.get("chave"):
                    fg = escura if clara(cor) else "#ffffff"
                    js.append(f'tl.to("#{i}", {{color: "{fg}", backgroundColor: "{cor}", duration: 0.1, ease: "none"}}, {max(ini, p["s"] - 0.05):.3f});')
                else:
                    js.append(f'tl.to("#{i}", {{color: "#16201b", duration: 0.1, ease: "none"}}, {max(ini, p["s"] - 0.05):.3f});')
            self.html.append(f'<div class="lh-ap" style="{pos}">{"".join(h)}</div>')

        elif est == "cortina":
            ids = []
            for p in pal:
                i = self.id("c"); ids.append((i, p))
            ws = "".join(f'<span id="{i}" class="cw-w">{_esc(p["t"])}</span>' for i, p in ids)
            h.append(f'<div id="{g}" class="lh-grupo cw-g">{ws}</div>')
            self.fit.append(f'caberLinhas("#{g}", ".cw-w", {larg}, 2);')
            for i, p in ids:
                js.append(f'tl.fromTo("#{i}", {{clipPath: "inset(0% 100% 0% 0%)"}}, {{clipPath: "inset(0% 0% 0% 0%)", duration: 0.3, ease: "power2.out"}}, {p["s"]:.3f});')
                if p.get("chave"):
                    js.append(f'tl.to("#{i}", {{color: "{cor}", duration: 0.05}}, {p["s"] + 0.1:.3f});')
                else:
                    js.append(f'tl.to("#{i}", {{color: "rgba(255,255,255,0.6)", duration: 0.2}}, {max(p["e"], p["s"] + 0.32):.3f});')
            self.html.append(f'<div class="lh-ap" style="{pos}">{"".join(h)}</div>')

        elif est == "peso":
            ids = []
            for p in pal:
                i = self.id("p"); ids.append((i, p))
            ws = " ".join(f'<span class="ws-c"><span class="ws-f">{_esc(p["t"])}</span><span id="{i}" class="ws-t">{_esc(p["t"])}</span></span>'
                          for i, p in ids)
            h.append(f'<div id="{g}" class="lh-grupo ws-g">{ws}</div>')
            self.fit.append(f'caberLinhas("#{g}", ".ws-c", {larg}, 2);')
            for i, p in ids:
                c = cor if p.get("chave") else "#ffffff"
                js.append(f'tl.to("#{i}", {{fontWeight: 900, color: "{c}", duration: 0.18, ease: "power2.out"}}, {p["s"]:.3f});')
            self.html.append(f'<div class="lh-ap" style="{pos}">{"".join(h)}</div>')

        # o grupo aparece na janela da aparição; a entrada animada só no começo do bloco
        if entra and est in ("pilula",):
            js.append(f'tl.fromTo("#{g}", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.14, ease: "power2.out"}}, {ini:.3f});')
        elif entra and est == "peso":
            js.append(f'tl.fromTo("#{g}", {{opacity: 0, scale: 0.88}}, {{opacity: 1, scale: 1, duration: 0.2, ease: "power3.out"}}, {ini:.3f});')
        else:
            js.append(f'tl.set("#{g}", {{opacity: 1}}, {ini:.3f});')
        if est == "cortina" and ap.get("sai", True) and fim - ini > 0.6:
            js.append(f'tl.to("#{g} .cw-w", {{clipPath: "inset(0% 0% 0% 100%)", duration: 0.2, stagger: 0.03, ease: "power2.in", overwrite: "auto"}}, {fim - 0.24:.3f});')
        js.append(f'tl.set("#{g}", {{opacity: 0}}, {fim:.3f});')


# encolhe a fonte até o texto caber, medido depois que as fontes carregam (determinístico: só depende do texto)
_AJUSTE = """
function _px(el) { return parseFloat(getComputedStyle(el).fontSize); }
function caber(sel, larg) {
  document.querySelectorAll(sel).forEach(function (el) {
    var k = 0;
    while (el.getBoundingClientRect().width > larg && k < 40) {
      el.querySelectorAll("span").forEach(function (s) { s.style.fontSize = (_px(s) * 0.95) + "px"; });
      k++;
    }
  });
}
function caberUma(sel, larg) {
  var el = document.querySelector(sel); var k = 0;
  el.style.whiteSpace = "nowrap"; el.style.width = "max-content"; el.style.left = "0"; el.style.right = "auto";
  while (el.getBoundingClientRect().width > larg && k < 40) { el.style.fontSize = (_px(el) * 0.95) + "px"; k++; }
  el.style.width = ""; el.style.left = "0"; el.style.right = "0";
}
function caberLinhas(sel, filho, larg, maxLinhas) {
  // no máximo maxLinhas linhas e nenhuma palavra mais larga que a linha
  document.querySelectorAll(sel).forEach(function (el) {
    var k = 0;
    function linhas() {
      var tops = {}; el.querySelectorAll(filho).forEach(function (s) { tops[Math.round(s.offsetTop / 10)] = 1; });
      return Object.keys(tops).length;
    }
    function largo() {
      var m = 0; el.querySelectorAll(filho).forEach(function (s) { m = Math.max(m, s.getBoundingClientRect().width); });
      return m > larg;
    }
    while ((linhas() > maxLinhas || largo()) && k < 40) {
      el.style.fontSize = (_px(el) * 0.95) + "px";
      el.querySelectorAll(filho).forEach(function (s) { s.style.fontSize = (_px(s) * 0.95) + "px"; });
      k++;
    }
  });
}
"""


def _escrever(destino, cena, dur, fundos=(), escala=1.0):
    destino = Path(destino).resolve()
    if destino.exists():
        shutil.rmtree(destino)
    (destino / "compositions").mkdir(parents=True)
    (destino / "assets").mkdir()
    W, H = cena.W, cena.H
    (destino / "hyperframes.json").write_text(json.dumps({
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2), encoding="utf-8")
    (destino / "meta.json").write_text(json.dumps({"id": "legenda", "name": "legenda"}), encoding="utf-8")
    imgs = []
    for k, (f, a, b) in enumerate(fundos):
        shutil.copy(f, destino / "assets" / f"fundo{k}.png")
        imgs.append(f'<img id="fundo{k}" class="clip lh-fundo" src="assets/fundo{k}.png" data-start="{a:.3f}" '
                    f'data-duration="{b - a:.3f}" data-track-index="0" alt="" />')
    (destino / "compositions" / "legenda.html").write_text(f"""<!doctype html>
<html lang="pt-BR">
  <head><meta charset="UTF-8" /><title>Legenda</title></head>
  <body>
    <template>
      <div id="root" data-composition-id="legenda" data-duration="{dur:.3f}">
        <style>{_css(escala)}</style>
        {chr(10).join(cena.html)}
        <script>
          (function () {{
            window.__timelines = window.__timelines || {{}};
            {_AJUSTE}
            // o tamanho é medido com as fontes já carregadas; só muda o tamanho da letra, nunca o tempo
            function ajustar() {{ {" ".join(cena.fit)} }}
            if (document.fonts && document.fonts.ready) document.fonts.ready.then(ajustar); else ajustar();
            var tl = gsap.timeline({{ paused: true }});
            {chr(10).join(cena.js)}
            tl.to({{}}, {{ duration: {dur:.3f} }}, 0);
            window.__timelines["legenda"] = tl;
          }})();
        </script>
      </div>
    </template>
  </body>
</html>
""", encoding="utf-8")
    (destino / "index.html").write_text(f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="{GSAP}"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: transparent; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
      .lh-fundo {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; }}
      #h-legenda {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 5; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="{W}" data-height="{H}">
      {chr(10).join(imgs)}
      <div id="h-legenda" data-composition-id="legenda" data-composition-src="compositions/legenda.html"
        data-start="0" data-duration="{dur:.3f}" data-track-index="1" data-track-kind="captions"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      var tl = gsap.timeline({{ paused: true }});
      tl.to({{}}, {{ duration: {dur:.3f} }}, 0);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""", encoding="utf-8")


def _rodar(args, pasta):
    r = subprocess.run(["node", cli()] + args, cwd=pasta, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise SystemExit(f"HyperFrames falhou ({args[0]}):\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}")
    return r.stdout


def montar(destino, estilo, aparicoes, W, H, dur, cor_padrao, escala=1.0):
    """Projeto da legenda do vídeo inteiro: aparições vindas do editar_reel.py (cor de cada uma em '#RRGGBB').
    escala (legenda_escala no JSON) muda o tamanho da letra de todos os estilos (A58, 12/12/2026: 0.8)."""
    cena = _Cena(W, H)
    for ap in aparicoes:
        cena.aparicao(estilo, ap, ap.get("cor") or cor_padrao)
    _escrever(destino, cena, dur, escala=escala)
    return Path(destino).resolve()


def gravar(destino, saida):
    """Grava a camada transparente (MOV ProRes 4444 com alfa) do projeto montado."""
    import hashlib
    saida, destino = Path(saida).resolve(), Path(destino).resolve()
    # a camada só é gravada de novo quando a legenda mudou (o plano reescreve o projeto a cada rodada)
    marca = hashlib.sha1(b"".join((destino / f).read_bytes() for f in ("index.html", "compositions/legenda.html"))).hexdigest()
    selo = saida.with_suffix(".sha1")
    if saida.exists() and selo.exists() and selo.read_text().strip() == marca:
        print("legenda animada sem mudança: reaproveitando a camada já gravada")
        return saida
    _rodar(["render", "--format", "mov", "-o", str(saida)], destino)
    selo.write_text(marca)
    return saida


def folha(destino, itens, W=1080, H=1920, y=1516):
    """Fotos de escolha: itens = [(fundo_png, estilo, cor_hex, palavras, chave_k, dita)]. Cada item vira um trecho de
    3 s com as palavras faladas a cada 0,3 s; a foto sai logo depois da palavra 'dita' entrar. Devolve as fotos."""
    cena, fundos, tempos = _Cena(W, H), [], []
    for k, (fundo, est, cor, palavras, chave_k, dita) in enumerate(itens):
        a = k * 3.0
        pal = [{"t": t, "s": a + 0.2 + 0.3 * i, "e": a + 0.45 + 0.3 * i, "chave": i in chave_k} for i, t in enumerate(palavras)]
        cena.aparicao(est, {"ini": a + 0.15, "fim": a + 2.95, "y": y, "ancora": "base", "palavras": pal,
                            "proxima": a + 2.95, "sai": False}, cor)
        fundos.append((fundo, a, a + 3.0))
        tempos.append(round(pal[dita]["s"] + 0.27, 3))
    dur = 3.0 * len(itens)
    _escrever(destino, cena, dur, fundos)
    destino = Path(destino).resolve(); fotos = destino / "fotos"
    _rodar(["snapshot", "--at", ",".join(f"{t:g}" for t in tempos), "--no-end", "-o", str(fotos)], destino)
    achadas = sorted(fotos.glob("frame-*.png"))
    if len(achadas) != len(itens):
        raise SystemExit(f"HyperFrames devolveu {len(achadas)} fotos para {len(itens)} legendas.")
    return achadas
