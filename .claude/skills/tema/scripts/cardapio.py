# Monta o cardápio do tema: página com respostas salvas no banco do artifact, em duas rodadas.
#   Rodada 1, Pauta: o Rodrigo decide o que vai ser produzido (coleção "respostas").
#   Rodada 2, Publicação: o Rodrigo aprova a peça pronta para publicar (coleção "publicacao").
# Uso: py -3 cardapio.py "<pasta do tema>" saida.html
# Lê tema.json e conversa.json (histórico de cada peça: pedido do Rodrigo e resposta do Claude).
# Peça na rodada 2: situacao "produzido", com "previa" (lista de caminhos de imagem) e "arquivos"
# (lista de {"rotulo", "caminho"}), além do texto final em legenda, locucao ou esqueleto.
import base64, io, json, sys, html
from pathlib import Path

pasta = Path(sys.argv[1]); saida = Path(sys.argv[2])
RAIZ = Path(__file__).resolve().parents[4]
tema = json.loads((pasta / "tema.json").read_text(encoding="utf-8"))
conv_arq = pasta / "conversa.json"
conversa = json.loads(conv_arq.read_text(encoding="utf-8")) if conv_arq.exists() else {}
rodada = conversa.pop("_rodada", 1) if isinstance(conversa.get("_rodada"), int) else 1

# Mínimo da semana (24/12/2026): 2 Reels de descoberta, 1 vídeo longo e 4 carrosséis. O resto entra como extra.
FORMATOS = [
    ("reel", "Reel gravado", 2),
    ("longo", "Vídeo longo de quarta", 0),
    ("carrossel", "Carrossel", 4),
    ("reel_ia", "Reel curto de IA", 0),
    ("estatico", "Estático", 0),
    ("divulgacao", "Divulgação do artigo", 0),
    ("anuncio", "Anúncio em vídeo", 0),
]
# Tema lançado a partir de 11/01/2027 já pede o vídeo longo, sem depender do tema.json.
SEMANA_NOVA = (tema.get("lancamento") or "") >= "2027-01-11"
cota = {**({"longo": {"minimo": 1}} if SEMANA_NOVA else {}), **tema.get("cota", {})}
fmts = [(k, n, cota.get(k, {}).get("minimo", m)) for k, n, m in FORMATOS]


def miniatura(caminho):
    p = Path(caminho)
    if not p.is_absolute():
        p = RAIZ / p
    if not p.exists():
        return None
    try:
        from PIL import Image
        im = Image.open(p).convert("RGB")
        im.thumbnail((900, 1200))  # grande o bastante para ler na tela cheia
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=80)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    except Exception:
        return None


pecas = []
for p in tema["pecas"]:
    if p.get("situacao") not in ("opcao", "banco", "aprovado", "produzido", "programado", "publicado"):
        continue
    q = dict(p)
    if q.get("situacao") == "produzido":
        q["previa_img"] = [x for x in (miniatura(c) for c in q.get("previa", [])) if x]
    pecas.append(q)

dados = {"codigo": tema["codigo"], "rodada": rodada, "formatos": fmts, "pecas": pecas, "conversa": conversa,
         "notas": tema.get("notas_secao", {})}
dados_json = json.dumps(dados, ensure_ascii=False).replace("<", "\\u003c")
e = html.escape
pend = "".join(f"<li>{e(x)}</li>" for x in tema.get("pendencias", []))

pagina = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cardápio {e(tema["codigo"])}</title>
<meta name="claude:search" content="Cardápio de aprovação dos criativos de um tema da linha editorial, em duas rodadas: primeiro a pauta do que vai ser produzido, depois a aprovação da peça pronta para publicar. Cada peça tem botões de decisão, um comentário salvo na página e o histórico da conversa sobre ela. Visual escuro em verde-esmeralda e dourado, com placar do mínimo da semana.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600;700&display=swap">
<style>
/* VOICE: mesa de aprovação do dono, direta e calma.
   IDEA: um cardápio de restaurante, cada prato é um post: primeiro o pedido (pauta), depois o prato pronto (publicação).
   PICTURE: o placar do mínimo da semana no topo, como a comanda da mesa.
   COLOUR and TYPE: esmeralda escuro e dourado do Do Custo ao Lucro; Fraunces nos títulos, Inter no texto.
   LAYOUT: uma coluna de leitura de 860px, duas abas de rodada, uma ficha por peça, resposta no pé de cada ficha. */
