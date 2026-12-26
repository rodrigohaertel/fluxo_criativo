# -*- coding: utf-8 -*-
"""Página de aprovação de um tema da Linha Editorial (skill /tema).

Uso:
  py -3 tema.py montar  "<pasta do tema>"   gera <codigo>_aprovacao.html a partir do tema.json
  py -3 tema.py placar  "<pasta do tema>"   mostra o placar do tema contra a cota e o que falta
  py -3 tema.py aplicar "<pasta do tema>" "<arquivo com as decisões coladas>"
                                            grava no tema.json as decisões que o Rodrigo copiou da página

O tema.json mora na pasta do tema (entregas/temas/T### - Nome/). Formato em
.claude/skills/tema/references/tema-json.md.
"""
import html, json, os, re, sys, datetime as dt
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]          # raiz do projeto
FORMATOS = {
    'reel':      ('Reel gravado', 'Reels gravados'),
    'longo':     ('Vídeo longo de quarta', 'Vídeos longos de quarta'),
    'reel_ia':   ('Reel curto de IA', 'Reels curtos de IA'),
    'carrossel': ('Carrossel', 'Carrosséis'),
    'estatico':  ('Estático', 'Estáticos'),
    'anuncio':   ('Anúncio em vídeo', 'Anúncios em vídeo'),
}
ORDEM_FMT = ['reel', 'longo', 'reel_ia', 'carrossel', 'estatico', 'anuncio']
# Cota por tema (decisão do Rodrigo em 08/12/2026): quantas opções ele vê e quantas vão ao ar.
COTA_PADRAO = {
    'reel':      {'opcoes': 2, 'escolher': 1},
    'longo':     {'opcoes': 0, 'escolher': 0},  # só conta quando o tema.json pede (cota longo, desde 24/12/2026)
    'reel_ia':   {'opcoes': 2, 'escolher': 1},
    'carrossel': {'opcoes': 4, 'escolher': 2},
    'estatico':  {'opcoes': 5, 'escolher': 3},
    'anuncio':   {'opcoes': 4, 'escolher': 2},
}
# Semana nova (24/12/2026): tema lançado a partir de 11/01/2027 já nasce com este mínimo, sem depender do tema.json.
SEMANA_NOVA = '2027-01-11'
# Reel de IA e estático são extras: ele vê as opções, mas não há mínimo no ar.
COTA_SEMANA_NOVA = {'reel': {'opcoes': 4, 'escolher': 2}, 'longo': {'opcoes': 2, 'escolher': 1},
                    'carrossel': {'opcoes': 5, 'escolher': 4}, 'reel_ia': {'opcoes': 2, 'escolher': 0},
                    'estatico': {'opcoes': 3, 'escolher': 0}}


def cota_do_tema(dados):
    base = COTA_SEMANA_NOVA if (dados.get('lancamento') or '') >= SEMANA_NOVA else {}
    return {**COTA_PADRAO, **base, **dados.get('cota', {})}


NO_AR = ('publicado', 'programado', 'aprovado')
SITUACAO_ROTULO = {'publicado': 'Publicado', 'programado': 'Programado', 'aprovado': 'Aprovado',
                   'opcao': 'Para decidir', 'banco': 'Banco do tema', 'descartado': 'Descartado'}
DIAS = ['seg', 'ter', 'qua', 'qui', 'sex', 'sáb', 'dom']


def ler(pasta):
    p = Path(pasta) / 'tema.json'
    if not p.exists():
        sys.exit(f'tema.json não encontrado em {pasta}')
    return json.loads(p.read_text(encoding='utf-8'))


def gravar(pasta, dados):
    (Path(pasta) / 'tema.json').write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding='utf-8')


def situacao(p):
    d = (p.get('decisao') or '').lower()
    if p.get('situacao') in NO_AR:
        return p['situacao']
    if d == 'aprovado':
        return 'aprovado'
    if d == 'descartado':
        return 'descartado'
    return p.get('situacao', 'opcao')


