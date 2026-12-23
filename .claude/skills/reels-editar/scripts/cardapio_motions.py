# Cardápio de motions (pedido do Rodrigo em 23/12/2026, no R061: "como se tivesse um cardápio de opções de motion,
# para a gente variar mais os efeitos, tá tudo muito igual"). 16 efeitos no jeito dos blocos prontos da HyperFrames,
# redesenhados com texto de restaurante e gravados em cima do vídeo dele.
#
# Uso:  py -3 cardapio_motions.py "pasta da peça" --de 20.0 [--foto 95.1] [--so placa,neve]
# Grava meus-produtos/_cardapio-motions/{motion}.mp4 (4 s cada) e cardapio.json (nome, para que serve e a decisão dele).
# Num vídeo de verdade: camada([{"motion", "ini", "dura", "p": {textos}}], dur, destino, saida.mov) grava a camada transparente,
# que entra por cima do vídeo pronto. DIVIDIDA diz quais pedem a tela dividida (cartão em y 275 a 800).
# Nomes de classe com prefixo por motion: na HyperFrames o CSS de uma cena vaza para a outra.
import json, math, random, re, subprocess, sys
from pathlib import Path

S = Path(__file__).resolve().parent
sys.path.insert(0, str(S))
import legenda_hf as LH

OURO, VINHO, VERDE, CREME, TINTA, CLARO = "#f4c63a", "#b22228", "#0f3d26", "#faf5ea", "#0a1712", "#5ed38c"
DIVIDIDA = {"placa", "comanda", "painel", "roda", "ponteiro", "balanca", "conversa", "rasgado"}
CARDAPIO = [  # chave, nome, para que serve
    ("placa", "Placa que vira", "Mudança de estado: aberto e fechado, antes e depois"),
    ("comanda", "Comanda que imprime", "Listas: pratos, contas do mês, quem trabalha"),
    ("painel", "Painel de letras que giram", "Uma palavra forte na abertura ou na virada"),
    ("riscado", "Riscado e trocado", "O que o dono acha contra o que é"),
    ("mao", "Escrito à mão", "Recado pessoal e fechamento"),
    ("roda", "Número que roda", "Contagem ou valor, como o relógio de luz"),
    ("ponteiro", "Medidor com ponteiro", "CMV, ocupação ou meta dentro ou fora da faixa"),
    ("balanca", "Balança que pende", "Duas coisas que não se equilibram: venda e sobra"),
    ("etiquetas", "Etiquetas em volta de você", "As partes do restaurante enquanto você fala delas"),
    ("conversa", "Conversa de celular", "O que o cliente, o fornecedor ou o contador escreveu"),
    ("rasgado", "Papel que rasga", "Revelar a resposta depois da pergunta"),
    ("foto", "Foto instantânea", "Congelar um momento seu, com legenda à mão"),
    ("holofote", "Holofote em você", "A frase mais séria do vídeo"),
    ("neve", "Neve caindo", "Clima de Natal, por cima do vídeo inteiro"),
    ("filmagem", "Câmera de filmagem", "Bastidor, confissão, conversa sem roteiro"),
    ("seguir", "Botão de seguir", "O pedido do fim, no lugar do texto parado"),
]
CSS = f"""
#root {{ position:absolute; inset:0; font-family:Montserrat, sans-serif; }}
#root .mo {{ position:absolute; inset:0; opacity:0; }}
.pl-corda {{ position:absolute; left:540px; top:270px; transform-origin:0 0; width:0; height:0; }}
.pl-fio {{ position:absolute; width:6px; height:170px; background:#d9c9a3; top:0; }}
.pl-placa {{ position:absolute; left:-390px; top:140px; width:780px; height:340px; }}
.pl-face {{ position:absolute; inset:0; border-radius:34px; display:flex; flex-direction:column; align-items:center; justify-content:center; color:#fff; border:14px solid #fff; box-shadow:0 24px 50px rgba(0,0,0,.45); }}
.pl-face b {{ font-weight:900; font-size:128px; line-height:1; }} .pl-face i {{ font-style:normal; font-weight:700; font-size:42px; margin-top:16px; }}
.co-boca {{ position:absolute; left:210px; top:285px; width:660px; height:44px; border-radius:22px; background:#26302b; box-shadow:0 8px 18px rgba(0,0,0,.5); }}
.co-jan {{ position:absolute; left:240px; top:308px; width:600px; height:500px; overflow:hidden; }}
.co-pap {{ position:absolute; left:0; top:0; width:600px; background:#fffdf6; color:{TINTA}; padding:26px 44px 34px; font-family:"Space Mono", monospace; font-weight:700; }}
.co-pap div {{ font-size:46px; line-height:62px; white-space:nowrap; }} .co-pap .co-t {{ font-size:54px; text-align:center; border-bottom:5px dashed {TINTA}; padding-bottom:12px; margin-bottom:12px; }}
.co-pap .co-f {{ border-top:5px dashed {TINTA}; margin-top:14px; padding-top:12px; text-align:center; color:{VINHO}; }}
.pa-linha {{ position:absolute; left:0; right:0; display:flex; justify-content:center; gap:12px; }}
.pa-c {{ width:112px; height:170px; border-radius:14px; background:linear-gradient(#232b27 0 49%, #000 49% 51%, #1a211d 51%); color:{OURO}; font-weight:800; font-size:112px; line-height:166px; text-align:center; box-shadow:0 8px 20px rgba(0,0,0,.5); }}
.ri {{ position:absolute; left:0; right:0; text-align:center; font-weight:900; font-size:112px; line-height:1; color:#fff; text-shadow:0 6px 22px rgba(0,0,0,.7); }}
.ri span {{ position:relative; display:inline-block; }} .ri-r {{ position:absolute; left:-20px; right:-20px; top:50px; height:20px; background:{VINHO}; border-radius:10px; transform-origin:0 50%; }}
.ri-n {{ background:{OURO}; color:{TINTA}; padding:16px 38px 22px; border-radius:20px; text-shadow:none; }}
.ma {{ position:absolute; left:0; right:0; top:1160px; text-align:center; font-family:Caveat, cursive; font-weight:700; font-size:225px; line-height:1.2; white-space:nowrap; color:#fff; text-shadow:0 6px 26px rgba(0,0,0,.75); }}
.ma span {{ display:inline-block; padding:0 40px; }}
.ro-cx {{ position:absolute; left:0; right:0; top:300px; height:340px; display:flex; justify-content:center; gap:20px; }}
.ro-j {{ width:250px; height:340px; overflow:hidden; border-radius:30px; background:linear-gradient(#d9d2c0, #fffdf6 30% 70%, #d9d2c0); box-shadow:inset 0 0 0 8px {OURO}, 0 16px 34px rgba(0,0,0,.45); }}
.ro-j div div {{ height:340px; line-height:340px; text-align:center; font-weight:900; font-size:270px; color:{TINTA}; }}
.ro-t {{ position:absolute; left:0; right:0; top:680px; text-align:center; color:{OURO}; font-weight:800; font-size:52px; }}
.po-v {{ position:absolute; left:290px; top:590px; width:500px; text-align:center; color:#fff; font-weight:900; font-size:118px; line-height:1; }}
.po-t {{ position:absolute; left:0; right:0; top:722px; text-align:center; font-weight:800; font-size:48px; color:{CLARO}; }}
.ba-p {{ position:absolute; width:380px; height:150px; border-radius:26px; display:flex; align-items:center; justify-content:center; text-align:center; font-weight:900; font-size:46px; line-height:1.05; color:{TINTA}; }}
.ba-p::before {{ content:""; position:absolute; left:187px; bottom:150px; width:6px; height:98px; background:{OURO}; }}
.et {{ position:absolute; padding:20px 28px 24px; border-radius:18px; background:{CREME}; color:{TINTA}; font-weight:900; font-size:46px; line-height:1; box-shadow:0 12px 28px rgba(0,0,0,.45); border-left:14px solid {OURO}; }}
.cv {{ position:absolute; max-width:760px; padding:26px 38px 32px; border-radius:36px; font-weight:600; font-size:52px; line-height:1.2; color:{TINTA}; box-shadow:0 10px 26px rgba(0,0,0,.4); }}
.cv-e {{ left:80px; background:#fff; border-bottom-left-radius:8px; }} .cv-d {{ right:80px; background:#d9fdd3; border-bottom-right-radius:8px; }}
.cv-p span {{ display:inline-block; width:20px; height:20px; border-radius:50%; background:#8a958f; margin:0 7px; }}
.ra-tx {{ position:absolute; left:60px; right:60px; top:290px; height:500px; border-radius:20px; background:{VINHO}; color:#fff; display:flex; align-items:center; justify-content:center; text-align:center; font-weight:900; font-size:112px; line-height:1.05; }}
.ra-m {{ position:absolute; left:60px; width:960px; top:290px; height:500px; background:#f4ecd8; display:flex; align-items:center; justify-content:center; text-align:center; font-weight:900; font-size:88px; line-height:1.1; color:{TINTA}; }}
.fo-esc {{ position:absolute; inset:0; background:rgba(10,23,18,.82); }} .fo-luz {{ position:absolute; inset:0; background:#fff; }}
.fo-p {{ position:absolute; left:150px; top:360px; width:780px; background:#fffdf8; padding:36px 36px 150px; box-shadow:0 34px 70px rgba(0,0,0,.6); }}
.fo-p img {{ display:block; width:708px; height:760px; object-fit:cover; object-position:50% 30%; }}
.fo-p b {{ position:absolute; left:0; right:0; bottom:22px; text-align:center; font-family:Caveat, cursive; font-size:104px; line-height:1; color:{TINTA}; }}
.ho {{ position:absolute; inset:-400px; background:radial-gradient(ellipse 400px 520px at 930px 1170px, transparent 0 62%, rgba(4,10,7,.9) 100%); }}
.ho-t {{ position:absolute; left:0; right:0; top:1280px; text-align:center; font-weight:900; font-size:104px; white-space:nowrap; color:{OURO}; }}
.ne {{ position:absolute; border-radius:50%; background:#fff; }}
.fi-c {{ position:absolute; width:120px; height:120px; border:0 solid #fff; }}
.fi-t {{ position:absolute; color:#fff; font-family:"Space Mono", monospace; font-weight:700; font-size:52px; text-shadow:0 2px 10px rgba(0,0,0,.7); }}
.se {{ position:absolute; left:90px; top:1180px; width:900px; height:220px; border-radius:40px; background:#fff; box-shadow:0 24px 50px rgba(0,0,0,.5); }}
.se img {{ position:absolute; left:32px; top:32px; width:156px; height:156px; border-radius:50%; object-fit:cover; object-position:50% 25%; border:6px solid {OURO}; }}
.se b {{ position:absolute; left:216px; top:52px; font-weight:800; font-size:44px; color:{TINTA}; }} .se i {{ position:absolute; left:216px; top:114px; font-style:normal; font-weight:600; font-size:29px; color:#5a6a62; }}
.se-b {{ position:absolute; right:34px; top:62px; width:250px; height:96px; border-radius:24px; font-weight:800; font-size:40px; line-height:94px; text-align:center; }}
.se-d {{ position:absolute; left:800px; top:1290px; width:110px; height:110px; border-radius:50%; background:rgba(10,23,18,.28); border:6px solid rgba(255,255,255,.9); }}
"""
SVG = 'style="position:absolute;inset:0" width="1080" height="1920" viewBox="0 0 1080 1920" fill="none"'
rnd = lambda *x: random.Random("-".join(map(str, x)))

