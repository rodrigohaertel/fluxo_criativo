# Capas: os cinco layouts e a headline pelo VTSD

## Padrão desde 04/12/2026 (R046): recorte e CoDesign

O Rodrigo reprovou as capas de cor chapada do `capas.py` ("amadoras") e aprovou a capa feita no plugin **CoDesign** (IMG.LY, instalado em 04/12, grátis, sem conta) com ele **recortado**. O `capas.py` continua existindo, mas deixou de ser o padrão. O caminho agora:

1. **Foto da pose escolhida**, na cor do vídeo: `folhas.py "{pasta}" capa --t {segundo} --cor {cor} --salvar` (grava `Edicao/R0XX_foto_capa.jpg`).
2. **Recorte local** com o rembg já instalado (modelo `isnet-general-use` em `~/.rembg/models`, nada a baixar): `remove(im, session=new_session("isnet-general-use"), alpha_matting=True)`, gravado em `Edicao/R0XX_foto_capa_recorte.png`.
3. **No CoDesign:** `import({ title })`, `asset_add` da foto e do recorte e uma página de 1080 x 1920 por versão. As camadas, de trás para a frente: foto desfocada ou fundo de cor, o texto que vai **atrás** da pessoa, o recorte com sombra e o texto da frente. Passar pelo `judge` e exportar em PNG com `outPath` para `Edicao/_CAPA7_{n}_R0XX.png`; a escolhida vai para a raiz como `CAPA_R0XX_Nome.png`.
4. **Três versões criativas da headline escolhida**, cada uma com um desenho diferente:
   - texto gigante atrás da cabeça, que é o aprovado no R046;
   - tela dividida da antítese (dois fundos e a pessoa no meio);
   - papel rasgado, com a primeira metade da frase no papel e a segunda por baixo.
5. **Variar o feed:** a capa nova não repete o desenho da anterior.

As regras da régua abaixo continuam: tag em cima dentro da zona segura, o rosto nunca atrás do texto (o texto pode ficar atrás do rosto), headline pelo VTSD e nunca rosa.

Pedido do Rodrigo de 04/12/2026 (R046): "as capas estão ficando todas iguais". Desde então, toda peça recebe **5 capas em 5 layouts diferentes** na rodada 1, geradas pelo `scripts/capas.py` a partir de um `_capas5_R0XX.json` em `Edicao/`. A pesquisa por trás está resumida abaixo.

## Recorte da grade: texto só entre y 280 e 1640 (R047, 08/12/2026)

A grade do perfil mostra a capa 9:16 recortada em 3:4, do y 240 ao 1680. No R047 a última linha da headline ficou numa faixa em y 1690 e sumiu do feed ("HOJE FAÇO 45 ANOS. O ERRO"). Todo texto da capa (tag, headline, selo, faixa) fica entre y 280 e 1640; fora disso, só foto. Antes de mostrar qualquer capa ao Rodrigo, gerar a folha de conferência e mandar junto:

`{PY} {SKILL}/scripts/grade.py "{edicao}/_GRADE_R0XX.jpg" CAPA1.png [CAPA2.png ...]`

Ela mostra a capa inteira com o corte marcado e, ao lado, o recorte exatamente como o feed mostra. Headline que não cabe acima da cabeça encurta ou vai para trás da cabeça, nunca para a faixa de baixo.

## Os cinco layouts (`capas.py`)

| Layout | O que é | Tipo na grade | Quando rende mais |
|---|---|---|---|
| `bomba` | rosto em close embaixo (de y 760 a 1635) e uma ou duas palavras gigantes em cima, na faixa creme (até 210 px) | rosto | gancho com número ou palavra que dói; o padrão mais comum nas thumbnails que estouram é rosto em um terço do quadro + gancho curto (vidIQ, 2026) |
| `numero` | o número ocupa a tela (até 400 px, terracota), rótulo de uma linha com a unidade, rosto num selo redondo | número | Reel com um número central, que é o mesmo da fala; um ponto focal só |
| `antes_depois` | tela dividida em y 960: em cima o antes (pode vir riscado), embaixo o depois | número | troca de preço, mês contra mês, ilusão contra realidade |
| `faixas` | a foto inteira, com a headline em faixas escuras arredondadas e uma em terracota; a foto desce para o rosto ficar abaixo das faixas | rosto | frase literal da fala; parece conteúdo nativo do feed |
| `versus` | duas colunas (verde e terracota) com as duas opções e um "OU" no meio; o rosto embaixo | rosto | Dilema da Mandala, escolha entre dois caminhos |

