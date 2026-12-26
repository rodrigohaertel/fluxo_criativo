---
name: tema
description: Abre e fecha um tema da Linha Editorial. Junta num HTML de aprovação tudo o que o tema tem (o que já está no ar, o que está programado e as opções novas), mostra o placar contra a cota do tema (2 Reels de descoberta, 1 vídeo longo de quarta e 4 carrosséis por semana, com Reel de IA, estático e anúncio além do mínimo, e story para cada post) e aponta o que falta. Cada opção tem três botões, Aprovado, Comentários ou Descartado, e um botão "Copiar decisões". Com as decisões coladas na conversa, dá o código oficial só às aprovadas, numera na Fábrica Matriarca, põe no calendário e passa cada peça para a /peca produzir. Use quando o Rodrigo disser "/tema", "abre o tema de quinta", "roda o tema T01", "monta a aprovação do tema", "o que falta no tema", ou colar o texto "Decisões do tema T01" (ou de outro tema).
---

# /tema

O tema é a unidade da semana. Dele saem todos os criativos: 2 Reels de descoberta, 1 vídeo longo de relacionamento, 4 carrosséis, os extras (Reel de IA, estático), um story por post e as opções de anúncio (decisões do Rodrigo de 08, 10 e 24/12/2026). A /tema cuida do que fica entre a ideia e a produção: reunir as opções, levar a decisão dele e numerar só o que ele aprovou. Ela não escreve a peça final nem publica: isso é da /peca. O texto-mãe e a numeração ORG e ADS ficam na Fábrica Matriarca.

| Skill | Papel no tema |
|---|---|
| `fabrica-de-conteudo-matriarca` | Guarda o texto-mãe do tema e a lista de ângulos. Cada peça aprovada vira um post ORG ou ADS na pasta `3. Peças-filhas`, e anda de `A fazer` para `Prontos` (programado) e `Publicados`. |
| `tema` (esta) | Junta tudo num HTML de aprovação, mostra o placar e o que falta, recebe as decisões e dá os códigos. |
| `peca` | Produz e publica cada peça aprovada pelo código (lâminas, arte, edição, Planner, YouTube, estado, leitura do 3º e do 7º dia). |

Regras de conversa do CLAUDE.md valem aqui: pt-BR acentuado, uma pergunta por vez, nada de código ou JSON na tela. O Rodrigo vê o HTML e a lista do que falta.

Caminhos:
- `{PY}` = `py -3` no Windows do Rodrigo (conferir uma vez na sessão).
- `{SKILL}` = `.claude/skills/tema`
- `{ENT}` = `meus-produtos/linha-editorial/entregas`
- `{TEMA}` = `{ENT}/temas/T## - TituloCurto/`. **Numeração própria, em sequência (decisão do Rodrigo em 08/12/2026):** T01 é a Jornada de Rodrigo (lançado em 07/12/2026 com o R047, antes chamado T047), e cada tema novo ganha o próximo número (T02, T03...) e um título curto, de até quatro palavras. O número do tema não segue o do Reel. O piloto T046 (À vista ou a prazo, 04/12) ficou fora da sequência.
- `{FABRICA}` = o caminho em `meus-produtos/linha-editorial/fabrica-matriarca.txt`

## Passo 0. Qual tema

1. O tema vem da mensagem (data de lançamento, código do Reel ou nome). Sem nada, olhar o calendário (`{ENT}/conteudo-social/Calendario_Publicacoes/calendario-reels-carrosseis.html` e o `_montar_calendario_reels_carrosseis.py` dele) e perguntar qual dos próximos temas abrir, com opções numeradas.
2. Se `{TEMA}/tema.json` já existe, é retomada: rodar `{PY} {SKILL}/scripts/tema.py placar "{TEMA}"`, contar em três linhas onde o tema está e seguir do ponto em que parou.
3. Produto ativo `linha-editorial` (trocar com `/produto-trocar` se for outro, avisando em uma linha).

## Passo 1. Juntar o que o tema já tem

Ler, sem perguntar nada:
- O texto-mãe do tema na Fábrica (`{FABRICA}/2. Textos-mãe/`), com a seção `## Ângulos` (o que já virou ORG ou ADS e o que ainda está livre).
- `{ENT}/registro-de-pecas.csv`: as peças com o tema na coluna `tema`, com código, data, hora e situação.
- O estado de cada peça (`py -3 .claude/skills/peca/scripts/peca.py estado CODIGO`) quando a data ou a fase não estiverem no registro.
- Página de opções antiga do tema, se houver (`{ENT}/conteudo-social/Opcoes_*`).