def placar(dados):
    cota = cota_do_tema(dados)
    linhas, falta = [], []
    for f in ORDEM_FMT:
        ps = [p for p in dados['pecas'] if p['formato'] == f]
        no_ar = [p for p in ps if situacao(p) in NO_AR]
        abertas = [p for p in ps if situacao(p) == 'opcao']
        vistas = len([p for p in ps if situacao(p) != 'banco'])
        c = {**COTA_PADRAO[f], **cota[f]}
        if 'minimo' in c:  # cota da semana com o artigo (10/12/2026): mínimo que vai ao ar
            c['escolher'] = c['minimo']
            c['opcoes'] = max(c['minimo'], len([p for p in ps if situacao(p) not in ('banco', 'descartado')]))
        ok = len(no_ar) >= c['escolher']
        linhas.append(dict(formato=f, rotulo=FORMATOS[f][1], no_ar=len(no_ar), escolher=c['escolher'],
                           abertas=len(abertas), vistas=vistas, opcoes=c['opcoes'], ok=ok))
        nova = (dados.get('lancamento') or '') >= SEMANA_NOVA
        if nova and vistas < c['opcoes']:
            extra = ', como extra' if not c['escolher'] else ''
            falta.append(f'{FORMATOS[f][1]}: criar opções (tem {vistas} de {c["opcoes"]}{extra}).')
        elif not ok:
            faltam = c['escolher'] - len(no_ar)
            if abertas:
                falta.append(f'{FORMATOS[f][1]}: escolher {faltam} entre as {len(abertas)} opções abertas.')
            else:
                falta.append(f'{FORMATOS[f][1]}: faltam opções. A cota pede {c["opcoes"]} para escolher {c["escolher"]}.')
    falta += dados.get('pendencias', [])
    return linhas, falta


def data_br(p):
    d, h = p.get('data'), p.get('hora')
    if not d:
        return ''
    try:
        x = dt.date.fromisoformat(d)
        s = f'{DIAS[x.weekday()]} {x.day:02d}/{x.month:02d}'
    except ValueError:
        s = d
    return s + (f', {h.replace(":", "h")}' if h else '')


def miniatura(pasta, origem, largura=480):
    """Devolve a imagem como JPG leve embutido no próprio HTML (data URI).

    A imagem vai dentro do arquivo para a página abrir completa em qualquer lugar
    (no app, no celular, num anexo), sem depender da pasta img/ ao lado.
    """
    import base64, io
    src = Path(origem)
    if not src.is_absolute():
        src = RAIZ / origem
    if not src.exists():
        return None
    try:
        from PIL import Image
        im = Image.open(src).convert('RGB')
        if im.width > largura:
            im = im.resize((largura, round(im.height * largura / im.width)))
        buf = io.BytesIO()
        im.save(buf, 'JPEG', quality=78)
        dados = buf.getvalue()
    except Exception:
        dados = src.read_bytes()
    return 'data:image/jpeg;base64,' + base64.b64encode(dados).decode('ascii')


def palavras(texto):
    return len(re.findall(r"[\wÀ-ú%$]+", texto or ''))


def bloco_locucao(p):
    """Locução para gravar: o texto falado, com o papel de cada trecho e a duração estimada."""
    loc = p.get('locucao')
    if not loc:
        return ''
    n = sum(palavras(t) for _, t in loc)
    if p['formato'] == 'reel_ia':
        dur = f'cerca de {round(n / 3.2)} s na voz de IA'
    else:
        base = n / 2.2
        dur = f'cerca de {round(base + 3)} a {round(base + 6)} s no seu ritmo, com as pausas'
    linhas = ''.join(f'<p><span class="beat">{e(k)}</span>{e(v)}</p>' for k, v in loc)
    titulo = 'Locução da voz de IA' if p['formato'] == 'reel_ia' else 'Locução para você gravar'
    return f'<div class="loc"><h4>{titulo} · {n} palavras · {dur}</h4>{linhas}</div>'


