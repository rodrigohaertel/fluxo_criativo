# Motions novos: o catálogo para a edição parar de ficar igual

Pesquisa de 04/12/2026 (R046), pedida pelo Rodrigo: "as montagens ficam muito iguais". O caminho escolhido é **continuar no Pillow e no FFmpeg** que o editor já usa: todo efeito sai como sequência de PNG transparente, ancorada numa palavra da fala, e entra pelo `overlay` atual (desviando do rosto pela caixa `_rosto`). Remotion fica como opção futura para modelos em React (camada transparente em ProRes 4444 ou WebM), se um efeito pedir.

Os números de retenção vêm quase todos do TikTok e do Meta, sem metodologia publicada: cada efeito é hipótese e se lê no resultado do Reel (custo por seguidor, retenção).

## Os efeitos, do maior para o menor impacto esperado

| # | Família | O que é | Gatilho no roteiro | Como fazer | Estado |
|---|---|---|---|---|---|
| 1 | `punch` | salto seco de zoom (1,0 para 1,12) no corte, alternando | cada corte de pausa e começo de argumento | degrau na `expr_zoom` nos tempos de corte | pronto (R046, teste) |
| 2 | `som` | efeito sonoro: whoosh na entrada do cartão, pop no número, caixa registradora no resultado | as âncoras dos cartões | `adelay` + `amix` a cerca de -18 dB antes do limitador; sons da Pixabay (uso comercial sem crédito) em `assets/sons/` | a construir |
| 3 | `atras` | palavra gigante na parede, recortada pela silhueta (o Rodrigo fica na frente do texto) | título dos 3 s ou a palavra da tese | máscara de pessoa do MediaPipe Selfie Segmentation (Apache 2.0, processador) ou rembg (MIT) + `alphamerge` | a construir |
| 4 | `impacto` | uma palavra grande entra com escala, leve rotação e tremida de 6 a 10 quadros | o número ou a palavra que dói ("ZERO", "PREJUÍZO") | `quadros_impacto` no Pillow; tremida por seno no zoompan | pronto (R046, teste) |
| 5 | `traco` | seta ou círculo desenhado à mão, que se desenha até o alvo | "olha esse número", "essa nota aqui" | portar o algoritmo do rough.js (MIT) para o Pillow, revelando a linha aos poucos | pronto (R046, teste; círculo, sublinhado e seta) |
| 6 | `capitulos` | barra segmentada que avança ("ERRO 1 DE 3"), em y de cerca de 285 | roteiro de lista ou de passos | `drawbox` com largura em função de `t` + rótulo em PNG | pronto (R046, teste) |
| 7 | `emoji` | emoji animado ao lado da cabeça (💸 🔥 😬) | emoção forte na fala | Noto Animated Emoji (Lottie, CC BY 4.0, exige crédito) para PNG pelo `rlottie-python` | a construir |
| 8 | `broll` | corte de 1 a 2 s com foto ou vídeo do assunto | substantivo concreto ("a maquininha", "o fornecedor") | foto do celular do Rodrigo primeiro (regra de não inventar caso), Pexels depois; `overlay` com `xfade` | a construir |
| 9 | `transicao` | zoom com desfoque, deslizar, pixelizar entre blocos | mudança de bloco do roteiro | `xfade` do FFmpeg (dezenas de transições prontas) | a construir |
| 10 | `pulso` | a palavra-chave da legenda pulsa (100 para 125%) e troca de cor | as `palavras_chave` | tag `\t(\fscx\fscy)` no ASS do `legenda_estilos.py` | pronto (R046, teste) |

Já existem (famílias antigas): `zoom` (suave nas viradas), `titulo`, `cartao` (tela dividida), `numero`, `troca`, `conta`, `destaque`, `grade`, `regua`.

## Como declarar as famílias prontas (`_edicao_R0XX.json`)

Construídas em 04/12/2026 para o R046. Sem o campo no JSON, o vídeo sai como antes. Todas respeitam o rosto (a caixa vem de `rosto` e `rosto_tam`, já com o maior zoom, punch incluído) e a área útil da Meta (y de 285 a 1635).