def cena(m, g, t, d, p):
    """(html, [linhas do GSAP]) do motion m, com ids no prefixo g, começando em t e durando d."""
    h, j = "", []
    de = lambda alvo, a, b, quando: j.append(f'tl.fromTo("#{g}{alvo}", {a}, {b}, {t + quando:.3f});')
    ate = lambda alvo, b, quando: j.append(f'tl.to("#{g}{alvo}", {b}, {t + quando:.3f});')
    if m == "placa":
        a, b = p.get("antes", ["ABERTO", "PODE ENTRAR"]), p.get("depois", ["FECHADO", "A FAMÍLIA ESTÁ À MESA"])
        face = lambda i, x, cor: f'<div id="{g}{i}" class="pl-face" style="background:{cor}"><b>{x[0]}</b><i>{x[1]}</i></div>'
        h = (f'<div id="{g}c" class="pl-corda"><div class="pl-fio" style="left:-250px;transform:rotate(-8deg)"></div><div class="pl-fio" style="left:244px;transform:rotate(8deg)"></div>'
             f'<div class="pl-placa">{face("a", a, "#1f7a4a")}{face("b", b, VINHO)}</div></div>')
        de("c", "{y:-620,rotation:0}", '{y:0,duration:.45,ease:"power3.out"}', 0); de("c", "{rotation:7}", '{rotation:0,duration:2.2,ease:"elastic.out(1.1,.32)"}', .3)
        de("b", "{scaleX:0}", '{scaleX:0,duration:.01}', 0); v = p.get("vira", 1.3); ate("a", '{scaleX:0,duration:.2,ease:"power2.in"}', v); de("b", "{scaleX:0}", '{scaleX:1,duration:.35,ease:"back.out(1.6)",immediateRender:false}', v + .2)
        de("c", "{rotation:0}", '{rotation:0,duration:1.4,keyframes:[{rotation:-4,duration:.2},{rotation:3,duration:.35},{rotation:-1.5,duration:.35},{rotation:0,duration:.4}],immediateRender:false,overwrite:"auto"}', v + .3)
    elif m == "comanda":
        L = p.get("linhas", ["1 MARIDO", "1 ESPOSA", "1 FILHO", "1 MÃE"]); alt = 185 + 62 * len(L) + 80
        h = (f'<div class="co-jan"><div id="{g}p" class="co-pap"><div class="co-t">{p.get("titulo", "MESA 1")}</div>' + "".join(f"<div>{x}</div>" for x in L) +
             f'<div class="co-f">{p.get("fim", "TODOS SENTADOS")}</div></div></div><div class="co-boca"></div>')
        n = len(L) + 2; pos = [alt - 100 - 62 * k for k in range(len(L) + 1)] + [0]; j.append(f'tl.set("#{g}p", {{y:-{alt + 40}}}, {t:.3f});')
        for k, y in enumerate(pos): ate("p", f'{{y:-{max(0, y - 20 if k < len(pos) - 1 else 0)},duration:.2,ease:"power1.inOut"}}', .2 + k * .33)
    elif m == "painel":
        abc = "ABCDEFGHIJLMNOPRSTUVXZ"
        for l, pal in enumerate(p.get("linhas", ["CAIXA", "FECHADO"])):
            h += f'<div class="pa-linha" style="top:{330 + l * 200}px">'
            for c, letra in enumerate(pal):
                h += f'<div class="pa-c" id="{g}{l}{c}">&nbsp;</div>'; r = rnd(pal, c); n = 9 + c * 2 + l * 3
                for q in range(n + 1):
                    j.append(f'tl.set("#{g}{l}{c}", {{textContent:"{letra if q == n else r.choice(abc)}"}}, {t + .1 + q * .07:.3f});')
            h += "</div>"
    elif m == "riscado":
        h = (f'<div class="ri" style="top:1170px" id="{g}a"><span>{p.get("antes", "NO BALCÃO")}<div class="ri-r" id="{g}r"></div></span></div>'
             f'<div class="ri" style="top:1290px" id="{g}b"><span class="ri-n">{p.get("depois", "À MESA")}</span></div>')
        de("a", "{opacity:0,y:50}", '{opacity:1,y:0,duration:.3,ease:"power3.out"}', .1); de("r", "{scaleX:0}", '{scaleX:1,duration:.3,ease:"power2.inOut"}', 1.2)
        ate("a", "{opacity:.6,duration:.2}", 1.5); de("b", "{opacity:0,scale:.4,rotation:-8}", '{opacity:1,scale:1,rotation:-2,duration:.4,ease:"back.out(2)"}', 1.55)
    elif m == "mao":
        h = f'<div class="ma"><span id="{g}a">{p.get("texto", "Feliz Natal")}</span></div><svg {SVG}><path id="{g}s" d="M190 1490 C360 1455 520 1520 690 1478 S860 1470 900 1486" stroke="{OURO}" stroke-width="16" stroke-linecap="round" pathLength="1" stroke-dasharray="1" /></svg>'
        de("a", '{clipPath:"inset(-20% 100% -20% 0%)"}', '{clipPath:"inset(-20% 0% -20% 0%)",duration:1.7,ease:"sine.inOut"}', .1); de("s", "{strokeDashoffset:1,opacity:0}", '{strokeDashoffset:0,opacity:1,duration:.6,ease:"power2.inOut"}', 1.8)
    elif m == "roda":
        num = str(p.get("numero", "69")); h = '<div class="ro-cx">'
        for k, c in enumerate(num):
            if not c.isdigit(): h += f'<div style="color:#fff;font-weight:900;font-size:220px;line-height:380px">{c}</div>'; continue
            seq = [str(x % 10) for x in range(10 * (k + 1) + int(c) + 1)]
            h += f'<div class="ro-j"><div id="{g}{k}">' + "".join(f"<div>{x}</div>" for x in seq) + "</div></div>"
            de(k, "{y:0}", f'{{y:-{340 * (len(seq) - 1)},duration:{1.5 + .35 * k:.2f},ease:"power3.inOut"}}', .15)
        h += f'</div><div class="ro-t" id="{g}t">{p.get("texto", "CONVERSAS COM DONOS E DONAS")}</div>'; de("t", "{opacity:0,y:24}", '{opacity:1,y:0,duration:.3}', 1.9)
    elif m == "ponteiro":
        v0, v1 = p.get("de", 45), p.get("ate", 32); ang = lambda v: -90 + (v - 20) / 30 * 180
        def arco(a, b, cor):
            q = lambda v: (540 + 300 * math.sin(math.radians(ang(v))), 640 - 300 * math.cos(math.radians(ang(v))))
            (x0, y0), (x1, y1) = q(a), q(b); return f'<path d="M{x0:.0f} {y0:.0f} A300 300 0 0 1 {x1:.0f} {y1:.0f}" stroke="{cor}" stroke-width="62" />'
        h = (f'<svg {SVG}>{arco(20, 28, "#7d8f86")}{arco(28, 32.6, CLARO)}{arco(32.6, 38, OURO)}{arco(38, 50, "#e2523f")}</svg>'
             f'<svg {SVG}><g id="{g}n"><path d="M526 640 L540 400 L554 640 Z" fill="#fff"/></g><circle cx="540" cy="640" r="30" fill="#fff"/></svg>'
             f'<div class="po-v" style="top:672px;font-size:92px"><span id="{g}v">{v0}%</span></div><div class="po-t" style="top:762px;font-size:42px" id="{g}t">{p.get("texto", "EXEMPLO: O CMV VOLTOU PARA A FAIXA")}</div>')
        j.append(f'tl.fromTo("#{g}n", {{rotation:{ang(v0):.1f},svgOrigin:"540 640"}}, {{rotation:{ang(v1):.1f},svgOrigin:"540 640",duration:1.5,ease:"back.out(1.3)"}}, {t + .6:.3f});')
        for q in range(16): j.append(f'tl.set("#{g}v", {{textContent:"{round(v0 + (v1 - v0) * (1 - (1 - q / 15) ** 2))}%"}}, {t + .6 + q * .07:.3f});')
        de("t", "{opacity:0}", "{opacity:1,duration:.3}", 1.9)
    elif m == "balanca":
        a, b = p.get("pesado", "O QUE VENDE"), p.get("leve", "O QUE SOBRA")
        h = (f'<svg {SVG}><path d="M540 380 V760 M400 768 H680" stroke="{OURO}" stroke-width="18" stroke-linecap="round"/><g id="{g}v"><path d="M250 380 H830" stroke="{OURO}" stroke-width="18" stroke-linecap="round"/></g><circle cx="540" cy="380" r="26" fill="{OURO}"/></svg>'
             f'<div id="{g}a" class="ba-p" style="left:60px;top:480px;background:{CREME}">{a}</div><div id="{g}b" class="ba-p" style="left:640px;top:480px;background:{OURO}">{b}</div>')
        j.append(f'tl.fromTo("#{g}v", {{rotation:0,svgOrigin:"540 380"}}, {{rotation:-14,svgOrigin:"540 380",duration:1.8,ease:"elastic.out(1,.4)"}}, {t + 1:.3f});')
        de("a", "{y:-300,opacity:0}", '{y:0,opacity:1,duration:.4,ease:"bounce.out"}', .15); de("b", "{y:-300,opacity:0}", '{y:0,opacity:1,duration:.4,ease:"bounce.out"}', .5)
        ate("a", '{y:70,duration:1.8,ease:"elastic.out(1,.4)"}', 1); ate("b", '{y:-70,duration:1.8,ease:"elastic.out(1,.4)"}', 1)
    elif m == "etiquetas":
        for k, (x, (lado, y)) in enumerate(zip(p.get("textos", ["CAIXA", "ENTREGA", "COZINHA", "SALÃO"]), [("left:50px", 470), ("right:50px", 340), ("left:50px", 800), ("right:50px", 890)])):
            h += f'<div id="{g}{k}" class="et" style="{lado};top:{y}px">{x}</div>'; s = -1 if k % 2 == 0 else 1
            de(k, f"{{x:{s * 420},rotation:{s * 14}}}", f'{{x:0,rotation:{s * -2},duration:.5,ease:"back.out(1.7)"}}', .15 + k * .5)
    elif m == "conversa":
        a, b = p.get("chega", "Hoje o restaurante abre?"), p.get("vai", "Hoje não. Hoje é Natal.")
        h = (f'<div id="{g}a" class="cv cv-e" style="top:310px">{a}</div><div id="{g}p" class="cv cv-d cv-p" style="top:500px"><span></span><span></span><span></span></div><div id="{g}b" class="cv cv-d" style="top:500px">{b}</div>')
        de("a", "{opacity:0,scale:.6,transformOrigin:\"0% 100%\"}", '{opacity:1,scale:1,duration:.3,ease:"back.out(1.6)"}', .15); de("p", "{opacity:0}", "{opacity:1,duration:.1}", 1.0); ate("p", "{opacity:0,duration:.05}", 1.9)
        for q in range(3): j.append(f'tl.fromTo("#{g}p span:nth-child({q + 1})", {{y:0}}, {{y:-12,duration:.15,yoyo:true,repeat:5}}, {t + 1.0 + q * .08:.3f});')
        de("b", "{opacity:0,scale:.6,transformOrigin:\"100% 100%\"}", '{opacity:1,scale:1,duration:.3,ease:"back.out(1.6)"}', 1.9)
    elif m == "rasgado":
        r = rnd("papel"); xs = [i * 960 / 24 for i in range(25)]; ys = [250 + r.uniform(-26, 26) for _ in xs]; z = ", ".join(f"{x:.0f}px {y:.0f}px" for x, y in zip(xs, ys)); zi = ", ".join(f"{x:.0f}px {y:.0f}px" for x, y in reversed(list(zip(xs, ys))))
        cima = p.get("pergunta", "QUEM SEGUROU O RESTAURANTE EM 2026?")
        h = (f'<div class="ra-tx" id="{g}x"><span>{p.get("resposta", "QUEM ESTÁ<br>NESSA MESA")}</span></div><div id="{g}a" class="ra-m" style="clip-path:polygon(0 0, 960px 0, {zi})"><span style="padding:0 60px">{cima}</span></div>'
             f'<div id="{g}b" class="ra-m" style="clip-path:polygon({z}, 960px 500px, 0 500px)"><span style="padding:0 60px">{cima}</span></div>')
        j.append(f'tl.set("#{g}x", {{opacity:0}}, {t:.3f});'); j.append(f'tl.set("#{g}x", {{opacity:1}}, {t + 1.4:.3f});')
        de("a", "{y:0,rotation:0}", '{y:-560,rotation:-5,duration:.6,ease:"power2.in"}', 1.4); de("b", "{y:0,rotation:0}", '{y:300,rotation:4,opacity:0,duration:.5,ease:"power2.in"}', 1.4)
        ate("a", "{opacity:0,duration:.15}", 1.85)
    elif m == "foto":
        h = (f'<div id="{g}e" class="fo-esc"></div><div id="{g}p" class="fo-p"><img src="assets/foto.jpg" alt=""/><b id="{g}t">{p.get("texto", "Natal de 2026")}</b></div><div id="{g}l" class="fo-luz"></div>')
        de("e", "{opacity:0}", "{opacity:1,duration:.05}", .25); de("p", "{scale:1.5,rotation:0,opacity:0}", '{scale:1,rotation:-5,opacity:1,duration:.55,ease:"power3.out"}', .25); de("l", "{opacity:0}", '{opacity:0,duration:.6,keyframes:[{opacity:1,duration:.06},{opacity:0,duration:.5}]}', .2)
        de("t", '{clipPath:"inset(-20% 100% -20% 0%)"}', '{clipPath:"inset(-20% 0% -20% 0%)",duration:.9,ease:"sine.inOut"}', 1.1)
    elif m == "holofote":
        h = f'<div id="{g}h" class="ho"></div><div id="{g}t" class="ho-t">{p.get("texto", "HOJE É NATAL")}</div>'
        de("h", "{opacity:0,scale:1.5}", '{opacity:1,scale:1,duration:.7,ease:"power2.out"}', .2); de("t", '{opacity:0,letterSpacing:"0.12em"}', '{opacity:1,letterSpacing:"0em",duration:.9,ease:"power2.out"}', .8)
    elif m == "neve":
        r = rnd("neve")
        for k in range(90):
            w = r.choice([8, 12, 16, 24]); x, v = r.uniform(-60, 1080), r.uniform(260, 420) * (w / 16) ** .5; y0 = r.uniform(-1500, 1900); fim = y0 + v * d
            h += f'<div id="{g}{k}" class="ne" style="left:{x:.0f}px;top:0;width:{w}px;height:{w}px;opacity:{r.uniform(.55, .95):.2f};filter:blur({w / 14:.1f}px)"></div>'
            de(k, f"{{y:{y0:.0f},x:0}}", f'{{y:{fim:.0f},x:{r.uniform(-90, 90):.0f},duration:{d:.2f},ease:"none"}}', 0)
    elif m == "filmagem":
        for lado, b in (("left:60px;top:290px", "10px 0 0 10px"), ("right:60px;top:290px", "10px 10px 0 0"), ("left:60px;top:1480px", "0 0 10px 10px"), ("right:60px;top:1480px", "0 10px 10px 0")): h += f'<div class="fi-c" style="{lado};border-width:{b}"></div>'
        h += f'<div class="fi-t" style="left:110px;top:330px"><span id="{g}r" style="color:#ff4438">●</span> REC</div><div class="fi-t" style="right:110px;top:330px" id="{g}c">00:00:00</div><div class="fi-t" style="left:0;right:0;top:1490px;text-align:center">{p.get("texto", "SEM ROTEIRO")}</div>'
        for q in range(int(d * 15)): j.append(f'tl.set("#{g}c", {{textContent:"00:{q // 15:02d}:{q % 15 * 2:02d}"}}, {t + q / 15:.3f});')
        for q in range(int(d)): j.append(f'tl.set("#{g}r", {{opacity:1}}, {t + q:.3f});'); j.append(f'tl.set("#{g}r", {{opacity:0}}, {t + q + .55:.3f});')
    elif m == "seguir":
        h = (f'<div id="{g}c" class="se"><img src="assets/foto.jpg" alt=""/><b>rodrigohaertel</b><i>Para dono de restaurante</i><div id="{g}a" class="se-b" style="background:#0a7cff;color:#fff">Seguir</div><div id="{g}b" class="se-b" style="background:#e8ece9;color:{TINTA}">Seguindo</div></div><div id="{g}d" class="se-d"></div>')
        de("c", "{y:300,opacity:0}", '{y:0,opacity:1,duration:.45,ease:"back.out(1.4)"}', .1); de("b", "{opacity:0}", "{opacity:1,duration:.12}", 1.75); de("d", "{x:200,y:320,opacity:0}", '{x:0,y:0,opacity:1,duration:.6,ease:"power3.out"}', .9)
        ate("d", "{scale:.7,duration:.12,yoyo:true,repeat:1}", 1.6); ate("c", "{scale:.97,duration:.12,yoyo:true,repeat:1}", 1.65); ate("d", "{opacity:0,duration:.25}", 2.1)
    return f'<div id="{g}" class="mo" style="top:{-p.get("sobe", 0)}px">{h}</div>', [f'tl.set("#{g}", {{opacity:1}}, {t:.3f});'] + j + [f'tl.set("#{g}", {{opacity:0}}, {t + d - .02:.3f});']

