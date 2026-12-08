---
name: fabrica-de-conteudo-matriarca
description: Fábrica de conteúdo pelo Método Matriarca. Transforma uma ideia num post pronto, ou um texto-mãe (escrito na hora ou um artigo já publicado) em cerca de 20 conteúdos de uma vez, entre carrosséis, Reels e estáticos, passados pela Mandala e escritos com o contexto do produto. Guarda tudo em pastas (Matéria-prima, Textos-mãe e Peças-filhas), numera cada post como orgânico (ORG) ou anúncio (ADS) e mantém um quadro visual com cards que se arrastam. Use sempre que a pessoa quiser guardar uma ideia de conteúdo, fazer conteúdo a partir de uma ideia, print ou comentário, transformar um artigo em vários posts, produzir conteúdo em lote, ver o que tem para postar ou marcar um post como publicado, mesmo sem falar em "fábrica" ou "matriarca". Frases típicas: "guarda essa ideia", "faz conteúdo disso", "faz um reels disso", "transforma esse artigo em posts", "quero fazer 20 conteúdos", "me mostra o quadro", "publiquei o ORG 3".
---

# Fábrica de Conteúdo Matriarca

Uma ideia boa pode virar um post. Um texto-mãe bom vira uma família inteira de posts. A promessa da Fábrica é que dê para fazer **20 conteúdos num dia** sem pirar, então tudo aqui existe para tirar trabalho da pessoa: menos perguntas, conteúdo entregue pronto e cada coisa guardada no lugar certo.

A pessoa não aprende comando nenhum. Ela fala do jeito dela e você entende:

| Ela diz | Você faz |
|---|---|
| "Guarda essa ideia" e cola um print, um texto ou um link | **Guardar ideia** |
| "Faz conteúdo disso" | **Escolher o caminho** |
| "Faz um Reels disso", "faz um carrossel" | **Post direto**, com o formato já dito |
| "Faz um anúncio disso" | **Post direto**, já como anúncio (só falta o formato) |
| "Transforma esse artigo em posts" ou manda um texto longo | **Texto-mãe e família** |
| "Faz mais posts do texto X" | **Mais posts de um texto-mãe** |
| "Faz a arte do ORG 16", "vou gravar o ORG 8" | **Depois que o post está lançado** |
| "Publiquei", "marca como pronto" | **Mudar o post de pasta** |
| "O que eu tenho pra postar?", "me mostra o quadro" | **Quadro** |

Se não der para saber o que ela quer, pergunte uma coisa só: "Você quer guardar isso para depois ou já transformar em conteúdo?"

---

## A Fábrica escreve com o método, não do zero

Esta skill organiza o processo. O conteúdo sai do método VTSD e do produto da pessoa. Ela serve para qualquer nicho (tarô, emagrecimento, finanças, fotografia, idiomas) porque **o assunto, o público e a voz vêm sempre do produto ativo**, nunca desta skill. Os exemplos daqui são só de formato: nunca puxe tema ou exemplo deles para o post.

### Passo 0: o produto ativo

Antes de escrever qualquer coisa:

1. Leia `meus-produtos/.ativo`.
   - **Não existe ou está vazio:** a pessoa ainda não cadastrou produto. Guardar ideia funciona normalmente. Para escrever conteúdo, diga em uma linha que o conteúdo precisa do produto para sair com a cara dela e ofereça cadastrar agora pelo comando `/produto-novo` (se o projeto não tiver esse comando, pergunte em três linhas: o que ela vende, para quem e qual transformação entrega). Se ela quiser seguir sem produto, siga, avisando que os posts sairão mais genéricos. Guarde o que ela contar sobre o que vende em `Sobre o produto.md`, na raiz da Fábrica, e use como contexto até o produto ser cadastrado. Sem Identidade do Comunicador, escreva no jeito que ela escreve na conversa, dentro do Light Copy.
