# Anatomia do carrossel e os encaixes com a produção e a publicação

> O arquivo `Carrossel_###_Nome.html` é a fonte única do carrossel: as oito lâminas desenhadas, a ficha (brief, nota, legenda e prompts de fundo) e o modo solo que o `laminas.py` usa para exportar cada lâmina. **Copiar o esqueleto de um carrossel recente, nunca inventar do zero.**

---

## 1. De onde copiar

- **Gabarito de pasta e de HTML:** `entregas/carrosseis/Carrossel_009_PerdaOuDesperdicio/` (layout "etiqueta de cozinha": fita crepe e carimbo, só tipografia e cor, sem foto). Dele saem as variáveis de cor, a `.s` de 1080 x 1350, o `.pg` X/X, o `.chip`, o `body.solo` e o script do `?s=`.
- **Layout de duas colunas:** `Carrossel_008_OCmvDaFichaContraOCmvDoMes` (layout "placar": a ficha contra o mês).
- **Com fotos do Gemini:** `Publicados/Carrossel_003_AsTresPerguntasDaSessao/` (`_fundo_02.jpg` a `_fundo_07.jpg` e `_foto_capa.jpg`, carregados pelo HTML pela variável `BASE`).
- Antes de escrever, abrir o gabarito e o carrossel com o layout mais parecido do que se pretende, ler os dois e só então trocar conteúdo e layout.

## 2. Pasta e nomes

| Arquivo | Nome | Quem usa |
|---|---|---|
| Pasta | `entregas/carrosseis/Carrossel_###_NomeEmCamelCase/` | tudo |
| HTML | `Carrossel_###_NomeEmCamelCase.html` | `laminas.py`, prévia no navegador |
| Lâminas | `Carrossel_###_NomeEmCamelCase_01.png` a `_08.png` (1080 x 1350) | Planner e post no YouTube (sobem nesta ordem) |
| Prévia | `_previa_###.jpg` (quatro lâminas por linha, metade do tamanho) | aprovação do Rodrigo |
| Legenda | `legenda.txt` (texto puro, parágrafos separados por linha em branco) | Planner |
| Fundos (se houver) | `Carrossel_###_NomeEmCamelCase_fundo_0N.jpg` | HTML |
| Foto da capa (se rosto) | `Carrossel_###_NomeEmCamelCase_foto_capa.jpg` (foto real) | HTML |
| Estado | `entregas/carrosseis/_estados/_peca_C###.json` (fora da pasta da peça, desde 23/11/2026) | `/peca` |
| Publicado | pasta inteira em `entregas/carrosseis/Publicados/` | histórico |

Arquivos que começam com `_` são trabalho e não sobem ao Planner. O acervo antigo em `entregas/conteudo-social/carrossel-{estilo}/` é histórico e não se mexe.

## 3. O HTML

**Cabeçalho.** `<title>Carrossel ### · Título</title>`; Google Fonts (Inter 500 a 900 e, se o layout pedir, uma fonte de caráter como a Permanent Marker do 009); `:root` com as cores da marca (`--esm #0B3B2E` esmeralda, `--ouro #C8A44D`, `--creme #F7F2E8`, `--terra #C0532E`); `body` cinza com as lâminas empilhadas e `body.solo` sem padding e sem fundo.

**Comentário do layout.** Logo depois do `body`, uma linha `/* layout {nome}: {o que ele é} */`. É esse nome que o `peca.py brief` lê para a rotação. Cada carrossel tem um layout próprio; o mesmo não volta antes de três carrosséis.

**A lâmina.** `<div class="s {esm|creme|terra}">` com 1080 x 1350, `overflow:hidden`, padding de 110 px em cima, 90 nas laterais e 120 embaixo. Dentro: `<div class="marca">@rodrigohaertel</div>` no canto superior esquerdo e `<div class="pg">N/8</div>` no canto superior direito de **todas** as lâminas, inclusive a capa (`.marca{position:absolute;top:52px;left:90px;font:800 30px Inter;letter-spacing:.5px;opacity:.8}`). A marca vai em toda lâmina porque quem reposta costuma levar uma lâmina solta, sem a legenda (regra de 05/11/2026, C009). A única contagem na lâmina é o `N/8`: nada de "ITEM 1 DE 4" ou outra numeração junto, porque duas contagens na mesma tela confundem. `.chip` (etiqueta espaçada) com "DONO DE RESTAURANTE" na capa e o rótulo da lâmina nas outras ("A REGRA", "POR QUE SEPARAR", "SALVA ESTE POST"); título `.h` ou `.h2`, texto `.t`, destaque `.o`; `.rodape` para fonte ou observação. Comentário `<!-- N · nome da lâmina -->` antes de cada uma.