def bloco_cenas(pasta, p):
    """Roteiro em cenas do Reel de IA: cada cena é um quadro 9:16 com a imagem e o texto da tela, e a voz embaixo."""
    cenas = p.get('cenas')
    if not cenas:
        return ''
    t0, quadros = 0.0, ''
    for i, c in enumerate(cenas, 1):
        dur = max(1.5, palavras(c.get('voz')) / 3.2)
        img = miniatura(pasta, c['imagem'], 360) if c.get('imagem') else None
        fundo = f'<img loading="lazy" src="{img}">' if img else f'<div class="gerar">Imagem a gerar<br><span>{e(c.get("descricao"))}</span></div>'
        tela = f'<div class="tela">{e(c.get("tela"))}</div>' if c.get('tela') else ''
        leg = f'<div class="leg">{e(c.get("voz"))}</div>' if c.get('voz') else ''
        origem = '' if not img else f'<div class="orig">{e(c.get("descricao"))}</div>'
        quadros += (f'<div class="cena"><div class="quadro">{fundo}{tela}{leg}</div>'
                    f'<div class="t">Cena {i} · {t0:.1f} a {t0 + dur:.1f} s</div>'
                    f'<div class="voz"><b>Voz:</b> {e(c.get("voz"))}</div>{origem}</div>')
        t0 += dur
    return (f'<div class="sb"><h4>As cenas, na ordem · troca de cena a cada frase · cerca de {round(t0)} s</h4>'
            f'<p class="sbx">Em cada quadro: em cima, o texto grande da cena; embaixo, a legenda, que acompanha a voz palavra por palavra.</p>'
            f'<div class="cenas">{quadros}</div></div>')


def rotulo_num(p):
    m = re.match(r'op(\d+)$', p['id'])
    return f'Opção {m.group(1)}' if m else ''


def e(t):
    return html.escape(str(t or ''))


def card(pasta, p, num):
    st = situacao(p)
    fixo = st in NO_AR and p.get('situacao') in NO_AR
    imgs = [miniatura(pasta, i) for i in p.get('imagens', [])]
    imgs = [i for i in imgs if i]
    story = miniatura(pasta, p['story']) if p.get('story') else None
    trilho = ''
    if imgs or story:
        trilho = '<div class="linha"><div class="trilho">' + ''.join(f'<img loading="lazy" src="{i}">' for i in imgs) + '</div>'
        if story:
            trilho += f'<div class="story"><img loading="lazy" src="{story}"><span>Story{(" " + e(p.get("story_codigo"))) if p.get("story_codigo") else ""}</span></div>'
        trilho += '</div>'
    meta = []
    if p.get('mandala'):
        meta.append(f'<b>Mandala:</b> {e(p["mandala"])}')
    if p.get('objetivo'):
        meta.append(f'<b>Objetivo:</b> {e(p["objetivo"])}')
    if p.get('data'):
        meta.append(f'<b>{"No ar" if st == "publicado" else "Dia"}:</b> {e(data_br(p))}')
    if p.get('fabrica'):
        meta.append(f'<b>Fábrica:</b> {e(p["fabrica"])}')
    if p.get('fonte'):
        meta.append(f'<b>De onde vem:</b> {e(p["fonte"])}')
    corpo = ''
    if p.get('ideia'):
        corpo += f'<p class="ideia">{e(p["ideia"])}</p>'
    corpo += bloco_cenas(pasta, p) + bloco_locucao(p)
    if p.get('esqueleto'):
        corpo += '<details><summary>Ver o esqueleto (as cinco linhas)</summary><ol class="esq">' if p.get('locucao') else '<ol class="esq">'
        corpo += '' + ''.join(f'<li><b>{e(k)}:</b> {e(v)}</li>' for k, v in p['esqueleto']) + ('</ol></details>' if p.get('locucao') else '</ol>')
    if p.get('hipotese'):
        corpo += f'<p class="hip"><b>Hipótese:</b> {e(p["hipotese"])}</p>'
    if p.get('legenda'):
        paras = ''.join(f'<p>{e(x)}</p>' for x in p['legenda'].split('\n\n') if x.strip())
        corpo += f'<details><summary>Ler a legenda do post</summary>{paras}</details>'
    if p.get('roteiro'):
        paras = ''.join(f'<p>{e(x)}</p>' for x in p['roteiro'].split('\n\n') if x.strip())
        corpo += f'<details><summary>Ler o roteiro</summary>{paras}</details>'
    if p.get('nota'):
        corpo += f'<p class="nota">{e(p["nota"])}</p>'
    pid = e(p['id'])
    tit = e(p['titulo'])
    fmt = FORMATOS.get(p['formato'], (p['formato'],))[0]
    codigo = f'<span class="cod">{e(p["codigo"])}</span>' if p.get('codigo') else ''
    rotulo = f'<span class="sit s-{st}">{SITUACAO_ROTULO.get(st, st)}</span>'
    if fixo:
        controles = f'''<details class="coment"><summary>Comentar esta peça</summary>
<textarea data-id="{pid}" data-tit="{tit}" data-fmt="{e(fmt)}" data-fixo="1" placeholder="O que mudar nela"></textarea></details>'''
    else:
        dec = (p.get('decisao') or '').lower()
        com = e(p.get('comentario'))
        def rb(v, r):
            return f'<label class="d d-{v}"><input type="radio" name="d-{pid}" value="{v}" {"checked" if dec == v else ""}> {r}</label>'
        controles = f'''<div class="decide" data-id="{pid}" data-tit="{tit}" data-fmt="{e(fmt)}">
{rb("aprovado", "Aprovado")}{rb("comentarios", "Comentários")}{rb("descartado", "Descartado")}
<textarea placeholder="Comentário (o que mudar, ou por que descartar)">{com}</textarea></div>'''
    return f'''<article class="op op-{st}" id="{pid}"><header>{f'<span class="num">{num}</span>' if num else ''}<span class="fmt">{e(fmt)}</span>{codigo}{rotulo}
<h3>{tit}</h3><div class="meta">{" · ".join(meta)}</div></header>{trilho}{corpo}{controles}</article>'''