- **`punch`** (no `editar_reel.py`): `"punch": {"zoom": 1.10, "cortes": true, "frases": ["Só que dezembro", "Essa semana"]}` (ou `"punch": true`). Degrau seco de zoom em cada corte depois do título e no começo de cada frase listada, alternando: entra num, sai no seguinte. Degraus a menos de 0,8 s um do outro viram um só. Soma com o zoom suave (1,06 × 1,10); na tela dividida o zoom continua em 1.
- **`pulso`** (no `legenda_estilos.py`): `"pulso": {"cor": "amarelo", "escala": 125}` (ou `true`). As `palavras_chave`, no instante em que são ditas, crescem até 125% em 90 ms, assentam em 112% e ficam na cor do pulso. Usar cor diferente da `cor_legenda`. Não vale nos estilos desenhados (`caixa` e `marca`) nem no `palavra`.
- **`impacto`** (em `contadores`, `animacoes3.py`): `{"tipo": "impacto", "palavra": "40 mil reais", "dura": 2.2, "texto": "R$ 40 mil", "estilo": "tarja" | "contorno", "cor": "amarelo", "y": 1310, "ang": -3}`. Entra com escala 1,9 → 1, gira até o ângulo, treme 8 quadros e assenta. Se cruzar a cabeça, sobe para cima dela (ou desce, se o `y` está abaixo) e encolhe para caber. Com o rosto no centro, o lugar livre é o peito (y 1210 a 1420), entre o queixo e a legenda. Entra e sai sem transparência (sai encolhendo): branco meio apagado sobre camisa vermelha vira rosa. O tamanho da entrada para no limite da cabeça.
- **`traco`** (em `contadores`): `{"tipo": "traco", "palavra": "janeiro", "dura": 0.8, "desenha": 0.3, "forma": "circulo" | "sublinhado" | "seta", "alvo": "legenda" | "palavra" | [x0, y0, x1, y1], "de": [x, y], "cor": "amarelo"}`. `alvo: "legenda"` usa a caixa do bloco de legenda na tela quando o traço começa; `"palavra"`, só a palavra da âncora. A duração não pode passar do bloco de legenda (no R046 o bloco de "JANEIRO" ficou 0,66 s na tela).
- **`capitulos`** (em `contadores`): `{"tipo": "capitulos", "palavra": "Essa semana", "dura": 2.4, "parte": 3, "total": 3, "rotulo": "A tarefa", "y": 300}`. Pílula escura "3 DE 3: A TAREFA" e a barra de segmentos; o segmento da parte enche em 0,6 s. Fica acima da cabeça (y 300 a 406 no R046).

## Cardápio de motions (23/12/2026, R061)

Mais 16 efeitos, no jeito dos blocos prontos da HyperFrames (o catálogo dela tem 452), em `scripts/cardapio_motions.py`: `placa`, `comanda`, `painel`, `riscado`, `mao`, `roda`, `ponteiro`, `balanca`, `etiquetas`, `conversa`, `rasgado`, `foto`, `holofote`, `neve`, `filmagem` e `seguir`. Os vídeos de 4 s e a decisão do Rodrigo sobre cada um ficam em `meus-produtos/_cardapio-motions/` (`cardapio.json`). Os textos mudam pelo campo `p` de cada um. Para usar num vídeo, basta um item em `contadores` (estreou no R061): `{"tipo": "cardapio", "motion": "placa", "palavra": "seu restaurante está", "fim": "parou,", "p": {"vira": 0.8}}`. A render grava todos numa gravação só. `p.sobe` sobe a peça em pixels, e `p.vira` é o segundo em que a placa vira. Texto escrito por um motion não se repete na legenda: `legenda_oculta` tira o bloco que começa naquela frase, e `legenda_base_muda` (`[{"de": "frase", "y": 1625}]`) desce a legenda quando a peça ocupa o peito. Os da lista `DIVIDIDA` pedem a tela dividida.

## Regra para não repetir

- Gravar no `_edicao_R0XX.json` a família de cada efeito usado.
- Cada vídeo usa **pelo menos 2 famílias que não apareceram nos 3 anteriores**.
- Nenhuma família se repete duas vezes seguidas no mesmo vídeo (regra que o A52 já criou para os gráficos).
- Continuam valendo: motion nunca em cima do rosto, tudo dentro da área útil da Meta e mockup antes de renderizar.

## Repositórios de referência

- Remotion: https://github.com/remotion-dev/remotion (camada transparente; grátis para pessoa física e empresa de até 3 pessoas)
- Template TikTok do Remotion: https://github.com/remotion-dev/template-tiktok
- Motion Canvas: https://github.com/motion-canvas/motion-canvas (MIT)
- Revideo: https://github.com/redotvideo/revideo (MIT)
- Manim: https://github.com/ManimCommunity/manim (MIT)
- gl-transitions: https://github.com/gl-transitions/gl-transitions (MIT; exige FFmpeg com OpenGL, preferir o `xfade`)
- Xfade do FFmpeg: https://trac.ffmpeg.org/wiki/Xfade
- rlottie-python: https://pypi.org/project/rlottie-python
- Noto Animated Emoji: https://googlefonts.github.io/noto-emoji-animation/ (CC BY 4.0)
- Legendas estilo Hormozi em ASS: https://github.com/nicolaigaina/ai-video-captions (MIT)
- rough.js: https://github.com/rough-stuff/rough (MIT)
- MediaPipe: https://github.com/google-ai-edge/mediapipe (Apache 2.0)
- rembg: https://github.com/danielgatis/rembg (MIT)
- Efeitos sonoros: https://pixabay.com/sound-effects/