**Com foto.** O bloco inferior sólido fica em **y 742** (55% da altura) em toda lâmina de conteúdo, idêntico em todas; a foto ocupa a parte de cima; o texto fica dentro do bloco (reduzir a fonte para caber, nunca mover a linha). A capa é a única full-bleed: foto inteira, texto integrado sobre leve gradiente, pouca palavra. Fotos pela variável `BASE` do script, com `_fundo_0N.jpg` por lâmina.

**De 6 a 8 lâminas, no molde do estilo (26/11/2026, `regras-da-linha.md`, seção 16).** 1 capa: uma frase de até 8 palavras (pensamento do dono ou posição do Rodrigo), no máximo uma linha de apoio, sem fonte, sem segundo bloco e sem "arraste"; pessoa na capa nos modelos de interagir e de te conhecer. 2 o segundo gancho (o Instagram pode reexibir o carrossel a partir dela). Do meio, uma ideia por lâmina, com a frase que puxa a próxima. Em jogo ou pergunta, a pergunta e a resposta ficam **no mesmo card**: separar a resposta na lâmina seguinte deixa a leitura confusa, e o carrossel tem que ser entendido por qualquer pessoa (C009). A última lâmina pede a conversa do modelo (uma palavra, A ou B, a experiência dele); "salva" só no modelo ferramenta. Conta em lâminas: um termo por lâmina, o resultado fecha exato na última lâmina da conta.

**Bloco `.ficha`** (novo a partir do C010), no topo do `body`, escondido no modo solo (`body.solo .ficha{display:none}`): o brief (dia, hora, formato, gancho, fonte, capa na grade), a nota com a tabela dos sete critérios de `REGUA-NOTA-CARROSSEIS.md` e o veredito, a legenda (a mesma do `legenda.txt`), os prompts de fundo numerados (quando houver foto) e as pendências. É a parte que o Rodrigo lê no navegador antes de descer para as lâminas.

**O script do solo** (fim do HTML, obrigatório, sem alteração):

```html
<script>
const n=new URLSearchParams(location.search).get('s');
if(n){document.body.classList.add('solo');document.querySelectorAll('.s').forEach((e,i)=>{if(i+1!=n)e.remove()})}
</script>
```

## 4. A legenda

Abre com o filtro (nem sempre o vocativo: pode ser a cena), desdobra a ideia em dois ou três parágrafos curtos (a história ou a conta, com os números das lâminas), repete o pedido de conversa do modelo (a palavra, o A ou B, "conta como é no seu"; "salva" com motivo só na ferramenta), fecha com o convite a seguir e o bordão ("Aqui é para dono de restaurante") e as hashtags. Até 2.200 caracteres. "Para" e "em um", sem travessão, sem exclamação. Fonte por extenso quando for notícia.

## 5. Conferências antes de mostrar

1. Capa com "DONO DE RESTAURANTE", até 8 palavras na frase, tensão no lugar do tema, e o teste do feed (a um quarto do tamanho, lê em um segundo).
2. Lâmina 2 como segundo gancho; uma ideia por lâmina; a última pede a conversa do modelo.
3. Conta recalculada; número exato e com separador em toda lâmina; o total fecha.
4. Travas de `regras-da-linha.md` em cada lâmina e na legenda.
5. Layout com nome no comentário do CSS, diferente dos três últimos; tom e estilo rotacionados.
6. X/X em todas as lâminas; fonte Inter carregada; nada cortado nas bordas (ver na prévia).
7. Fotos: sem texto, com gente trabalhando (desde 26/11/2026; a mesma família ou equipe em todas, ninguém olhando para a câmera), luz de dia, mesma luz em todas; o rosto do Rodrigo só com foto real.
8. Nota com o "por quê" em cada linha.
9. No carrossel de aprender (quinta e sábado), a lição é uma ação que um dono sem ficha técnica cumpre hoje: o que pegar, o que fazer e quanto (`regras-da-linha.md`, seção 16).

## 6. Produção das lâminas