CSS = '''
:root{--esm:#0B3B2E;--ouro:#C8A44D;--terra:#C0532E;--creme:#F7F2E8;--tinta:#14181B;--cinza:#5d6770;--verde:#1f7a4d}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,sans-serif;background:var(--creme);color:var(--tinta);line-height:1.5;padding-bottom:130px}
.topo{background:var(--esm);color:#fff;padding:44px 6vw 38px}
.topo h1{font:700 clamp(30px,4vw,46px)/1.1 Fraunces}.topo p{opacity:.88;margin-top:10px;max-width:920px}
section{padding:30px 6vw 8px}h2{font:800 26px Inter;margin-bottom:4px}.sub{color:var(--cinza);margin-bottom:18px;max-width:900px}
table{border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 8px 24px rgba(0,0,0,.06);min-width:min(760px,100%)}
th,td{padding:12px 16px;text-align:left;border-bottom:1px solid #eee;font-size:15px}th{background:#efe8da;font-weight:800}
.okc{color:var(--verde);font-weight:800}.fal{color:var(--terra);font-weight:800}
ul.falta{background:#fff;border-left:6px solid var(--terra);border-radius:12px;padding:16px 22px 16px 40px;max-width:900px;box-shadow:0 8px 24px rgba(0,0,0,.06)}
ul.falta li{margin:6px 0}
.op{background:#fff;border-radius:20px;padding:22px 24px;margin-bottom:22px;box-shadow:0 8px 24px rgba(0,0,0,.06)}
.op-publicado,.op-programado{background:#fbfaf6}
.op-descartado{opacity:.55}
.num{display:inline-block;background:var(--terra);color:#fff;font:800 13px Inter;padding:5px 12px;border-radius:30px;margin-right:6px}
.fmt,.cod,.sit{display:inline-block;font:700 13px Inter;padding:5px 12px;border-radius:30px;margin-right:6px}
.fmt{background:var(--creme)}.cod{background:var(--esm);color:#fff}
.s-publicado,.s-programado,.s-aprovado{background:#dff3e7;color:var(--verde)}.s-opcao{background:#fff1d6;color:#8a5a00}
.s-banco{background:#e9edf3;color:#33415c}.s-descartado{background:#eee;color:#666}
.op h3{font:700 24px/1.25 Fraunces;margin:12px 0 6px}.meta{font-size:14px;color:var(--cinza)}.meta b{color:var(--tinta)}
.linha{display:flex;gap:14px;margin-top:16px;align-items:flex-start}
.trilho{flex:1;display:flex;gap:10px;overflow-x:auto;padding-bottom:8px}
.trilho img{height:360px;border-radius:10px;flex:none}.story{flex:none;text-align:center}
.story img{height:360px;border-radius:10px;display:block}.story span{font:700 12px Inter;color:var(--cinza)}
.ideia{margin-top:14px;font-size:16px;max-width:820px}
.esq{margin:12px 0 0 22px;max-width:820px}.esq li{margin:4px 0}
.hip{margin-top:10px;font-size:14px;color:var(--cinza);max-width:820px}.nota{margin-top:10px;font-size:14px;color:#8a5a00;max-width:820px}
details{margin-top:12px;background:var(--creme);border-radius:12px;padding:10px 16px;max-width:900px}
summary{cursor:pointer;font-weight:700}details p{margin-top:8px;font-size:15px}
.decide{margin-top:16px;display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.d{display:inline-flex;gap:8px;align-items:center;font:800 15px Inter;cursor:pointer;padding:9px 16px;border-radius:12px;border:2px solid #ddd;background:#fff}
.d input{width:18px;height:18px}.d-aprovado:has(input:checked){background:#dff3e7;border-color:var(--verde)}
.d-comentarios:has(input:checked){background:#fff1d6;border-color:#d99a00}.d-descartado:has(input:checked){background:#eee;border-color:#888}
textarea{width:100%;max-width:900px;min-height:64px;margin-top:6px;border:1px solid #ddd;border-radius:10px;padding:10px;font:15px Inter}
.coment{background:transparent;padding:0}
.barra{position:fixed;left:0;right:0;bottom:0;background:var(--tinta);color:#fff;padding:14px 6vw;font:600 15px Inter;display:flex;gap:16px;align-items:center;flex-wrap:wrap;z-index:9}
.barra b{color:var(--ouro)}.barra button{background:var(--ouro);border:0;color:var(--tinta);font:800 14px Inter;padding:10px 16px;border-radius:10px;cursor:pointer}
.loc{margin-top:16px;background:#f3f7f4;border-left:6px solid var(--esm);border-radius:12px;padding:14px 20px;max-width:900px}
.loc h4,.sb h4{font:800 15px Inter;margin-bottom:6px}.loc p{margin:8px 0;font-size:16px}
.beat{display:inline-block;min-width:92px;font:800 11px Inter;text-transform:uppercase;letter-spacing:.04em;color:var(--esm);background:#dfeae3;border-radius:6px;padding:2px 8px;margin-right:8px}
.sb{margin-top:16px}.sbx{font-size:14px;color:var(--cinza);margin-bottom:10px}
.cenas{display:flex;gap:14px;overflow-x:auto;padding-bottom:10px}
.cena{flex:none;width:200px}.quadro{position:relative;width:200px;height:356px;border-radius:12px;overflow:hidden;background:#2b2f33}
.quadro img{width:100%;height:100%;object-fit:cover;display:block}
.quadro .gerar{height:100%;display:flex;flex-direction:column;justify-content:center;padding:16px;color:#e9e3d6;font:800 13px Inter;text-align:center;border:2px dashed #6b7177;border-radius:12px}
.quadro .gerar span{font:500 12px/1.4 Inter;margin-top:8px;color:#cfc8bb}
.quadro .tela{position:absolute;top:16%;left:10px;right:10px;text-align:center;font:900 19px/1.15 Inter;color:#fff;text-transform:uppercase;text-shadow:0 2px 10px rgba(0,0,0,.85)}
.quadro .leg{position:absolute;bottom:13%;left:10px;right:10px;text-align:center;font:800 11px/1.3 Inter;text-transform:uppercase;color:#fff;background:rgba(0,0,0,.6);padding:5px 6px;border-radius:6px}
.cena .t{font:800 12px Inter;color:var(--terra);margin-top:6px}.cena .voz{font-size:14px;margin-top:2px}.cena .orig{font-size:12px;color:var(--cinza);margin-top:4px}
.ajuda{background:#fff7e3;border-radius:12px;padding:12px 16px;margin-top:14px;color:var(--tinta);max-width:900px;font-size:15px}
@media(max-width:700px){.trilho img,.story img{height:260px}.linha{flex-direction:column}}
'''