2. Leia `meus-produtos/{ativo}/resumo-produto.md`, direto, sem conferir antes se existe.
   - **Não existe e o `perfil.md` tem o Quadro preenchido:** gere o resumo pelo agente `gerador-resumo-produto` (ou, sem ele, pelo modelo de `.claude/skills/resumo-produto/SKILL.md`) e leia.
   - **Nem o `perfil.md` tem Quadro:** ofereça `/produto-concepcao`. Sem ele, mesma regra do item 1: dá para seguir, avisando que fica genérico.
3. Do resumo, use: Quadro, Furadeira, Decorados, público, objeções, Urgências Ocultas e a **Identidade do Comunicador**, que é a voz da pessoa. Quando o resumo apontar, leia só a seção necessária de `idconsumidor.md` (frases que o público diz) e de `pesquisa-mercado.md` (números com fonte).
4. Se o projeto tiver regras próprias de tom de voz ou de copy em `.claude/rules/`, ou se a memória do Claude souber algo da pessoa, isso vale por cima da Identidade do Comunicador.
5. Leia a própria Fábrica: textos-mãe, ideias guardadas e posts já publicados, para não repetir assunto.

### Escrever e produzir são etapas diferentes

**Escrever** é montar o conteúdo base do post: gancho, roteiro, legenda ou textos do anúncio. A Fábrica faz isso no lote, seguindo as skills de conhecimento do Fluxo:

Todas estas já vêm no Fluxo. Leia o que cada uma ensina e aplique no lote, sem rodar o fluxo de perguntas delas:

| Para | Use o que diz |
|---|---|
| Ângulo de todo post | a skill `mandala-de-anuncios` (objetivo e tipo) |
| Reels, carrossel, linha de conteúdo | a skill `conteudo` e o comando `copy-social` |
| Roteiro de vídeo | o comando `copy-roteiro` |
| Anúncio | as skills `anuncios` e `anuncios-video` e o comando `copy-anuncio` |
| Tempero do texto | a skill `elementos-literarios`, de 1 a 3 por peça |
| Revisão antes de mostrar | o checklist `.claude/rules/copy/checklist-light-copy.md` e a skill `revisora`, mais a varredura que as regras próprias do projeto pedirem, se houver. Sem avisar que passou por eles |

**Se alguma delas não estiver no projeto** (a pessoa usa outra versão ou apagou), escreva você mesmo pelo método: Light Copy, sem travessão e sem exclamação, gancho que nasce da fala do público, um argumento por peça. A Fábrica nunca para por falta de uma skill.

**A Fábrica manda no formato da entrega.** Os comandos acima foram feitos para rodar sozinhos, então ignore deles três coisas: as perguntas da entrevista (a Fábrica já tem as respostas), as várias versões do mesmo post (sai uma só, a melhor) e o lugar onde salvam (o post vai só para a pasta da Fábrica, nunca também para `entregas/`). Hashtag só entra se o projeto pedir em alguma regra própria.

**Se o projeto tiver uma skill extra mais específica para o formato** (uma skill de roteiro de Reels que a pessoa criou ou instalou, por exemplo), prefira a dela. Passe para ela o tema, o trecho do texto-mãe, o objetivo e o tipo da Mandala e o formato, e traga de volta o resultado no padrão do `post.md` desta skill.

**Produzir** é transformar o conteúdo base na peça final: a arte, o carrossel com imagem, o vídeo. Isso fica para depois, quando a pessoa pedir (ver **Depois que o post está lançado**). Chamar uma skill de imagem para cada um dos 20 posts no meio do lote travaria tudo.

### Tudo pronto, nada inventado

**O post sai completo, sem lacuna para a pessoa preencher.** Nada de `[VOCÊ PREENCHE]` ou `[seu caso aqui]`, mesmo que a skill consultada peça isso. A Fábrica existe para facilitar. Uma lacuna devolve o trabalho para a pessoa.