`py -3 .claude/skills/peca/scripts/laminas.py "caminho/da/pasta"`: acha o HTML, conta as `.s`, abre cada `?s=N` no Chrome (ou Edge) sem janela em 1080 x 1350 e grava os PNG com o prefixo do HTML; depois monta `_previa_###.jpg`. Opções: `--so 1,3` exporta só algumas; `--espera 4000` dá mais tempo para a fonte carregar; `--saida pasta` grava em outro lugar (teste). Ele imprime o tamanho de cada PNG e avisa se algum não saiu em 1080 x 1350.

## 7. Planner (publicação pelo Chrome, sem o Rodrigo escolher arquivo)

Atalhos prontos, com trava de data, hora, legenda e número de fotos, para o Planner, a troca de data e o YouTube: `atalhos-planner-youtube.js`, nesta pasta (22/12/2026).

Validado em 30/10/2026 com o Carrossel_005.

1. `https://business.facebook.com/latest/content_calendar`. Fechar aviso de novidade em "Done" ou "Concluído" se cobrir o menu.
2. **Criar post**. Conferir "Postar em": Rodrigo Haertel (Facebook) e rodrigohaertel (Instagram).
3. **Preparar o campo de arquivo** com `javascript_tool`, antes de clicar: sobrescrever `HTMLInputElement.prototype.click` e `showPicker` para que, quando o input for `type=file`, ele receba um `aria-label` (ex.: "upload-laminas"), fique no DOM e não abra a janela do Windows.
4. Clicar em **Adicionar foto/vídeo** por JavaScript. Achar o input com `find` ("upload-laminas") e usar `file_upload` com as lâminas em ordem, até 10 MB por chamada (dividir em duas chamadas se passar). Soltar arquivo por evento de arrastar **não** funciona.
5. Conferir na prévia que as oito entraram, na ordem. Lâmina fora de ordem: remover e subir de novo.
6. Clicar no campo **Texto** e **colar** a legenda de `legenda.txt` por evento de colar no `[contenteditable=true]` (`DataTransfer` com `text/plain` e `ClipboardEvent('paste')`, parágrafos separados por `\n\n`). Não digitar com `type` (C016, 18/11/2026): a sugestão de hashtag fica aberta depois do último `#` e, no clique seguinte, joga a hashtag no meio do texto ("janeiro de#fichat"); o `type` longo também duplicou a legenda. Depois de colar, **fechar a sugestão de hashtag**: pôr o cursor no começo do texto por `getSelection` e conferir que não há `[role=listbox]`. Conferir com `javascript_tool` o tamanho (com `\n{2,}` trocado por `\n\n`, igual ao arquivo sem a quebra final), o começo e o final, e de novo antes de programar. Não apertar Escape.
7. Ligar **Definir data e hora**. Data pelo calendário de cada canal; hora nos spinbuttons "horas" e "minutos" dos dois canais (16 e 00). Se o clique não pegar o spinbutton dos minutos, dar `focus()` nele por JavaScript e digitar "00". Em inglês, três campos por canal e PM. Conferir com `zoom` e pelo `aria-valuenow`.
8. "Compartilhar em: Story do Facebook" fica ligado (padrão mantido pelo Rodrigo).
9. Botão azul **Programar**. Fechar o aviso de turbinar em **Talvez mais tarde**. Nunca "Compartilhar agora".
10. Confirmar os dois cards no calendário. Não clicar em espaço vazio do calendário (abre post novo).

Não conferir depois do horário se o post saiu (decisão do Rodrigo em 04/12/2026, C025): a peça fecha logo depois de programada, com os dois cards confirmados no calendário.

### 7.1 Trocar uma lâmina de um carrossel já programado (validado em 06/11/2026, C010)

O Planner cria **dois posts** (Facebook e Instagram): a troca é feita nos dois, um de cada vez. Para cada um:

1. No calendário, abrir o card do dia, clicar em **Ações** (os três pontos do "Detalhes do post") e escolher **Editar post** **pela referência do `find`**, nunca pela coordenada: o item de baixo do menu é "Duplicar post", e um clique fora de lugar abre um rascunho novo com botão "Publicar" (se acontecer, Cancelar e "Descartar alterações", que só joga fora o rascunho).
2. Instalar o truque do campo de arquivo (seção 7, passo 3) **antes** de clicar em "Adicionar foto/vídeo"; ele vale só até a próxima navegação.
3. Na lista de mídia: **Remover foto** da lâmina a trocar (a última, para a ordem não mudar) e **Adicionar foto/vídeo**; achar o input `upload-lamina` mais recente com `find` e enviar o PNG com `file_upload`. Conferir 8 linhas e a miniatura da última.
4. No post do Facebook, a edição **desliga "Compartilhar no story do Facebook"**: religar clicando no interruptor por JavaScript (o clique da extensão não pega), escolher **"Compartilhar este story"** (nunca "Sempre compartilhar", que muda a configuração dos próximos posts) e Confirm. Conferir `aria-checked` igual a `true`.
5. Clicar em **Programar**. Aparece "Programando seu post" e, logo depois, o diálogo **"Sair da página?"**. Clicar em **"Continuar editando"**: o salvamento termina no servidor mesmo com a tela presa em "Programando seu post". **Nunca "Descartar alterações"** nesse momento: no C010 isso cancelou a troca no Instagram e foi preciso refazer.
6. Conferir **em outra aba**: calendário, card, Ações, Editar post (pelo `find`), **Editar fotos** da última lâmina, selecionar a oitava na faixa de baixo e ampliar o texto. Sair com Cancelar (sem mudanças, não há o que descartar).
7. A aba que ficou em "Programando seu post" pode ser fechada; o Chrome pode pedir confirmação para sair, e aí o Rodrigo fecha à mão.

Lâmina só trocada no HTML e no PNG não muda nada no Planner: o post programado guarda a cópia enviada.

## 8. YouTube (post de imagens na aba Posts, pelo Chrome)

Decisão do Rodrigo em 04/12/2026: todo carrossel sai também no YouTube, como post de imagens, no mesmo dia e hora do Instagram. Validado no mesmo dia com o C025 e o C026. A API do YouTube não cria post, então é pelo Claude in Chrome, depois do Planner.

1. Abrir `https://www.youtube.com/@RodrigoHaertel/posts`. Conferir a conta pelo menu do avatar: Rodrigo Haertel, @RodrigoHaertel (canal de 3,88 mil inscritos em 04/12/2026).
2. **Preparar o campo de arquivo** com `javascript_tool` antes de clicar, com o mesmo truque do Planner (seção 7, passo 3): sobrescrever `HTMLInputElement.prototype.click` e `showPicker` para o input `type=file` não abrir a janela do Windows. Vale até a próxima navegação, e continua valendo entre um post e outro na mesma aba.
3. No campo "Poste uma atualização para seus fãs", clicar em **Imagem**. Aparece "Arraste até 10 imagens/GIFs". O input certo é o `ytd-commentbox input[type=file]` com `multiple`: dar a ele um `aria-label` (ex.: "upload-yt") e `display:block` por JavaScript, achar com `find` e enviar as lâminas em ordem com `file_upload` (até 10 MB por chamada). O YouTube aceita proporção de 2:5 a 5:2, então a lâmina de 1080 x 1350 entra inteira.
4. Conferir a ordem na faixa de miniaturas da esquerda (a última miniatura é a última lâmina). A prévia do feed corta a capa em quadrado; a lâmina abre inteira quando a pessoa toca no post. Não mexer em "Editar visualização" sem pedido do Rodrigo.
5. **Legenda:** sem digitar com `type`; pôr o texto no `ytd-commentbox #contenteditable-root` com `focus()` e `document.execCommand('insertText', false, texto)`, parágrafos separados por `\n\n`. Conferir o começo e o fim pelo `innerText` (cada linha vazia vira um `<div><br></div>`, e o `innerText` mostra linhas vazias a mais: é só a leitura, o post sai com uma linha entre os parágrafos). Texto de `legenda.txt`, com uma troca só: "me segue" vira "se inscreve no canal". Hashtags ficam.
6. Botão **Postar** → a seta ao lado → **Programar post**. Data pelo calendário (vem com o dia seguinte marcado) e hora na lista ("4:00 PM" pela referência do `find`, com `scroll_to` antes do clique). Fuso "(GMT-0300) Hora local". Conferir com `zoom` antes.
7. **Programar**. Aparece "seu post foi programado como Rodrigo Haertel". Para o segundo carrossel, repetir do passo 3 na mesma aba.
8. Conferir na aba **PROGRAMADO**: "Programado para {dia}, 16:00 (horário local)", a legenda e o número de imagens (contar `img` dentro do post por `javascript_tool`). Fechar a aba.

Reversível até o horário: na aba Programado, os três pontos do post permitem editar ou excluir.