JS = '''
const K='tema-'+document.body.dataset.tema;
let salvo=JSON.parse(localStorage.getItem(K)||'null');
if(!salvo&&document.body.dataset.antigo){salvo=JSON.parse(localStorage.getItem('tema-'+document.body.dataset.antigo)||'null');}
salvo=salvo||{};
document.querySelectorAll('.decide').forEach(b=>{const id=b.dataset.id,s=salvo[id];
  if(s){const r=b.querySelector(`input[value="${s.d}"]`);if(r)r.checked=true;if(s.c)b.querySelector('textarea').value=s.c;}});
document.querySelectorAll('textarea[data-fixo]').forEach(t=>{const s=salvo[t.dataset.id];if(s&&s.c)t.value=s.c;});
function junta(){const o={};
  document.querySelectorAll('.decide').forEach(b=>{const r=b.querySelector('input:checked'),c=b.querySelector('textarea').value.trim();
    if(r||c)o[b.dataset.id]={d:r?r.value:'comentarios',c,t:b.dataset.tit,f:b.dataset.fmt};});
  document.querySelectorAll('textarea[data-fixo]').forEach(t=>{const c=t.value.trim();if(c)o[t.dataset.id]={d:'comentarios',c,t:t.dataset.tit,f:t.dataset.fmt,fixo:1};});
  return o;}
function at(){const o=junta();localStorage.setItem(K,JSON.stringify(o));
  const tot=document.querySelectorAll('.decide').length,dec=Object.values(o).filter(x=>!x.fixo).length;
  const a=Object.values(o).filter(x=>x.d==='aprovado').length,c=Object.values(o).filter(x=>x.d==='comentarios').length,d=Object.values(o).filter(x=>x.d==='descartado').length;
  document.getElementById('cont').textContent=`${dec} de ${tot} decididas: ${a} aprovadas, ${c} com comentário, ${d} descartadas`;}
document.addEventListener('input',at);document.addEventListener('change',at);at();
const R={aprovado:'APROVADO',comentarios:'COMENTÁRIOS',descartado:'DESCARTADO'};
document.getElementById('cop').onclick=()=>{const o=junta();
  let t=`Decisões do tema ${document.body.dataset.tema} · ${document.body.dataset.nome}\\n`;
  for(const [id,x] of Object.entries(o)){t+=`[${id}] ${R[x.d]} · ${x.f} · ${x.t}`+(x.c?` | Comentário: ${x.c.replace(/\\n+/g,' ')}`:'')+'\\n';}
  const ok=()=>{const b=document.getElementById('cop');b.textContent='Copiado. Cole na conversa';setTimeout(()=>b.textContent='Copiar decisões para colar na conversa',2500);};
  const mostra=()=>{let a=document.getElementById('txtdec');if(!a){a=document.createElement('textarea');a.id='txtdec';a.style.cssText='position:fixed;left:6vw;right:6vw;bottom:80px;height:40vh;z-index:10;font:14px Inter;padding:12px;border:3px solid #C8A44D';document.body.appendChild(a);}
    a.value=t;a.focus();a.select();try{document.execCommand('copy');ok();}catch(_){}};
  if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(ok,mostra);}else{mostra();}};
'''