:root{{color-scheme:light dark;
--bg:light-dark(#f3f6f2,#08130f);--card:light-dark(#ffffff,#0e1d17);--card2:light-dark(#eef3ee,#132820);--line:light-dark(#d5e1d8,#1f3a2f);
--ink:light-dark(#14231c,#e7efe9);--muted:light-dark(#55695f,#9fb5aa);--gold:light-dark(#8a6610,#e2b84f);--ok:light-dark(#1d8a52,#4fd18b);--adj:light-dark(#a86c00,#f0b43c);--no:light-dark(#b23a2c,#ef6a5b)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
.w{{max-width:1280px;margin:0 auto;padding:24px max(16px,4vw) 120px}}
h1,h2,h3{{font-family:Fraunces,Georgia,serif;line-height:1.1;text-wrap:balance;margin:0}}
h1{{font-size:clamp(28px,5vw,40px)}} h2{{font-size:24px;margin:40px 0 6px}} h3{{font-size:20px}}
.sub{{color:var(--muted);margin:8px 0 18px}}
.placar{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));gap:10px;margin:18px 0}}
.casa{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}}
.casa b{{display:block;font-size:14px}} .casa span{{font-size:28px;font-family:Fraunces,serif;font-variant-numeric:tabular-nums}} .casa small{{color:var(--muted);font-size:13px;display:block}}
.casa.cheia{{border-color:var(--ok)}}
.abas{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;margin:6px 0 0}}
.abas button{{border-radius:12px;min-height:56px;text-align:left;padding:8px 14px;line-height:1.25}}
.abas button small{{display:block;color:var(--muted);font-size:13px}}
.abas button[aria-selected=true]{{border-color:var(--gold);box-shadow:inset 0 0 0 1px var(--gold)}}
.topo{{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 0;display:flex;flex-wrap:wrap;gap:8px;align-items:center}}
.topo .cont{{font-size:14px;color:var(--muted);flex:1 1 200px}}
button{{font:inherit;font-size:14px;min-height:40px;border-radius:99px;border:1px solid var(--line);background:var(--card);color:var(--ink);padding:6px 14px;cursor:pointer}}
button:focus-visible,textarea:focus-visible{{outline:2px solid var(--gold);outline-offset:2px}}
.filtros button[aria-pressed=true]{{border-color:var(--gold);color:var(--gold)}}
#copiar{{color:var(--gold)}}
.aviso{{font-size:13px;color:var(--adj);margin:6px 0 0;width:100%}}
.nota{{color:var(--muted);font-size:14px;margin:0 0 12px}}
.op{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:0 0 14px}}
.op[data-estado=aprovado]{{border-color:var(--ok)}} .op[data-estado=ajustar]{{border-color:var(--adj)}} .op[data-estado=descartado]{{opacity:.6}}
.op[hidden],.rod[hidden],.selo[hidden]{{display:none}}
.meta{{font-size:13px;color:var(--muted);margin:6px 0 10px}}
.ideia{{margin:0 0 10px}}
.selo{{display:inline-block;font-size:13px;font-weight:600;border-radius:99px;padding:3px 10px;margin:0 0 8px;background:var(--adj);color:#1a1200}}
.bloco{{background:var(--card2);border-radius:10px;padding:12px 14px;margin:10px 0}}
.bloco h4{{margin:0 0 6px;font-size:13px;color:var(--gold);font-weight:600}}
.fala p{{margin:0 0 8px}} .fala em{{color:var(--muted);font-style:normal;font-size:13px;display:block}}
.cenas,.previa{{display:grid;grid-auto-flow:column;grid-auto-columns:150px;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:6px}}
.previa{{grid-auto-columns:220px}} .previa img{{width:100%;border-radius:10px;scroll-snap-align:start;display:block;cursor:zoom-in}}
/* tela cheia da prévia: clicar na imagem abre grande; setas, teclado e deslizar passam para o lado */
.lb{{position:fixed;inset:0;z-index:50;background:rgba(4,10,8,.94);display:flex;align-items:center;justify-content:center;touch-action:pan-y}}
.lb[hidden]{{display:none}}
.lb img{{max-width:min(92vw,1100px);max-height:88vh;border-radius:10px;box-shadow:0 20px 60px rgba(0,0,0,.6);user-select:none}}
.lb button{{position:absolute;background:rgba(255,255,255,.1);color:#fff;border:1px solid rgba(255,255,255,.25);border-radius:99px;width:52px;height:52px;font-size:26px;line-height:1;cursor:pointer}}
.lb button:hover{{background:rgba(255,255,255,.22)}}
.lb .ant{{left:max(12px,2vw);top:50%;transform:translateY(-50%)}} .lb .prox{{right:max(12px,2vw);top:50%;transform:translateY(-50%)}}
.lb .fechar{{top:16px;right:16px}}
.lb .cont{{position:absolute;bottom:14px;left:0;right:0;text-align:center;color:#cfd8d3;font-size:14px}}
.lb button[disabled]{{opacity:.25;cursor:default}}
.cena{{scroll-snap-align:start;display:flex;flex-direction:column;gap:6px}}
.quadro{{aspect-ratio:9/16;border:1px dashed var(--line);border-radius:10px;padding:10px;display:flex;flex-direction:column;justify-content:space-between;background:var(--card)}}
.quadro .tela{{font-family:Fraunces,serif;font-size:17px;line-height:1.15}} .quadro .desc{{font-size:12px;color:var(--muted)}}
.cena .voz{{font-size:13px}}
details summary{{cursor:pointer;color:var(--muted);font-size:14px;min-height:32px}}
dl.esq{{display:grid;grid-template-columns:minmax(0,9em) minmax(0,1fr);gap:4px 12px;margin:8px 0 0;font-size:14px}} dl.esq dt{{color:var(--muted)}} dl.esq dd{{margin:0}}
.leg{{white-space:pre-wrap;font-size:14px}}
.conv{{border-left:2px solid var(--line);margin:12px 0 0;padding:0 0 0 12px}}
.conv .msg{{margin:0 0 10px;font-size:14px}} .conv .quem{{font-weight:600;font-size:13px}} .conv .quem.c{{color:var(--gold)}} .conv .msg p{{margin:2px 0 0;white-space:pre-wrap}}
.resp{{border-top:1px solid var(--line);margin-top:14px;padding-top:12px}}
.botoes{{display:flex;flex-wrap:wrap;gap:8px}}
.botoes button[aria-pressed=true][data-e=aprovado]{{background:var(--ok);color:#06120d;border-color:var(--ok)}}
.botoes button[aria-pressed=true][data-e=ajustar]{{background:var(--adj);color:#1a1200;border-color:var(--adj)}}
.botoes button[aria-pressed=true][data-e=descartado]{{background:var(--no);color:#fff;border-color:var(--no)}}
textarea{{width:100%;min-height:76px;margin-top:10px;font:16px/1.45 Inter,system-ui,sans-serif;background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:10px}}
.salvo{{font-size:12px;color:var(--muted);margin-top:4px;min-height:16px}}
.copia{{margin-top:10px;width:100%}} .copia textarea{{min-height:160px}}
ul.pend{{margin:6px 0 0;padding-left:20px}}
.tres{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:10px}}
.item{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-size:14px}}
.item.rec{{border-color:var(--gold)}} .item b{{display:block;font-size:12px;color:var(--muted);font-weight:600;margin-bottom:4px}}
.item .frase{{font-family:Fraunces,serif;font-size:18px;line-height:1.2;margin:0 0 6px}} .item p{{margin:0 0 4px}} .item small{{color:var(--muted);display:block}}
.agenda{{list-style:none;margin:0;padding:0;background:var(--card);border:1px solid var(--line);border-radius:14px}}
.agenda li{{display:flex;gap:14px;padding:12px 16px;border-top:1px solid var(--line)}}.agenda li:first-child{{border-top:0}}
.agenda b{{flex:0 0 92px;font-variant-numeric:tabular-nums}}.agenda small{{display:block;color:var(--ok);font-size:13px}}.agenda .falta small{{color:var(--adj)}}
.vazio{{background:var(--card);border:1px dashed var(--line);border-radius:14px;padding:18px;color:var(--muted)}}
@media (max-width:520px){{dl.esq{{grid-template-columns:minmax(0,1fr)}} dl.esq dd{{margin-bottom:6px}}}}
@media (prefers-reduced-motion:no-preference){{.op{{transition:border-color .2s}}}}
</style>
</head>
<body>
<div class="w">
  <h1>{e(tema["codigo"])} · {e(tema["nome"])}</h1>
  <p class="sub">{e(tema.get("subtitulo", ""))}</p>
  <div class="placar" id="placar"></div>
  {"<div class='casa'><b>Pendências</b><ul class='pend'>" + pend + "</ul></div>" if pend else ""}
  <div class="abas" role="tablist" aria-label="Rodadas">
    <button type="button" role="tab" id="aba-pauta" data-r="pauta" aria-selected="true">1. Pauta<small id="sub-pauta">o que vai ser produzido</small></button>
    <button type="button" role="tab" id="aba-publicacao" data-r="publicacao" aria-selected="false">2. Publicação<small id="sub-publicacao">a peça pronta, para publicar</small></button>
  </div>
  <div class="topo">
    <span class="cont" id="cont"></span>
    <div class="filtros" role="group" aria-label="Filtrar">
      <button data-f="todas" aria-pressed="true">Todas</button>
      <button data-f="abertas" aria-pressed="false">Sem resposta</button>
      <button data-f="aprovado" aria-pressed="false">Aprovadas</button>
      <button data-f="ajustar" aria-pressed="false">Ajustar</button>
    </div>
    <button id="copiar" type="button">Copiar respostas</button>
    <p class="aviso" id="aviso" hidden></p>
    <div class="copia" id="copia" hidden><p class="nota" id="copia-rot"></p><textarea id="copia-txt" readonly></textarea></div>
  </div>
  <main>
    <div class="rod" id="rod-pauta"></div>
    <div class="rod" id="rod-publicacao" hidden></div>
  </main>
</div>
<script type="application/json" id="dados">{dados_json}</script>
<script>
{{
const D = JSON.parse(document.getElementById('dados').textContent);
const CHAVE = 'cardapio2-' + D.codigo;
const COL = {{pauta: 'respostas', publicacao: 'publicacao'}};
const BOTOES = {{
  pauta: [['aprovado', 'Produzir'], ['ajustar', 'Ajustar a ideia'], ['descartado', 'Descartar']],
  publicacao: [['aprovado', 'Pode publicar'], ['ajustar', 'Ajustar'], ['descartado', 'Descartar']]
}};
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[c]);
const pal = t => String(t || '').trim().split(/\\s+/).filter(Boolean).length;
const rodadaDe = p => p.situacao === 'produzido' ? 'publicacao' : (['opcao', 'banco'].includes(p.situacao) ? 'pauta' : 'feito');
let R = {{respostas: {{}}, publicacao: {{}}}};
try {{ const g = JSON.parse(localStorage.getItem(CHAVE) || 'null'); if (g && g.respostas) R = g; }} catch (x) {{}}
let db = null, filtro = 'todas', aba = 'pauta';
const filas = {{}}, esperas = {{}};
const colDe = el => el.dataset.col;

function fala(p) {{
  let linhas = p.locucao && p.locucao.length ? p.locucao : null, rot = p.ganchos3 && p.ganchos3.length ? 'Corpo, igual nas três versões' : 'Locução';
  if (!linhas && p.cenas && p.cenas.length) {{ linhas = p.cenas.map((c, i) => ['Cena ' + (i + 1), c.voz]); rot = 'Locução da voz de IA'; }}
  if (!linhas) return '';
  const txt = linhas.map(x => x[1]).join(' ');
  const ritmo = p.formato === 'reel_ia' ? 3.2 : 2.2;
  if (p.cenas && !p.locucao) return `<div class="bloco fala"><h4>${{rot}} · ${{pal(txt)}} palavras · cerca de ${{Math.round(pal(txt) / ritmo)}} segundos</h4><p>${{esc(txt)}}</p></div>`;
  return `<div class="bloco fala"><h4>${{rot}} · ${{pal(txt)}} palavras · cerca de ${{Math.round(pal(txt) / ritmo)}} segundos</h4>` +
    linhas.map(x => `<p><em>${{esc(x[0])}}</em>${{esc(x[1])}}</p>`).join('') + '</div>';
}}
function headlines(p) {{
  if (!p.headlines || !p.headlines.length) return '';
  return `<div class="bloco"><h4>Headlines · você escolhe uma (vai na capa e no título da Meta)</h4><div class="tres">` +
    p.headlines.map((h, i) => `<div class="item ${{h.recomendada ? 'rec' : ''}}"><b>Headline ${{i + 1}} · ${{esc(h.mecanismo)}}${{h.recomendada ? ' · recomendada' : ''}}</b><p class="frase">${{esc(h.frase)}}</p><p>${{esc(h.porque)}}</p><small>Risco: ${{esc(h.risco)}}</small></div>`).join('') + '</div></div>';
}}
function ganchos3(p) {{
  if (!p.ganchos3 || !p.ganchos3.length) return '';
  return `<div class="bloco"><h4>Três ganchos · você grava os três, sai uma versão do vídeo para cada</h4><div class="tres">` +
    p.ganchos3.map(g => `<div class="item"><b>${{esc(g.g)}} · ${{esc(g.tipo)}} · ${{esc(g.palavras)}} palavras, cerca de ${{esc(g.segundos)}} s</b><p class="frase">${{esc(g.frase)}}</p><p>Na tela: ${{esc(g.tela)}}</p><small>Origem: ${{esc(g.origem)}}</small></div>`).join('') + '</div></div>';
}}
function cenas(p) {{
  if (!p.cenas || !p.cenas.length) return '';
  return `<div class="bloco"><h4>Cenas · ${{p.cenas.length}} quadros</h4><div class="cenas">` +
    p.cenas.map((c, i) => `<div class="cena"><div class="quadro"><span class="tela">${{esc(c.tela)}}</span><span class="desc">${{i + 1}}. ${{esc(c.descricao || 'Imagem a gerar')}}</span></div><span class="voz">${{esc(c.voz)}}</span></div>`).join('') + '</div></div>';
}}
function esqueleto(p) {{
  if (!p.esqueleto || !p.esqueleto.length) return '';
  const corpo = `<dl class="esq">${{p.esqueleto.map(x => `<dt>${{esc(x[0])}}</dt><dd>${{esc(x[1])}}</dd>`).join('')}}</dl>`;
  return (p.locucao && p.locucao.length) || (p.cenas && p.cenas.length) ? `<details><summary>Esqueleto</summary>${{corpo}}</details>` : `<div class="bloco"><h4>Peça</h4>${{corpo}}</div>`;
}}
function previa(p) {{
  let h = '';
  if (p.previa_img && p.previa_img.length) h += `<div class="bloco"><h4>Prévia</h4><div class="previa">${{p.previa_img.filter(u => /^data:image\\//.test(u)).map(u => `<img src="${{u}}" alt="Prévia de ${{esc(p.titulo)}}">`).join('')}}</div></div>`;
  if (p.arquivos && p.arquivos.length) h += `<div class="bloco"><h4>Arquivos no computador</h4>${{p.arquivos.map(a => `<p class="meta">${{esc(a.rotulo)}}: ${{esc(a.caminho)}}</p>`).join('')}}</div>`;
  return h;
}}
function conversa(id) {{
  const c = D.conversa[id]; if (!c || !c.length) return '';
  return '<div class="conv">' + c.map(m => `<div class="msg"><span class="quem ${{m.quem === 'Claude' ? 'c' : ''}}">${{esc(m.quem)}}${{m.em ? ' · ' + esc(m.em) : ''}}</span><p>${{esc(m.texto)}}</p></div>`).join('') + '</div>';
}}
// Comentário já respondido no histórico (a última fala do Claude veio depois dele) some do campo.
function vivo(id, r) {{
  const t = ultimoClaude(id);
  return r && r.comentario && !(t && (r.em || 0) < t) ? r.comentario : '';
}}
function ultimoClaude(id) {{
  const c = D.conversa[id] || []; const m = c[c.length - 1];
  return m && m.quem === 'Claude' ? (m.ts || 0) : 0;
}}
function ficha(p, r) {{
  const aberta = r === 'pauta' ? p.situacao === 'opcao' : true;
  return `<article class="op" id="${{esc(p.id)}}" data-id="${{esc(p.id)}}" data-col="${{COL[r]}}" data-r="${{r}}" data-formato="${{esc(p.formato)}}">
    <span class="selo" hidden>Ajustei. Leia e marque de novo.</span>
    <h3>${{esc(p.titulo)}}</h3>
    <p class="meta">${{[p.codigo, p.mandala, p.objetivo].filter(Boolean).map(esc).join(' · ')}}</p>
    ${{p.ideia ? `<p class="ideia">${{esc(p.ideia)}}</p>` : ''}}
    ${{r === 'publicacao' ? previa(p) : ''}}
    ${{headlines(p)}}${{ganchos3(p)}}${{fala(p)}}${{cenas(p)}}${{esqueleto(p)}}
    ${{p.ganchos && p.ganchos.length ? `<details><summary>Outros ganchos</summary><ul>${{p.ganchos.map(g => `<li>${{esc(g)}}</li>`).join('')}}</ul></details>` : ''}}
    ${{p.legenda ? `<details ${{r === 'publicacao' ? 'open' : ''}}><summary>Legenda</summary><p class="leg">${{esc(p.legenda)}}</p></details>` : ''}}
    ${{p.hipotese ? `<p class="meta"><b>Hipótese:</b> ${{esc(p.hipotese)}}</p>` : ''}}
    ${{p.fonte ? `<p class="meta"><b>Fonte:</b> ${{esc(p.fonte)}}</p>` : ''}}
    ${{p.nota ? `<p class="meta"><b>Nota:</b> ${{esc(p.nota)}}</p>` : ''}}
    ${{conversa(p.id)}}
    <div class="resp">
      ${{aberta ? `<div class="botoes" role="group" aria-label="Decisão">${{BOTOES[r].map(([k, t]) => `<button type="button" data-e="${{k}}" aria-pressed="false">${{t}}</button>`).join('')}}</div>` : `<p class="meta">No banco do tema, para outra semana.</p>`}}
      <textarea aria-label="Comentário sobre ${{esc(p.titulo)}}" placeholder="${{r === 'pauta' ? 'O que muda na ideia antes de produzir' : 'O que ajustar antes de publicar'}}"></textarea>
      <div class="salvo" aria-live="polite"></div>
    </div>
  </article>`;
}}
function montar() {{
  ['pauta', 'publicacao'].forEach(r => {{
    let h = '';
    D.formatos.forEach(([k, nome, min]) => {{
      const ps = D.pecas.filter(p => p.formato === k && rodadaDe(p) === r && p.situacao !== 'banco'); if (!ps.length) return;
      const titulo = nome + (r === 'pauta' ? (min ? ` · mínimo de ${{min}} por semana` : ' · extra') : '');
      h += `<section><h2>${{esc(titulo)}}</h2>${{r === 'pauta' && D.notas[k] ? `<p class="nota">${{esc(D.notas[k])}}</p>` : ''}}${{ps.map(p => ficha(p, r)).join('')}}</section>`;
    }});
    if (r === 'pauta') {{
      const banco = D.pecas.filter(p => p.situacao === 'banco');
      if (banco.length) h += `<section><h2>Banco do tema</h2><p class="nota">Ângulos guardados para outra semana.</p>${{banco.map(p => ficha(p, r)).join('')}}</section>`;
    }}
    if (r === 'publicacao') {{
      const lista = D.pecas.filter(p => rodadaDe(p) === 'feito').sort((a, b) => ((a.data || '') + (a.hora || '')).localeCompare((b.data || '') + (b.hora || '')));
      const linha = p => {{ const [a, m, d] = (p.data || '--').split('-'); const ig = 'Instagram e Facebook';
        const est = p.situacao === 'publicado' ? 'publicado' : p.situacao === 'programado' ? 'programado: ' + (p.formato === 'carrossel' || p.formato === 'reel' || p.formato === 'longo' ? 'Instagram, Facebook e YouTube' : ig) : p.editado ? 'vídeo pronto, falta aprovar e programar' : p.gravado ? 'gravado, em edição' : 'falta gravar';
        return `<li class="${{p.situacao === 'aprovado' ? 'falta' : ''}}"><b>${{d && m ? d + '/' + m : 'sem data'}}, ${{esc((p.hora || '').replace(':00', 'h'))}}</b><span>${{esc(p.codigo || '')}} ${{esc(p.titulo)}}<small>${{est}}</small></span></li>`; }};
      if (lista.length) h += `<section><h2>Já aprovadas, na ordem de publicação</h2><ul class="agenda">${{lista.map(linha).join('')}}</ul></section>`;
    }}
    if (!h) h = r === 'publicacao' ? '<p class="vazio">Nada pronto ainda. Cada peça que você mandar produzir na Pauta aparece aqui quando ficar pronta, com a prévia, a legenda e os botões Pode publicar, Ajustar e Descartar.</p>' : '<p class="vazio">Nenhuma ideia aberta na pauta.</p>';
    document.getElementById('rod-' + r).innerHTML = h;
  }});
}}
function pintar(el) {{
  const r = R[colDe(el)][el.dataset.id] || {{}};
  el.dataset.estado = r.estado || '';
  el.querySelectorAll('.botoes button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.e === r.estado)));
  const ta = el.querySelector('textarea');
  if (document.activeElement !== ta) ta.value = vivo(el.dataset.id, r);
  const t = ultimoClaude(el.dataset.id);
  el.querySelector('.selo').hidden = !(t && r.estado === 'ajustar' && t > (r.em || 0));
}}
const todas = () => [...document.querySelectorAll('.op')];
const achar = (col, id) => todas().find(el => el.dataset.col === col && el.dataset.id === id);
function placar() {{
  const P = document.getElementById('placar');
  const aprovPauta = id => (R.respostas[id] || {{}}).estado === 'aprovado';
  P.innerHTML = D.formatos.map(([k, nome, min]) => {{
    const ps = D.pecas.filter(p => p.formato === k);
    const ap = ps.filter(p => rodadaDe(p) === 'pauta' ? aprovPauta(p.id) : p.situacao !== 'banco').length;
    if (!ps.length) return '';
    return min ? `<div class="casa ${{ap >= min ? 'cheia' : ''}}"><b>${{esc(nome)}}</b><span>${{ap}}/${{min}}</span><small>mínimo da semana</small></div>`
               : `<div class="casa"><b>${{esc(nome)}}</b><span>${{ap}}</span><small>extra${{ap === 1 ? '' : 's'}} aprovado${{ap === 1 ? '' : 's'}}</small></div>`;
  }}).join('');
  ['pauta', 'publicacao'].forEach(r => {{
    const els = todas().filter(el => el.dataset.r === r && el.querySelector('.botoes'));
    const feitas = els.filter(el => (R[colDe(el)][el.dataset.id] || {{}}).estado).length;
    document.getElementById('sub-' + r).textContent = (r === 'pauta' ? 'o que vai ser produzido' : 'a peça pronta, para publicar') + ` · ${{feitas}} de ${{els.length}}`;
    if (r === aba) document.getElementById('cont').textContent = `Rodada ${{D.rodada}} · ${{feitas}} de ${{els.length}} respondidas`;
  }});
}}
function aplicarFiltro() {{
  todas().forEach(el => {{
    const r = R[colDe(el)][el.dataset.id] || {{}};
    el.hidden = !(filtro === 'todas' || (filtro === 'abertas' ? !r.estado && !vivo(el.dataset.id, r).trim() : r.estado === filtro));
  }});
}}
function mostrarAba(r) {{
  aba = r;
  ['pauta', 'publicacao'].forEach(x => {{ document.getElementById('rod-' + x).hidden = x !== r; document.getElementById('aba-' + x).setAttribute('aria-selected', String(x === r)); }});
  placar();
}}
function avisar(el, t) {{ if (el) el.querySelector('.salvo').textContent = t; }}
function aviso(t) {{ const a = document.getElementById('aviso'); a.textContent = t; a.hidden = !t; }}
const hora = () => new Date().toLocaleTimeString('pt-BR', {{hour: '2-digit', minute: '2-digit'}});
function guardar() {{ try {{ localStorage.setItem(CHAVE, JSON.stringify(R)); return true; }} catch (x) {{ return false; }} }}
function salvar(el, parcial) {{
  const col = colDe(el), id = el.dataset.id;
  R[col][id] = Object.assign({{}}, R[col][id] || {{}}, parcial, {{em: Date.now(), falta: true}});
  const ok = guardar(); pintar(el); placar(); aplicarFiltro();
  if (db) return enviar(col, id);
  avisar(el, ok ? 'Guardado neste aparelho às ' + hora() + '. Ainda não chegou ao Claude.' : 'Não consegui guardar. Use "Copiar respostas" antes de sair.');
  ligar();
}}
function enviar(col, id) {{
  const k = col + '/' + id;
  filas[k] = (filas[k] || Promise.resolve()).then(() => {{
    const r = R[col][id]; if (!db || !r || !r.falta) return;
    const mandado = r.em;
    return db.doc(col + '/' + id).set({{estado: r.estado || '', comentario: r.comentario || '', em: r.em, rodada: D.rodada}})
      .then(() => {{ if (R[col][id] && R[col][id].em === mandado) {{ R[col][id].falta = false; guardar(); }} avisar(achar(col, id), 'Salvo às ' + hora()); }})
      .catch(() => {{ avisar(achar(col, id), 'Guardado neste aparelho, mas não chegou ao Claude.'); aviso('O salvamento online falhou. O que você escrever fica neste aparelho; use "Copiar respostas" se precisar.'); }});
  }});
}}
let ligando = false, tentou = 0;
async function ligar() {{
  if (db || ligando || Date.now() - tentou < 15000) return;
  ligando = true; tentou = Date.now();
  let achou = null;
  try {{
    achou = await new Promise(ok => {{ const t0 = Date.now(); (function olhar() {{ if (window.claude && typeof window.claude.use === 'function') return ok(window.claude.use('db')); if (Date.now() - t0 > 10000) return ok(null); setTimeout(olhar, 250); }})(); }});
  }} catch (x) {{ achou = null; }}
  ligando = false;
  if (!achou) {{ aviso('Sem salvamento online agora: o que você marcar fica neste aparelho. Use "Copiar respostas" e cole no chat.'); return; }}
  db = achou; aviso('');
  ['respostas', 'publicacao'].forEach(col => {{
    const timer = setTimeout(() => aviso('Ainda carregando as respostas salvas.'), 10000);
    db.collection(col).onSnapshot(snap => {{
      clearTimeout(timer); aviso('');
      snap.docs.forEach(d => {{
        const v = d.data(); const loc = R[col][d.id];
        if (!loc || (v.em || 0) > (loc.em || 0) || ((v.em || 0) === (loc.em || 0) && !loc.falta)) {{ R[col][d.id] = {{estado: v.estado || '', comentario: v.comentario || '', em: v.em || 0, falta: false}}; const el = achar(col, d.id); if (el) pintar(el); }}
      }});
      guardar();
      Object.keys(R[col]).forEach(id => {{ if (R[col][id].falta) enviar(col, id); }});
      placar(); aplicarFiltro();
    }}, () => {{ clearTimeout(timer); aviso('Não consegui ler as respostas salvas. O que você escrever fica neste aparelho.'); }});
  }});
}}
function textoRespostas() {{
  const linhas = [`Cardápio ${{D.codigo}}, rodada ${{D.rodada}}: minhas respostas`];
  ['pauta', 'publicacao'].forEach(r => {{
    const els = todas().filter(el => el.dataset.r === r);
    const bloco = [];
    els.forEach(el => {{
      const x = R[colDe(el)][el.dataset.id]; if (!x || (!x.estado && !(x.comentario || '').trim())) return;
      const nome = (BOTOES[r].find(b => b[0] === x.estado) || [0, 'Só comentário'])[1];
      bloco.push('', `[${{el.dataset.id}}] ${{el.querySelector('h3').textContent}}: ${{nome.toUpperCase()}}`);
      if (vivo(el.dataset.id, x).trim()) bloco.push(vivo(el.dataset.id, x).trim());
    }});
    if (bloco.length) linhas.push('', r === 'pauta' ? '== PAUTA ==' : '== PUBLICAÇÃO ==', ...bloco);
  }});
  return linhas.length > 1 ? linhas.join('\\n') : '';
}}
montar();
// Tela cheia da prévia
const LB = document.createElement('div'); LB.className = 'lb'; LB.hidden = true;
LB.setAttribute('role', 'dialog'); LB.setAttribute('aria-modal', 'true'); LB.setAttribute('aria-label', 'Prévia em tela cheia');
LB.innerHTML = '<button type="button" class="fechar" aria-label="Fechar">×</button><button type="button" class="ant" aria-label="Anterior">‹</button><img alt=""><button type="button" class="prox" aria-label="Próxima">›</button><div class="cont"></div>';
document.body.appendChild(LB);
let lbImgs = [], lbI = 0, lbX = null;
function lbMostrar() {{ const im = LB.querySelector('img'); im.src = lbImgs[lbI].src; im.alt = lbImgs[lbI].alt; LB.querySelector('.cont').textContent = (lbI + 1) + ' de ' + lbImgs.length; LB.querySelector('.ant').disabled = lbI === 0; LB.querySelector('.prox').disabled = lbI === lbImgs.length - 1; }}
function lbAbrir(img) {{ lbImgs = [...img.closest('.previa').querySelectorAll('img')]; lbI = lbImgs.indexOf(img); lbMostrar(); LB.hidden = false; document.body.style.overflow = 'hidden'; LB.querySelector('.prox').focus(); }}
function lbFechar() {{ LB.hidden = true; document.body.style.overflow = ''; }}
function lbIr(d) {{ const n = lbI + d; if (n < 0 || n >= lbImgs.length) return; lbI = n; lbMostrar(); }}
LB.addEventListener('click', ev => {{ if (ev.target.closest('.ant')) lbIr(-1); else if (ev.target.closest('.prox')) lbIr(1); else if (ev.target.closest('.fechar') || ev.target === LB) lbFechar(); }});
document.addEventListener('keydown', ev => {{ if (LB.hidden) return; if (ev.key === 'ArrowLeft') lbIr(-1); else if (ev.key === 'ArrowRight') lbIr(1); else if (ev.key === 'Escape') lbFechar(); }});
LB.addEventListener('pointerdown', ev => {{ lbX = ev.clientX; }});
LB.addEventListener('pointerup', ev => {{ if (lbX === null) return; const dx = ev.clientX - lbX; lbX = null; if (Math.abs(dx) > 50) lbIr(dx < 0 ? 1 : -1); }});
document.querySelector('main').addEventListener('click', ev => {{ const im = ev.target.closest('.previa img'); if (im) lbAbrir(im); }});
todas().forEach(pintar); mostrarAba(!D.pecas.some(p => p.situacao === 'opcao') ? 'publicacao' : 'pauta');
document.querySelectorAll('.abas button').forEach(b => b.addEventListener('click', () => mostrarAba(b.dataset.r)));
document.querySelector('main').addEventListener('click', ev => {{
  const b = ev.target.closest('.botoes button'); if (!b) return;
  const el = b.closest('.op'); const atual = (R[colDe(el)][el.dataset.id] || {{}}).estado;
  salvar(el, {{estado: atual === b.dataset.e ? '' : b.dataset.e}});
}});
document.querySelector('main').addEventListener('input', ev => {{
  if (ev.target.tagName !== 'TEXTAREA') return;
  const el = ev.target.closest('.op'); const v = ev.target.value; const k = el.dataset.col + el.dataset.id;
  avisar(el, 'Digitando…'); clearTimeout(esperas[k]);
  esperas[k] = setTimeout(() => salvar(el, {{comentario: v}}), 900);
}});
function salvarTela() {{
  todas().forEach(el => {{
    const ta = el.querySelector('textarea');
    if (ta.value !== vivo(el.dataset.id, R[colDe(el)][el.dataset.id])) {{ clearTimeout(esperas[el.dataset.col + el.dataset.id]); salvar(el, {{comentario: ta.value}}); }}
  }});
}}
window.addEventListener('pagehide', salvarTela);
document.addEventListener('visibilitychange', () => {{ if (document.visibilityState === 'hidden') salvarTela(); }});
document.querySelectorAll('.filtros button').forEach(b => b.addEventListener('click', () => {{
  filtro = b.dataset.f; document.querySelectorAll('.filtros button').forEach(x => x.setAttribute('aria-pressed', String(x === b))); aplicarFiltro();
}}));
document.getElementById('copiar').addEventListener('click', () => {{
  salvarTela();
  const t = textoRespostas(), cx = document.getElementById('copia'), ta = document.getElementById('copia-txt'), rot = document.getElementById('copia-rot');
  cx.hidden = false; ta.value = t || 'Você ainda não respondeu nenhuma peça.';
  if (!t) {{ rot.textContent = 'Nada para copiar.'; return; }}
  rot.textContent = 'Selecione o texto e copie, depois cole no chat.'; ta.focus(); ta.select();
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(() => {{ rot.textContent = 'Copiado. Agora é só colar no chat.'; }}, () => {{}});
}});
ligar();
}}
</script>
</body>
</html>
'''
saida.write_text(pagina, encoding="utf-8")
print(saida, len(pagina) // 1024, "KB,", sum(1 for p in pecas if p.get("situacao") == "opcao"), "na pauta,",
      sum(1 for p in pecas if p.get("situacao") == "produzido"), "na publicação")