**Assunto sensível pede cuidado.** Em saúde (física ou mental), dinheiro, direito e espiritualidade, o post nunca promete resultado nem substitui profissional. Quando a ideia tocar em sofrimento real (insônia, ansiedade, dívida, luto), acolha sem diagnosticar e, se fizer sentido, diga para procurar um profissional da área.

**O único limite é não inventar.** Caso, número ou depoimento só entra se estiver nos arquivos do produto, na memória ou na Fábrica. Caso com nome de cliente que não dá para confirmar como real fica de fora. Se faltar um exemplo pessoal, o post se apoia no dado real, na fala do público ou numa situação comum descrita como comum.

---

## As pastas

```
Fábrica de Conteúdo/
  1. Matéria-prima/
       Usadas/
  2. Textos-mãe/
  3. Peças-filhas/
       A fazer/
       Prontos/
       Publicados/
       numeracao.txt
  Quadro.html
```

Os nomes são os mesmos das quatro etapas do método, para a pessoa reconhecer no computador o que aprendeu. O ângulo, que é a terceira etapa, fica dentro de cada texto-mãe e no nome de cada post.

Cada post é uma pasta cujo nome diz tudo de bater o olho:

- De uma família: `ORG 012 · Ansiedade não é falta de fé · Reels · Mito`
- Post direto: `ADS 031 · Quem guarda dinheiro na poupança · Estático · Curiosidade`

**ORG** é orgânico, **ADS** é anúncio. Cada um tem a sua numeração, que só cresce.

**Cada produto tem a sua Fábrica**, com as suas pastas, o seu quadro e a sua numeração. Quem tem dois produtos não mistura os posts de um com os do outro.

---

## Primeira vez: criar a Fábrica

1. Procure o caminho salvo em `fabrica-matriarca.txt` (em `meus-produtos/{ativo}/` se existir `meus-produtos/.ativo`, senão na raiz do projeto). Se achar e a pasta existir, siga direto para o pedido dela. Se há produto ativo sem esse arquivo, mas existe um na raiz do projeto (a Fábrica nasceu antes do produto), pergunte em botões se ela quer usar essa mesma Fábrica para o produto. Se sim, mova o arquivo para a pasta do produto, sem criar outra Fábrica. Se o caminho salvo não existir mais (a pessoa moveu a pasta ou trocou de computador), pergunte onde ela está agora em vez de criar outra.
2. Se não achar, pergunte em botões onde guardar: Documentos, Downloads ou outra pasta. Nunca dentro da pasta do projeto, que é lugar de regra e skill, não de conteúdo. O nome da pasta é `Fábrica de Conteúdo · <nome do produto>` (ou só `Fábrica de Conteúdo`, sem produto ativo).
3. Crie as pastas e copie o `quadro.html` desta skill para a raiz como `Quadro.html`. Leia `references/quadro.md` para saber como o quadro funciona.
4. Grave o caminho no `fabrica-matriarca.txt`, numa linha só.
5. Pergunte, em botões, se ela já numera posts em outro lugar. Se sim, peça o último ORG e o último ADS para continuar dali. Grave em `3. Peças-filhas/numeracao.txt`, em duas linhas: `ORG 000` na primeira e `ADS 000` na segunda (numa fábrica nova).
6. Diga onde ficou e explique em duas linhas: abrir o `Quadro.html`, clicar em "Conectar à minha Fábrica" e escolher a pasta. Mostre as frases que ela pode usar: "guarda essa ideia" e "faz conteúdo disso".

---

## Guardar ideia

1. Receba como vier: print, texto, link, áudio transcrito, transcrição de reunião.
2. Salve em `1. Matéria-prima/` com um nome curto que diga o assunto. Arquivo ou imagem: copie com esse nome. Texto ou link: crie um `.md` assim:

```markdown
# <assunto em poucas palavras>

> <a frase do jeito que chegou>

- Fonte: <uma das sete abaixo>
- De onde veio: <comentário no Instagram, direct, reunião de 12/11, link...>
- Data: DD/MM/AAAA
```