def montar(pasta):
    dados = ler(pasta)
    linhas, falta = placar(dados)
    tab = '<table><tr><th>Formato</th><th>No ar ou aprovado</th><th>A cota pede</th><th>Opções abertas</th><th>Situação</th></tr>'
    for l in linhas:
        sit = '<span class="okc">Completo</span>' if l['ok'] else '<span class="fal">Falta</span>'
        tab += f'<tr><td>{e(l["rotulo"])}</td><td>{l["no_ar"]}</td><td>{l["escolher"]} de {l["opcoes"]} opções</td><td>{l["abertas"]}</td><td>{sit}</td></tr>'
    tab += '</table>'
    fal = '<ul class="falta">' + ''.join(f'<li>{e(x)}</li>' for x in falta) + '</ul>' if falta else '<p class="sub">Nada falta neste tema.</p>'
    secoes = ''
    grupos = [(f, [p for p in dados['pecas'] if p['formato'] == f and situacao(p) != 'banco']) for f in ORDEM_FMT]
    for f, ps in grupos:
        if not ps:
            continue
        ps.sort(key=lambda p: (0 if situacao(p) in NO_AR else 1 if situacao(p) == 'opcao' else 2, p.get('data') or '9', p['id']))
        cards = ''
        for p in ps:
            cards += card(pasta, p, rotulo_num(p))
        nota = dados.get('notas_secao', {}).get(f, '')
        secoes += f'<section><h2>{e(FORMATOS[f][1])}</h2>{f"<p class=sub>{e(nota)}</p>" if nota else ""}{cards}</section>'
    banco = [p for p in dados['pecas'] if situacao(p) == 'banco']
    if banco:
        cards = ''.join(card(pasta, p, rotulo_num(p)) for p in banco)
        secoes += f'<section><h2>Banco do tema</h2><p class="sub">Ângulos que ficam guardados para outra semana ou para reaproveitar. Pode aprovar, comentar ou descartar também.</p>{cards}</section>'
    sub = dados.get('subtitulo', '')
    corpo = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(dados["codigo"])} · {e(dados["nome"])}: aprovação</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Fraunces:opsz,wght@9..144,700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body data-tema="{e(dados["codigo"])}" data-nome="{e(dados["nome"])}" data-antigo="{e(dados.get("codigo_antigo", ""))}">