def camada(itens, dur, destino, saida, foto=None):
    c = LH._Cena(1080, 1920)
    for k, x in enumerate(itens):
        h, j = cena(x["motion"], f"m{k}_", x["ini"], x["dura"], x.get("p", {})); c.html.append(h); c.js += j
    antes, LH.CSS = LH.CSS, CSS
    try: LH._escrever(destino, c, round(dur, 3))
    finally: LH.CSS = antes
    if foto: import shutil; shutil.copy(foto, Path(destino) / "assets" / "foto.jpg")
    return LH.gravar(destino, saida)

def quadros(pasta, contadores, k, trab, fps):
    """Um PNG por quadro do motion k (tipo "cardapio" do editar_reel.py). Todos saem de uma gravação só, um atrás do outro."""
    T = Path(trab) / "cardapio_video"; ini, itens, onde = 0.0, [], {}
    for i, c in enumerate(contadores):
        if c.get("tipo") != "cardapio": continue
        n = int(round(c["dura"] * fps)); onde[i] = (ini, n); itens.append(dict(motion=c["motion"], ini=ini, dura=n / fps, p=c.get("p", {}))); ini += n / fps
    mov = camada(itens, ini, T, Path(trab) / "cardapio.mov")
    a, n = onde[k]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.4f}", "-i", str(mov), "-frames:v", str(n), "-start_number", "0", "-pix_fmt", "rgba", str(Path(pasta) / "%04d.png")], check=True)
    return pasta