Print ou arquivo também ganha esse `.md` ao lado, com o mesmo nome, para a fonte não se perder.
3. Transcrição longa: separe em várias ideias, uma por arquivo. Mostre a lista antes de salvar.
4. Atualize o quadro e responda em uma linha: "Guardei. Quer transformar em conteúdo agora?"

**A frase real, do jeito que a pessoa ouviu, é o ouro.** O melhor gancho costuma sair dela. Nunca corrija nem resuma a fala original.

### As sete fontes da matéria-prima

Toda ideia ganha a linha `- Fonte:` com uma destas sete, que são as da palestra do método. Deduza pela forma como ela chegou e só pergunte se não der para saber.

| Fonte | O que é |
|---|---|
| 1.1 Urgências Ocultas | Dores, dúvidas e desejos que o resumo do produto já tem |
| 1.2 Pesquisa | Resposta de quiz, formulário ou pesquisa com leads e alunos |
| 1.3 Caixinha e dúvidas | Pergunta de seguidor, comentário, direct, caixinha |
| 1.4 Caso real | Situação vivida com cliente, aluno ou nos bastidores |
| 1.5 Notícia | O que está acontecendo no mercado do nicho |
| 1.6 Live e reunião | Trecho de live, reunião ou mentoria gravada |
| 1.7 Banco de referências | Post, anúncio ou print de outra pessoa que valeu guardar |

Quando a pessoa não tiver ideia, ofereça buscar nas fontes que ela já tem no Claude: uma Urgência Oculta do produto, a transcrição de uma reunião ou as notícias da semana, se houver skill para isso.

---

## Escolher o caminho

**Quanto menos clique, melhor.** Uma tela de botões aceita até quatro perguntas: junte numa tela só e pule o que ela já respondeu na mensagem.

Se ela pediu conteúdo sem trazer o assunto, mostre **uma tela** com duas perguntas:
1. **Assunto:** até três ideias de `1. Matéria-prima/` (fora de `Usadas/`, as mais recentes primeiro) e a opção "Te passo agora". Pasta vazia: ofereça Urgências Ocultas no lugar.
2. **Caminho:** "Post direto" ou "Texto-mãe (vários posts)".

---

## Texto-mãe e família

O texto-mãe é a ideia escrita por inteiro, com argumento e fonte. É a etapa que merece mais carinho, porque um texto raso gera filhos rasos. Ele é o único conteúdo que não passa pela Mandala: ele é a base de onde os ângulos saem.

### 1. O texto-mãe

**Se ela trouxer um texto pronto** (link de artigo publicado, arquivo, texto colado), leia inteiro e guarde em `2. Textos-mãe/<título>.md` no modelo abaixo, sem reescrever o conteúdo e sem pedir aprovação, porque ele já foi aprovado quando foi publicado.

**Se for escrever**, use a skill de artigo ou texto longo do projeto, se houver. Siga o modelo:

```markdown
# <título que é uma frase>

Veio de: <ideia em 1. Matéria-prima, link ou "pedido direto">

## A dúvida
## A resposta curta
## O argumento inteiro
<seções com título em frase; cada uma se sustenta sozinha>
## O que fazer na prática
## Fontes
## Ângulos
```

Dado, lei ou estudo sem fonte não entra. Se o texto não usa dado de fora (só a experiência e o método da pessoa), a seção `## Fontes` diz isso numa linha: "Sem dado externo: o texto se apoia na experiência de <nome do comunicador>". A seção `## Ângulos` fica vazia até a lista do passo 2 ser aprovada. Escreva o texto inteiro na conversa e termine perguntando em texto se ela aprova. Com o ok, salve e mova a ideia para `1. Matéria-prima/Usadas/`.

### 2. O que dá para tirar dele