<div class="topo"><h1>Tema {e(dados["codigo"])}: {e(dados["nome"])}</h1><p>{e(sub)}</p>
<p>Em cada opção, marque Aprovado, Comentários ou Descartado. O código oficial (R, C, E, A, ST) entra só nas aprovadas.</p>
<p class="ajuda"><b>Como o Claude vê o que você marcou:</b> as marcas e os comentários ficam guardados só neste navegador, e o Claude não consegue ler daqui. Quando terminar, clique em <b>Copiar decisões</b>, na barra de baixo, e cole na conversa. É esse texto colado que dá o código às aprovadas e leva os seus comentários para a correção.</p></div>
<section><h2>Placar do tema</h2><p class="sub">{"Mínimo da semana: 2 Reels de descoberta (segunda e sexta), 1 vídeo longo (quarta) e 4 carrosséis." if (dados.get("lancamento") or "") >= SEMANA_NOVA else "A cota deste tema está na tabela."} Todo post do feed ganha story.</p>{tab}</section>
<section><h2>O que ainda falta</h2>{fal}</section>
{secoes}
<div class="barra"><span id="cont"></span><button id="cop">Copiar decisões para colar na conversa</button><span style="opacity:.7">Atualizado em {dt.date.today().strftime("%d/%m/%Y")}</span></div>
<script>{JS}</script></body></html>'''
    saida = Path(pasta) / f'{dados["codigo"]}_aprovacao.html'
    saida.write_text(corpo, encoding='utf-8')
    print(saida)


def aplicar(pasta, arquivo):
    dados = ler(pasta)
    texto = Path(arquivo).read_text(encoding='utf-8')
    por_id = {p['id']: p for p in dados['pecas']}
    mapa = {'APROVADO': 'aprovado', 'COMENTÁRIOS': 'comentarios', 'COMENTARIOS': 'comentarios', 'DESCARTADO': 'descartado'}
    feitos = []
    for m in re.finditer(r'^\s*\[([^\]]+)\]\s+(APROVADO|COMENT[ÁA]RIOS|DESCARTADO)\b[^|\n]*(?:\|\s*Comentário:\s*(.*))?$', texto, re.M):
        pid, dec, com = m.group(1), mapa[m.group(2)], (m.group(3) or '').strip()
        p = por_id.get(pid)
        if not p:
            feitos.append(f'{pid}: não existe no tema')
            continue
        if p.get('situacao') in NO_AR:
            p['comentario'] = com
            feitos.append(f'{pid}: comentário na peça que já está no ar')
            continue
        p['decisao'] = dec
        p['comentario'] = com
        feitos.append(f'{pid}: {dec}' + (f' ({com})' if com else ''))
    dados.setdefault('historico', []).append({'data': dt.date.today().isoformat(), 'decisoes': feitos})
    gravar(pasta, dados)
    print(json.dumps({'aplicadas': feitos}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, pasta = sys.argv[1], sys.argv[2]
    if cmd == 'montar':
        montar(pasta)
    elif cmd == 'placar':
        linhas, falta = placar(ler(pasta))
        print(json.dumps({'placar': linhas, 'falta': falta}, ensure_ascii=False, indent=2))
    elif cmd == 'aplicar':
        aplicar(pasta, sys.argv[3])
    else:
        sys.exit(__doc__)