if __name__ == "__main__":
    import argparse
    from ambiente import TRABALHO, achar_na_peca, codificador_h264, pasta_da_peca, pasta_edicao
    ap = argparse.ArgumentParser(); ap.add_argument("pasta"); ap.add_argument("--de", type=float, required=True); ap.add_argument("--foto", type=float); ap.add_argument("--so", default="")
    a = ap.parse_args(); pasta = pasta_da_peca(a.pasta); ED = pasta_edicao(pasta); cod = re.match(r"(RM\d{3}|[RA]\d{2,3})", pasta.name).group(1)
    cfg = json.loads((ED / f"_edicao_{cod}.json").read_text(encoding="utf-8")); bruto = achar_na_peca(cfg["bruto"], pasta); TR = TRABALHO / cod; T = TR / "cardapio"; T.mkdir(exist_ok=True)
    filtro = json.loads((TR / "cor_filtro.json").read_text(encoding="utf-8")).get("filtro", "null")
    DEST = next(p for p in pasta.parents if p.name == "meus-produtos") / "_cardapio-motions"; DEST.mkdir(exist_ok=True)
    ff = lambda *x: subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, x)], check=True)
    D = 4.0; quais = [x for x in CARDAPIO if not a.so or x[0] in a.so.split(",")]
    ff("-ss", a.foto if a.foto else a.de, "-i", bruto, "-frames:v", 1, "-vf", f"{filtro},scale=1080:-2", "-q:v", 2, T / "foto.jpg")
    topo = cfg.get("div_topo", 400); dy = cfg.get("div_y", 870)
    ff("-ss", a.de, "-t", D, "-i", bruto, "-an", "-filter_complex", f"[0:v]{filtro},scale=1080:1920,fps=30,split[a][b];[b]crop=1080:{1920 - dy}:0:{topo},pad=1080:1920:0:{dy}:color=0x0a1712[d]",
       "-map", "[a]", *codificador_h264("previa"), "-pix_fmt", "yuv420p", T / "cheia.mp4", "-map", "[d]", *codificador_h264("previa"), "-pix_fmt", "yuv420p", T / "dividida.mp4")
    mov = camada([dict(motion=x[0], ini=k * D, dura=D) for k, x in enumerate(quais)], D * len(quais), T / "hf", T / "cardapio.mov", T / "foto.jpg")
    for k, (m, *_ ) in enumerate(quais):
        ff("-i", T / ("dividida.mp4" if m in DIVIDIDA else "cheia.mp4"), "-ss", k * D, "-t", D, "-i", mov, "-filter_complex", "[1:v]setpts=PTS-STARTPTS[l];[0:v][l]overlay=format=auto:eof_action=pass,scale=540:960[v]",
           "-map", "[v]", *codificador_h264("previa"), "-maxrate", "1800k", "-bufsize", "3600k", "-profile:v", "main", "-pix_fmt", "yuv420p", "-movflags", "+faststart", DEST / f"{m}.mp4")
    J = DEST / "cardapio.json"; tem = {x["k"]: x for x in json.loads(J.read_text(encoding="utf-8"))} if J.exists() else {}
    J.write_text(json.dumps([dict(tem.get(k, {}), k=k, nome=n, serve=s) for k, n, s in CARDAPIO], ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(quais), "motions em", DEST)