Com isso, montar o `tema.json` (formato em `references/tema-json.md`): cada peça que já existe entra com `situacao` `publicado`, `programado` ou `aprovado`, o código, a data, a hora, a Mandala, a legenda e as imagens finais (lâminas, arte, capa e story). O script faz as miniaturas sozinho.

## Passo 2. Placar e o que falta

Rodar `{PY} {SKILL}/scripts/tema.py placar "{TEMA}"`. A cota de cada tema, a partir de 11/01/2027:

| Formato | Opções que ele vê | Vão ao ar |
|---|---|---|
| Reel gravado de descoberta (segunda e sexta, 19h) | 4 | 2 |
| Vídeo longo de relacionamento (quarta, 19h, vertical no Instagram e horizontal no YouTube) | 2 | 1 |
| Carrossel (terça, quinta, sábado e domingo, 12h) | 5 | 4 |
| Reel curto de IA (cerca de 18 s, voz de IA, "Segue o Rodrigo Haertel") | 2 | extra |
| Estático | 3 | extra |
| Anúncio em vídeo (fecha na Sessão, filtro de R$ 100 mil nos 15 s) | 4 | 2 gravados |
| Story | um por post do feed | todos |

**Mínimo da semana (Rodrigo, 10/12/2026, com o artigo como texto-mãe; mudou em 24/12/2026):** 2 Reels de descoberta (segunda e sexta), 1 vídeo longo de relacionamento (quarta) e 4 carrosséis. Vale para as semanas a partir de 11/01/2027. O resto que sair bom do tema (Reel de IA, estático, divulgação do artigo) entra como extra, aprovado no cardápio. O script já aplica esse mínimo em tema lançado a partir de 11/01/2027; para mudar num tema, usar no `tema.json` `"cota": {"reel": {"minimo": 2}, "longo": {"minimo": 1}, "carrossel": {"minimo": 4}}`, e o vídeo longo entra com `"formato": "longo"`.

Quando o tema foi além da cota num formato e ficou sem outro (no T01, três carrosséis ocuparam o lugar do Reel de IA), o placar mostra a falta e a página diz por quê. O que não é peça também entra em `pendencias` do `tema.json`: leitura do 3º e do 7º dia, fechamento de peça publicada, capa a trocar, story de repost do Reel.

## Passo 3. Criar as opções que faltam