Sem perguntar nada antes, leia o texto-mãe e entregue as possibilidades separadas por formato. Procure os pedaços que se sustentam sozinhos: cada passo ou erro, cada caso, cada analogia, cada dado com fonte, cada frase forte, cada quadro comparativo.

| O pedaço | Combina com |
|---|---|
| Lista, passo a passo, quadro comparativo, conta | Carrossel |
| Caso vivido, confissão, opinião forte, cena | Reels |
| Uma frase de impacto que se sustenta sozinha | Estático |

Mostre na conversa assim:

```
Dá para tirar 20 conteúdos desse texto: 6 carrosséis, 8 Reels e 6 estáticos.

Carrosséis
1. <tema em uma frase> · ORG
...
Reels
10. <tema> · ADS
...
```

Um texto bom rende perto de 20. Um texto curto rende menos, tudo bem: proponha o que ele aguenta. Marque ORG em quase todos e ADS nos dois ou três que puxam direto para o produto. Termine perguntando em texto: "Aprova a lista? Pode tirar, trocar ou mudar o formato de qualquer um."

### 3. Mandala e conteúdo, em blocos

Só depois que ela aceitar a lista:
1. Grave a lista aprovada na seção `## Ângulos` do texto-mãe.
2. Para cada tema, sorteie o objetivo e o tipo da Mandala (ver **A Mandala é sorteada**) e escreva o post completo. O formato e ORG ou ADS já vêm da lista, sem nova pergunta.
3. Entregue em **blocos de 5 posts**, cada um inteiro na conversa. Misture formatos dentro do bloco (não mande cinco carrosséis seguidos), para ela ter peças diferentes para gravar e postar logo. Peça a aprovação do bloco em texto. Ao aprovar, guarde os cinco (ver **Guardar o post**) e mande o próximo bloco.

---

## Post direto

Mostre **uma tela** com duas perguntas: **formato** (Reels, Carrossel, Estático ou Outro) e **tipo** (Orgânico ou Anúncio). Pule o que ela já disse no pedido ("faz um Reels disso" já é o formato; "faz um anúncio disso" já é o tipo). Se não sobrar pergunta, não mostre a tela. Se a ideia ainda não estava salva, salve em `1. Matéria-prima/`. Então sorteie a Mandala, escreva o post e mostre para aprovação. Com a aprovação, mova a ideia (e o print, se houver) para `Usadas/`.

---

## A Mandala é sorteada

Todo post nasce de um objetivo e de um tipo da Mandala. Não pergunte nenhum dos dois: sortear tira uma decisão das costas da pessoa e varia os ângulos sozinho.

1. Sorteie o objetivo entre os quatro da Mandala: Descoberta, Relacionamento, Conversão e Remarketing. Vale para orgânico e para anúncio, porque é assim que a Mandala funciona. **Sorteie como baralho, não como dado:** só repita um objetivo depois de usar os quatro, para o lote alimentar todas as frentes do funil. Para saber o que já saiu, olhe o campo Objetivo dos últimos posts do mesmo tipo (ORG ou ADS) nas pastas, inclusive de conversas anteriores, e evite repetir os três mais recentes. Em orgânico, a família toda tem mais Descoberta e Relacionamento que Conversão e Remarketing.
2. Escolha os tipos que fazem sentido para aquele pedaço (uma lista de passos combina com Explicação ou Demonstração, um caso com História, uma crença errada com Mito) e sorteie um entre eles, pela lista da skill `mandala-de-anuncios`. Pesquisa científica, Atualidades e Atualidades trend só entram se o texto-mãe já trouxer a fonte ou se você puder buscar uma fonte real na hora. Sem a skill, use: Comparação, Apelo emocional, Certo vs errado, Curiosidade, Demonstração, Oportunidade, Visual, Dilema, Clickbait, Prova, Contraste, História, Ultra segmentado, Reflexão, Explicação, Problema-solução, Sensação, Mito, Pesquisa científica, Atualidades e Atualidades trend.
3. Abra o post na conversa com uma linha dizendo o que saiu e por que combina (no `post.md` isso já fica nos campos Ângulo e Objetivo): "Saiu Relacionamento com Mito: dá para derrubar a crença de que <crença comum do público do produto>."