Ainda não automáticos (para quando houver tempo de gerar a imagem no Gemini pelo Chrome): **objeto-herói** (comanda, nota ou maquininha grande, com círculo e seta à mão marcando o número) e **cena do restaurante com o Rodrigo recortado**. E o **print de prova** (manchete real como cartão inclinado, com marca-texto), só quando a peça tem print de notícia; nunca conversa ou documento inventado.

## A headline de cada capa (VTSD)

- Sai das **Urgências Ocultas** e dos **Decorados** do resumo do produto; o número mostra a consequência no lucro ou no caixa (o Decorado), não só a técnica.
- **Afirma, nunca pergunta** (Mandala: "premissas não óbvias, nunca perguntas"). Sem travessão, sem exclamação, sem emoji, sem "mesmo que", sem "não é X, é Y", sem nome de produto ou método.
- **Curiosa, não rótulo**: avisa ou ensina, com um inimigo concreto e algo específico (número, mês, cena).
- Até 5 palavras por linha; "13" nunca sozinho; sigla sem explicação reprova ("CMV" sozinho).
- O número da capa é **o mesmo da fala**; número de exemplo continua sendo o da fala.
- Elementos literários que funcionam na capa: Antítese (o `versus` e o `antes_depois`), Aforismo, Hipérbole com número real.
- Cada uma das 5 capas tem uma headline **diferente**, de um tipo de lead diferente quando der (Inadequação, Identificação com o Problema, Plug & Play, Promessa Boa Demais).
- As cinco passam pela `revisora` antes de ir para a folha, sem dizer que passaram.

## Regras da régua que continuam

- Tag "DONO DE RESTAURANTE" em y 330 ("DONO E DONA" no Reel da dona).
- Grade: cada linha de três tem pelo menos uma capa de rosto e uma de número; duas iguais nunca lado a lado. O tipo do layout está na tabela acima.
- Base clara por padrão; o fundo não repete o da capa anterior; nunca rosa; nunca penumbra.
- Só foto real, um quadro do fim do próprio vídeo, na mesma cor do vídeo; o rosto nunca fica atrás do texto.
- Contraste do texto de pelo menos 4,5:1; reduzida a um quarto, a capa se lê em um segundo.

## Ressalva

Os estudos são de thumbnail do YouTube e medem correlação. A 1of10 (300 mil vídeos) achou rosto e "sem rosto" empatados no geral, com variação por nicho. Por isso os layouts `numero` e `antes_depois` entram sempre: a leitura do resultado (custo por seguidor) diz qual rende mais no Rodrigo.

## Fontes

- vidIQ, estudo de thumbnails: https://vidiq.com/research/youtube-thumbnail-study/
- 1of10 via Search Engine Journal: https://www.searchenginejournal.com/do-faces-help-youtube-thumbnails-heres-what-the-data-says/563944/
- Kapwing, emoções nas thumbnails: https://kapwing.com/resources/the-youtube-thumbnail-faces-that-attract-the-most-views
- Satori (HTML para imagem em lote): https://github.com/vercel/satori
- html2image (Python + Chrome sem janela): https://github.com/vgalin/html2image
- Gerador de thumbnail por modelo HTML (brasileiro): https://github.com/rocketseat-content/youtube-serverless-thumb-generator
- Prompts de thumbnail para o Gemini: https://github.com/oguzdelioglu/thumbnailgenerator