Para cada formato com falta, escrever as opções que faltam, sem código:
- **De onde vêm:** primeiro os ângulos livres do texto-mãe; depois as Urgências Ocultas e os Decorados do resumo do produto, e as falas de Sessão e mentoria da base (`conselho.py base`). Nada de trend.
- **Como entram (regra do Rodrigo em 08/12/2026):** toda opção em vídeo vem com a **locução inteira**, o texto que ele grava ou que a voz de IA fala, no campo `locucao` do `tema.json` (lista de trechos com o papel de cada um). O esqueleto de cinco linhas continua por baixo, recolhido.
  - **Reel gravado:** a locução para ele gravar, no ritmo dele (2,2 palavras por segundo, mais as pausas). A resposta entra até os 20 segundos, a decisão da semana cabe na mão de um dono sem ficha técnica, e **um dos dois da semana é para salvar, de preferência o de sexta** (régua ou conta pronta, com "salva este vídeo"): as quatro regras de valor de 23/12/2026, seção 17 de `.claude/skills/peca/references/regras-da-linha.md`.
  - **Vídeo longo de quarta:** história do Rodrigo ou aula com uma tarefa para hoje, de 5 a 10 minutos (cerca de 660 a 1.300 palavras), alternando os dois tipos a cada semana. A locução vem por capítulos. Nenhum dos dois vende nem chama para a Sessão. Régua na seção 17, item 4, de `regras-da-linha.md`.
  - **Reel curto de IA:** o roteiro em cenas, no campo `cenas`. Cada cena tem a imagem (foto já feita da semana, a foto real dele ou a descrição da imagem a gerar no Gemini), o texto grande que aparece na tela e a voz da cena. A legenda na tela acompanha a voz palavra por palavra. A página mostra cada cena como um quadro 9:16 com o texto em cima e a voz embaixo, e a troca de cena acontece a cada frase. Ele precisa ver o vídeo antes de aprovar. Também traz a legenda do post. A resposta entra até a metade do vídeo, e a ação da semana vem completa (o que pegar, o que fazer e quanto); alerta sem ação vira story ou estático.
  - **Anúncio:** a locução por trechos, com o papel de cada um. Os trechos vêm de `.claude/skills/peca/references/regras-do-anuncio.md`: gancho andando que abre pela tensão (a tela leva dono de restaurante e mais de R$ 100 mil desde o primeiro quadro), tamanho falado até 15 s, cena dele, virada, número e o CTA campeão, de texto travado. A Mandala só dá o tipo (História, Demonstração). O filtro não fica só no número: dizer o tamanho também em palavras ("restaurante grande", salão cheio, equipe, folha alta), e "três vagas por semana" e "uma hora, de graça" em toda peça. Nenhuma peça cita a marca Calzoon (desde 10/12/2026 também no orgânico): "uma rede de mini calzones em que eu fui sócio" ou "a rede de restaurantes em que eu fui sócio". Não existe teto de duração (17/12/2026): a contagem de palavras e de segundos entra como informação. A cena do gancho tem desfecho no corpo, e a ordem segue o momento de consumo declarado (24/12/2026). A nota do `revisor-anuncio`, a legenda da Meta e a capa vêm na /peca, depois do Aprovado.
  - **O esqueleto manda na locução (correção do Rodrigo em 08/12/2026, na opção 1 do T01):** a locução nasce do esqueleto, e as duas andam juntas. Antes de montar a página, conferir linha por linha: cada linha do esqueleto aparece na fala (a lição principalmente, porque ela é o motivo do pedido do fim), e nada entra na fala que não esteja no esqueleto. Se a fala mudou, o esqueleto muda junto. Um número solto que abre outra ideia (como os 91% no meio da jornada) sai da fala.
  - **Carrossel:** nos dias de aprender (quinta e sábado), a lição é uma ação que o dono cumpre hoje (o que pegar, o que fazer e quanto).
  - Carrossel e estático podem entrar prontos, com lâminas, arte e legenda, como no tema dos 45 anos, ou como esqueleto, se o Rodrigo quiser ver a ideia antes.
- **Regras:** a criação em conversa de `.claude/skills/peca/references/inegociaveis-da-linha.md`, só fatos confirmados pelo Rodrigo, como os da trajetória dele (nada inventado, nada de cliente sem autorização), a voz do dono (para, em um, sem "conta" de cálculo, sem travessão, sem exclamação, sem "não é X, é Y"), ORG nunca chama para a Sessão e ADS sempre fecha nela. Toda opção passa pela `revisora` (pela ferramenta de skills) antes de entrar no HTML, sem dizer que passou.
- **Hipótese em uma linha** em cada opção: o que a peça deve dar e por quê (custo por seguidor no Reel, salvamentos no Reel para salvar, comentários no 7º dia no carrossel e no estático, perfil de R$ 100 mil no anúncio).

## Passo 4. Montar a página de aprovação

`🔍 Próximo passo: montar a página de aprovação do tema (1 passo). Tempo estimado: cerca de 60 segundos.`

Rodar `{PY} {SKILL}/scripts/tema.py montar "{TEMA}"`. Sai `{TEMA}/T##_aprovacao.html`, com as imagens dentro do próprio arquivo (abre completo no app, no celular ou num anexo, sem a pasta ao lado), e com:
1. O placar do tema contra a cota.
2. O que ainda falta, em lista.
3. As peças por formato: as que já estão no ar ou programadas (com código, dia e story, só com campo de comentário) e as opções abertas (com Aprovado, Comentários e Descartado, mais o campo de comentário).
4. O banco do tema: ângulos guardados para outra semana.
5. A barra com o contador e o botão "Copiar decisões", que monta um texto com uma linha por peça.

Mandar o HTML como página particular do Claude (`mcp__claude-artifacts__publish_files`; padrão do Rodrigo de 22/12/2026, abre no visual) e dar o caminho completo só como texto. Na resposta, só a lista do que falta e a recomendação (o que eu aprovaria e por quê, com dado), em até oito linhas.

## Passo 5. Aplicar as decisões