### Quando o projeto tem uma regra diferente da Mandala

A Mandala é a régua da Fábrica. Se uma regra própria do projeto da pessoa entrar em conflito com ela (por exemplo, uma regra dizendo que orgânico é sempre topo de funil, quando o sorteio deu Conversão num orgânico), não escolha sozinho por nenhum dos lados. Pergunte numa tela de botões, mostrando o conflito em uma linha:

"O sorteio deu Conversão, mas o seu projeto diz que orgânico é topo de funil. Como prefere?"
1. Seguir a Mandala (Conversão)
2. Seguir a regra do projeto (sortear de novo entre Descoberta e Relacionamento)

Se ela responder que é sempre assim ("sempre segue a regra do projeto"), use essa resposta pelo resto da conversa sem perguntar de novo.

### A chamada no fim

A chamada segue a tabela de CTA da skill `mandala-de-anuncios`, mesmo que outra skill de anúncio sugira outra chamada para o mesmo objetivo. Em resumo: Descoberta pede para seguir com um motivo concreto, Relacionamento pede para salvar, comentar ou mandar para alguém, Conversão convida para o próximo passo sem pedir a compra (aula, material gratuito, lista de espera, "me chama no direct"), Remarketing pede a compra. Se o produto não tem material gratuito, a Conversão convida para a conversa no direct ou para os destaques do perfil. **No anúncio, a chamada aparece no fim do roteiro e no fim do texto principal**, com verbo e objeto concreto. Grave no `post.md` do anúncio a linha `- Botão sugerido:` com o botão do Meta que combina (Saiba mais, Inscreva-se, Comprar agora, Enviar mensagem), sem perguntar.

As skills de anúncio do Fluxo pedem pesquisa de tendência antes de cada vídeo. No lote da Fábrica, não faça essa pesquisa post a post: o texto-mãe e o produto já são a base. Busque na web só quando o tipo sorteado for Atualidades, Atualidades trend ou Pesquisa científica.

Se ela pedir para escolher ("quero escolher a Mandala"), mostre numa tela o objetivo e de 3 a 4 tipos com a frase de gancho. Se não gostar do que saiu, sorteie de novo.

---

## Mostrar e aprovar

**Escreva o post inteiro na conversa** e termine a resposta perguntando em texto: "Aprova? Se quiser mudar algo, me diga o quê." O post inteiro inclui a linha da Mandala, o gancho, o roteiro, a legenda (ou texto principal, título e descrição) e a referência.

A aprovação nunca vai em tela de botões: a tela abre por cima e esconde o conteúdo que a pessoa precisa ler para aprovar. Nada é guardado antes da aprovação.

---

## Guardar o post

1. **Número:** leia `3. Peças-filhas/numeracao.txt`, some 1 ao tipo do post, grave de volta. Sempre três dígitos (`ORG 012`). Nunca reaproveite nem pule número, porque é por ele que a pessoa acha o post no quadro e nas pastas.
2. **Pasta:** crie `3. Peças-filhas/A fazer/<ORG ou ADS> <número> · <tema do post> · <formato> · <tipo da Mandala>/`. O tema é o deste post, em até seis palavras, para as pastas da mesma família não ficarem iguais. Tire do nome os caracteres que quebram pasta (`/ \ : * ? " < > |`).
3. **`post.md`** dentro dela:

```markdown
# ORG 012 · <gancho>

- Tipo: Orgânico
- Número: ORG 012
- Formato: Reels
- Texto-mãe: <título do texto-mãe, ou "post direto">
- Ângulo: <tipo da Mandala> (tipo da Mandala)
- Objetivo: <Descoberta, Relacionamento, Conversão ou Remarketing>
- Referência: <de onde veio: a ideia, o print, o link, a dúvida do seguidor>
- Criado em: DD/MM/AAAA

## Roteiro
<roteiro do vídeo, texto de cada slide no carrossel ou texto da arte no estático>

## Legenda
<só no orgânico>

## Texto principal
<só no anúncio: o texto acima da peça no Meta>

## Título
<só no anúncio>
(no anúncio, logo abaixo de Objetivo, entra também `- Botão sugerido: <botão do Meta>`)

## Descrição
<só no anúncio>

## Resultado
```

No orgânico, tire Texto principal, Título e Descrição. No anúncio, tire Legenda.

4. **Ideia de origem:** se o post veio de uma ideia de `1. Matéria-prima/`, mova a ideia para `Usadas/`.
5. **Quadro:** atualize rodando o `scripts/atualizar_quadro.py` desta skill (ver `references/quadro.md`) e diga o número e o caminho do que guardou.

---

## Depois que o post está lançado

O card já carrega o conteúdo base inteiro. A partir dele a pessoa escolhe:

- **Gravar do jeito que está**, lendo o roteiro no card ou no `post.md`.
- **Pedir a peça final**, por exemplo "faz a arte do ORG 16". Leia o `post.md` daquele número e passe tudo para a skill de produção (`carrossel`, `criativo-estatico` ou outra que o projeto tiver). Não pergunte de novo o que já está no card.

Tudo o que for produzido vai **para a pasta do post**, com o número na frente do nome, para a família continuar junta e nada se perder em Downloads:

| Arquivo | Nome |
|---|---|
| Arte ou imagem | `ORG 001 · arte.png` |
| Slides | `ORG 002 · slide 01.png`, `ORG 002 · slide 02.png` |
| Capa | `ADS 001 · capa.png` |
| Vídeo | `ADS 001 · video.mp4` |
| Áudio | `ORG 001 · audio.m4a` |
| Prompt de imagem | `ORG 001 · prompt da imagem.md` |
| Versão nova | `ORG 001 · arte v2.png`, sem apagar a anterior |

Se a skill de produção salvar em outro lugar, copie para a pasta do post com o nome certo. Arquivo que a pessoa mandar (um vídeo que gravou, uma foto) entra no mesmo padrão. Liste os arquivos numa linha `- Arquivos:` do `post.md` e atualize o quadro.

---

## Mais posts de um texto-mãe

Abra o texto-mãe, mostre os temas da lista que ainda não viraram post e proponha temas novos no mesmo formato da lista. Depois do aceite, siga **Mandala e conteúdo, em blocos**.

## Mudar o post de pasta

Mova a pasta do post entre `A fazer`, `Prontos` e `Publicados`. Ao ir para `Publicados`, escreva a data em `## Resultado`. Se ela contar como foi (alcance, seguidores, vendas), anote ali. A filha que performa pode virar a próxima mãe: se um post foi muito bem, sugira um texto-mãe novo a partir dele.

## Quadro

O `Quadro.html` na raiz da Fábrica é a janela da pessoa para tudo. Atualize o bloco de dados dele depois de qualquer mudança, sem ela pedir. Se ela disser "me mostra o quadro", atualize e abra o arquivo. Os detalhes estão em `references/quadro.md`.

---

## Regras

- **Toda escolha vira botão**, com a ferramenta de pergunta com opções clicáveis (`AskUserQuestion`): onde salvar, assunto, caminho, formato, orgânico ou anúncio. Junte numa tela tudo o que for daquele momento. Só sem a ferramenta, use lista numerada.
- **A aprovação de conteúdo é a exceção:** vai em texto, no fim da resposta, depois do conteúdo inteiro.
- **Nunca apague nada.** Post descartado vai para `3. Peças-filhas/Descartados/`.
- **As pastas são a verdade.** A pessoa pode mover cards pelo quadro, então leia as pastas antes de agir.
- Sempre que salvar, atualize o quadro e diga o caminho completo.