Quando ele colar o texto que começa com "Decisões do tema T##":
1. Salvar o texto colado em `{TEMA}/_decisoes_AAAA-MM-DD.txt` e rodar `{PY} {SKILL}/scripts/tema.py aplicar "{TEMA}" "{TEMA}/_decisoes_AAAA-MM-DD.txt"`.
2. **Aprovado:** dar o código com `py -3 .claude/skills/peca/scripts/peca.py proximo` (R, C, E ou A; o story do post ganha ST próprio, com `origem` na peça mãe). Criar a pasta e o estado pela /peca (`peca.py estado CODIGO --nome ... --set tema="..." --set hipotese.texto="..."`), gravar o código e a data no `tema.json`, numerar o post na Fábrica (ORG ou ADS, regra de numeração da Fábrica) e anotar o número na seção `## Ângulos` do texto-mãe. Pôr a peça no calendário (lista `P` de `_montar_calendario_reels_carrosseis.py`) e rodar o script do calendário.
3. **Comentários:** ajustar a opção (cirúrgico, só o que ele pediu), montar a página de novo e mandar. A decisão continua aberta.
4. **Descartado:** fica no `tema.json` como descartado e sai da conta do placar. Não volta como opção.
5. Comentário numa peça que já está no ar vai para a /peca daquela peça (ajuste de legenda, de capa ou de programação), com o gate do Planner que a /peca já tem.
6. Rodar `peca.py registro` e o `placar` de novo, e dizer em uma linha o que ainda falta.

## Passo 6. Passar para a produção

Cada código aprovado é produzido pela `/peca CODIGO`, uma peça por vez ou em lote, como o Rodrigo preferir. Quando a /peca programa uma peça, a /tema só reflete: `situacao` `programado` no `tema.json`, post para `Prontos` na Fábrica e status no calendário. Depois da publicação, `Publicados`.

## Cardápio com respostas salvas (desde 10/12/2026)

O Rodrigo marca e comenta direto na página, e as respostas chegam ao Claude sem colar nada.

1. Montar com `{PY} {SKILL}/scripts/cardapio.py "{TEMA}" "{TEMA}/T##_cardapio.html"`. O script lê o `tema.json` e o `conversa.json` da pasta.
2. Publicar como artifact (`publish_files`) e declarar `{"db": {}, "user": {}}`. Guardar slug e url no campo `cardapio` do `tema.json`. Nas rodadas seguintes, republicar no mesmo slug.
3. **Duas rodadas:**
   - **Pauta.** Ele decide o que vai ser produzido, com os botões Produzir, Ajustar a ideia e Descartar. As respostas ficam na coleção `respostas`.
   - **Publicação.** Peça com `situacao` `produzido` (com `previa`, `arquivos` e o texto final). Ele aprova para publicar com Pode publicar, Ajustar e Descartar. As respostas ficam na coleção `publicacao`.
4. Ler as respostas com `db_list` (coleções `respostas` e `publicacao`).
5. Responder cada comentário no `conversa.json`: id da peça → lista de `{quem, texto, em, ts}`, com `ts` em milissegundos. Ajustar a peça no `tema.json`, subir `_rodada` e republicar.
   - A ficha mostra "Ajustei. Leia e marque de novo." quando a última fala é do Claude e veio depois da marcação dele.

## Regras

- **Código só depois do Aprovado.** Opção na página não tem R, C, E, A nem ST, e não tem número ORG ou ADS (correção do Rodrigo em 07/12/2026).
- **O tema não anda sozinho para a conta.** Programar, publicar e criar anúncio são da /peca, com o sim do Rodrigo e o gate 🛡️ do CLAUDE.md para a Meta.
- **Um HTML por tema,** sempre o mesmo arquivo, no mesmo caminho, atualizado a cada rodada. Nunca apagar nem mover a página que ele já abriu: as marcas e os comentários dele ficam guardados no navegador onde ele abriu a página, ligados ao código do tema. O Claude não lê o navegador; só o texto do "Copiar decisões" colado na conversa chega aqui e vai para o `tema.json`. Ao renumerar um tema, gravar `codigo_antigo` no `tema.json`: a página nova carrega as marcas feitas na antiga.
- **Sem lacuna para ele preencher.** Opção que depende de dado que só ele tem vai com a pergunta escrita na própria opção.
