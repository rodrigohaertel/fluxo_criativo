---
name: peca
description: Uma conversa por criativo. Conduz uma peça da Linha Editorial (Reel R###, carrossel C###) ou um anúncio do Dono 14% (A##) do brief da sessão de planejamento até a publicação, em fases: brief, debate do ângulo, roteiro em HTML com nota, capa e telas, pausa para a gravação, edição pela /reels-editar e publicação pela /publicar-reel. Guarda o estado em _peca_R0XX.json na pasta central _estados/ da trilha e retoma de onde parou, mesmo dias depois ou em outra sessão. Três trilhas completas: Reel, carrossel (sem gravação: fundos do Gemini pelo Chrome, lâminas do HTML, Planner sem o Rodrigo escolher arquivo) e anúncio em vídeo do Dono 14% (roteiro no padrão do A52 com nota, edição com motion pela /reels-editar e anúncio criado na conta Meta com o gate 🛡️ do CLAUDE.md). Use quando o usuário disser "/peca R035", "/peca C012", "/peca A58", "vamos fazer o R035", "abre a peça do C012", "gravei o A58", "publica o R035", "próximo Reel", "próximo carrossel", "próximo anúncio".
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Skill, WebSearch, WebFetch, ToolSearch, SendUserFile, mcp__claude-in-chrome__*
---

# /peca

Uma conversa por criativo. A peça entra pelo código (`/peca R035`) e sai publicada, passando por sete fases. O que já existe como skill (edição e publicação) é chamado por dentro, como sub-skill. O que não existia (brief, debate, roteiro com nota, capa, telas, estado e fechamento) vive aqui.

Regras de conversa (CLAUDE.md): pt-BR com acentuação, **uma pergunta por vez**, opções numeradas, **nenhum código, JSON ou comando mostrado ao Rodrigo**. Ele vê o roteiro, a nota, a ficha e o vídeo, nunca o arquivo por dentro. Todo texto de venda ou de post (roteiro, legenda, título, descrição) nasce e é revisado pelas skills do seu tipo (tabela logo abaixo) antes de aparecer, sem dizer que passou.

Caminhos usados abaixo:
- `{SKILL}` = `.claude/skills/peca`
- `{PY}` = o Python que roda os scripts (`py -3` no Windows do Rodrigo; conferir com `py -3 --version` na primeira vez da sessão, senão `python3`)
- `{REELS}` = `meus-produtos/linha-editorial/entregas/reels`
- `{PASTA}` = a pasta da peça, `{REELS}/R0XX - Nome/`
- `{EDICAO}` = `{PASTA}/Edicao/`
- `{ESTADO}` = `{REELS}/_estados/_peca_R0XX.json`

**Pasta da peça: só três arquivos (regra do Rodrigo de 23/11/2026; vale para Reel, anúncio e remarketing).** Antes da publicação, `{PASTA}` guarda só o HTML do planejamento (`Reels_0XX_Nome.html`; no anúncio, o `* roteiro*.html`), a capa aprovada (`CAPA_R0XX_Nome.png`) e o vídeo aprovado (`R0XX_editado.mp4`). Todo o resto mora em `{EDICAO}`: bruto, áudio sem eco, folhas (`_CORES_`, `_LEGENDAS_`, `_CAPAS_`, `_MOTIONS_`), prévias, `_edicao_R0XX.json`, `_CAPA_*.html`, `_TELA_*.html`, `TELA_*.png`, `R0XX_foto_capa.jpg`, versões antigas, testes de motion e comparação de áudio. Os scripts já fazem isso sozinhos (o `preparar.py` move o bruto que o Rodrigo salvou na raiz; as folhas e a foto da capa nascem em `{EDICAO}`; o editor lê de lá e grava o final na raiz); o que eu criar à mão (capa em HTML, telas, prévias, testes) também vai para `{EDICAO}`. Depois da publicação registrada, `peca.py fechar` manda `{EDICAO}` inteira para a lixeira. O estado nunca fica na pasta da peça nem em `{EDICAO}`: ele guarda a hipótese e as leituras do 3º e do 7º dia, que vêm depois, e mora em `_estados/` da trilha. `peca.py estado` lista em `fora_do_lugar` o que sobrou na raiz. Peça antiga, com tudo na raiz, continua funcionando (os scripts procuram em `{EDICAO}` e depois na raiz; o estado antigo é migrado para `_estados/` na próxima gravação).

Antes de qualquer fase, carregar as referências desta skill: `references/regras-da-linha.md` (o que vale para toda peça) e a anatomia da trilha (`references/roteiro-reel.md` para Reel, `references/roteiro-carrossel.md` para carrossel, `references/roteiro-anuncio.md` mais `references/regras-do-anuncio.md` para anúncio). Só na primeira peça da sessão, as réguas: `{REELS}/REGUA-NOTA-REELS.md`, `{REELS}/REGUA-TEXTO-NA-TELA.md`, `{REELS}/REGUA-CAPAS-E-GRADE.md`; para carrossel, `{CARROSSEIS}/REGUA-NOTA-CARROSSEIS.md`; para anúncio, `{CRIATIVOS}/REGUA-NOTA-ANUNCIOS.md`.

Caminhos da trilha C:
- `{CARROSSEIS}` = `meus-produtos/linha-editorial/entregas/carrosseis`
- `{PASTA}` = `{CARROSSEIS}/Carrossel_###_Nome/` e `{ESTADO}` = `{CARROSSEIS}/_estados/_peca_C###.json`

Caminhos da trilha A:
- `{CRIATIVOS}` = `meus-produtos/dono-14/entregas/criativos`
- `{PASTA}` = `{CRIATIVOS}/A## - Mentoria - 9x16/`, `{EDICAO}` = `{PASTA}/Edicao/` e `{ESTADO}` = `{CRIATIVOS}/_estados/_peca_A##.json` (remarketing: `{CRIATIVOS}/RMKT/_estados/_peca_RM0XX.json`)

**Skills de copy por tipo de peça (regra do Rodrigo de 11/11/2026, vale por cima de qualquer outra linha desta skill).** Cada tipo tem a sua geradora e o seu revisor, e as duas são **chamadas de verdade pela ferramenta de skills**, nunca simuladas (lição do RM001 v1):

| Peça | Gera a copy | Ideias de variação | Revisa antes de mostrar |
|---|---|---|---|
| Reel (R) | `copy-social`, tipo Roteiro de Reels | | `revisora` |
| Carrossel (C) | `copy-social`, tipo Carrossel | `carrossel` (os 9 estilos), na Fase 2 | `revisora` |
| Anúncio (A), remarketing (RM) e qualquer peça de conversão | `copy-anuncio` | | `revisor-anuncio` |

Como chamar sem repetir a entrevista: o brief e o ângulo respondem o que cada skill perguntaria (tipo, rede, objetivo, fase do funil, tipo da Mandala, produto), e a `/peca` passa essas respostas junto com a chamada. Das skills geradoras, a `/peca` usa só a geração de texto e as regras de estilo: o que elas fariam depois (salvar `.md` próprio em `entregas/criativos/`, gerar imagem, chamar `criativo-estatico`, criar pastas em `conteudo-social/`) não roda, porque o entregável é o HTML da peça. A `anthropic-skills:revisor-copy` (revisão de página de vendas) saiu da `/peca` em 11/11/2026.

**O conselho, versão 4 (auditoria de 18/11/2026, aprovada pelo Rodrigo; vale para toda trilha).** A medida da peça é o resultado de mercado, não a quantidade de correção. Nenhum roteiro chega ao Rodrigo sem passar pelo caminho de `references/conselho.md`, nesta ordem:
1. **Rodada 0: o resultado primeiro, depois as opções** (seção 3 do conselho). `scripts/peca.py resultados --trilha X` mostra o que as últimas peças deram contra a hipótese delas; peça vencida sem leitura é lida e gravada antes. Depois, de três a cinco opções com as Urgências Ocultas e os Decorados do resumo, o desempenho, os trechos literais da base (`scripts/conselho.py base`), a Mandala e a skill geradora na função de ideias, cada uma com a peça parecida que já rodou e a hipótese. **O Rodrigo escolhe a tese.** O trend do dia não entra.
2. **A primeira versão nasce de uma fala dele** (seção 4): `scripts/conselho.py falas` traz as falas como foram ao ar (R027, R031, R028 e R037 na linha; A39 e A51 no anúncio) e as mais parecidas; a skill geradora dá a estrutura; a redação copia o jeito das falas; a cena do dono vem antes da conta.
3. **A revisão da skill** (`revisora` ou `revisor-anuncio`, pela ferramenta de skills).
4. **A conferência automática da língua do dono** (seção 5): `scripts/conselho.py lingua`, com as regras de `references/lingua-do-dono.json`. Nada "proibido" segue.
5. **Dois avaliadores** (seção 6): o dono leigo cego e o guardião. No Reel, desde 23/11, o guardião vai dentro do árbitro. O painel em sombra e o avaliador de voz e língua saíram em 18/11.
6. **O árbitro decide pelo dado** (seção 7): a peça parecida que já rodou autoriza essa escolha? Dado que desautoriza a escolha principal dá "mais uma volta", nunca vai ao Rodrigo como nota de rodapé.
7. **Teto** (seção 10): no máximo três versões antes do Rodrigo; meta de 60 minutos no carrossel e 90 no Reel e no anúncio, do brief à aprovação.
8. **Hipótese antes de publicar e resultado depois** (seção 12): o script não deixa a peça ir para `programada` sem `hipotese.texto`; o 3º e o 7º dia entram no estado.

**Versão 5 na linha editorial (23/11/2026, mega análise dos Reels; detalhes no topo do conselho e em `regras-da-linha.md`, seção 15).** Os Reels que fazem seguidor mais barato abrem com uma coisa do restaurante do dono, com "seu" ou "sua", e deixam uma decisão na mão dele; os que passaram pelo conselho ficaram no fim do ranking. Por isso, no Reel e no carrossel: a fonte principal são as Sessões Estratégicas (S) e a mentoria (M), pela Urgência Oculta ou pelo Desejo; as falas de referência são R027, R031, R028 e R037 (R018, R039, R033 e R038 nunca são modelo); a pergunta de controle é portão do Reel; e o Reel passa por dois agentes (dono leigo e árbitro).

A nota da régua fica registrada, honesta, mas não é o portão. A correção do Rodrigo é medida secundária (meta de até 1,5 de média). **As regras estão congeladas desde 18/11** (seção 13 do conselho): regra nova de julgamento só com dado de resultado ou no lugar de uma antiga. Eu sou consultor, não executor: discordo com dado, recomendo um caminho e só mostro peça que eu mesmo gravaria.

**O tema vem do negócio, não do trend (17/11/2026).** "Trending é algo passageiro; o meu negócio é o tema real e principal." Os trends do dia não entram no ângulo de nenhuma peça. Notícia só quando o papel da peça nas Diretrizes é notícia ou quando o Rodrigo pedir, sempre como porta para a linha principal (custo, ficha técnica, margem, preço, cardápio, compra, caixa, equipe, canal, salário do dono, lucro operacional). **Na linha editorial, desde 23/11/2026, o tema sai das Urgências Ocultas e dos Desejos dos donos, com as gravações das Sessões Estratégicas e da mentoria como fonte principal**; no Reel, notícia só quando muda a rotina da cozinha dele com data e vira uma decisão dele (6x1, escala), nunca a campanha ou o imposto da empresa de outro.

**Bases do método (Venda Todo Santo Dia).** O que as skills de método carregam entra como referência, lida na fase do roteiro: `.claude/skills/mandala-de-anuncios/SKILL.md` (os 18 tipos e os 3 extras, com os nomes oficiais; obrigatória no anúncio e na diferenciação do Reel e do carrossel), `.claude/skills/anuncios-video/SKILL.md` (estrutura, tempos e direção do anúncio em vídeo), `.claude/skills/conteudo/SKILL.md` (formatos de Reels e carrosséis, ganchos que funcionam e os que são clichê), `.claude/skills/elementos-literarios/SKILL.md` (1 a 3 elementos por peça, nunca mais), `.claude/rules/copy/checklist-light-copy.md` (os 12 itens, frase por frase) e a `revisora` com o Manual da Copy, sempre, antes de mostrar. O `resumo-produto.md` do produto ativo traz Quadro, Furadeira, Decorados e Urgências Ocultas: o gancho e o Decorado em dinheiro saem de lá.

---

## Passo 0. Código, pasta e estado

1. **Código.** Vem da mensagem (R035, C012, A58). Sem código: rodar `{PY} {SKILL}/scripts/peca.py proximo` e perguntar, com opções numeradas, se é o próximo Reel, o próximo carrossel ou o próximo anúncio (mostrando o código que cada um receberia).
2. **Trilha pela letra.** R = Reel, C = carrossel, A = anúncio em vídeo do Dono 14% e RM = remarketing do Dono 14% (as trilhas estão abaixo; RM começa com R, então o código RM001 nunca é Reel). Letra desconhecida: perguntar.
3. **Produto ativo.** R e C pedem `linha-editorial`; A e RM pedem `dono-14`. Se `meus-produtos/.ativo` estiver em outro, trocar com `/produto-trocar` antes de seguir (avisar em uma linha).
4. **Estado.** Rodar `{PY} {SKILL}/scripts/peca.py estado R035`. Ele devolve a pasta (se existir), o que há dentro (roteiro, capa, telas, bruto, editado, publicado) e o `_peca_R035.json` (se existir), mais a fase que os arquivos sugerem. Decidir onde entrar:

| O que o estado mostra | Onde entrar |
|---|---|
| Sem pasta e sem estado | Fase 1 (peça nova) |
| Roteiro em andamento ou aprovado, sem bruto | Fase 2 ou 3, no ponto que o estado registra; se já aprovado, Fase 4 (lembrar o que falta gravar) |
| Bruto na pasta, sem editado | Fase 5 |
| Editado na pasta, sem publicação registrada | Fase 6 |
| Carrossel com HTML e sem lâminas em PNG (`roteiro`) | Trilha C, Fase 3 ou 4, no ponto que o estado registra |
| Carrossel com as lâminas em PNG (`produzida`), sem publicação registrada | Trilha C, Fase 5 |
| Anúncio: as mesmas leituras do Reel (roteiro, gravado, editado, programado), nas fases da trilha A | Trilha A, Fases 3 a 7 |
| Publicação registrada, pasta ainda fora de `Publicados/` | Fase 7 |
| Pasta em `Publicados/` | Dizer que a peça já saiu e perguntar o que ele quer (reler números, reeditar, nada) |

Se os arquivos e o estado discordarem (ex.: estado diz "roteiro" e há um bruto), os arquivos mandam: avisar em uma linha e seguir pela fase dos arquivos.

5. **Retomada.** Ao entrar em fase posterior à primeira, abrir com um resumo de três linhas: o que a peça é (gancho em uma frase), em que fase está e o que vem agora. Sem repetir perguntas já respondidas.
6. **Nome da conversa.** A conversa se chama `{código} - {dd/mm}`, com a data em que a peça precisa ser publicada (ex.: `R035 - 11/11`; no anúncio, o primeiro dia do teste). Assim que a data for conhecida (vem do brief na Fase 1, ou do estado numa retomada), renomear com `mcp__ccd_session_mgmt__set_session_title` (`session_id` `self`). **Sem data** (peça fora das Diretrizes, anúncio sem briefing, teste sem dia marcado): perguntar ao Rodrigo a data, em uma pergunta, antes de renomear; se ele ainda não souber, nomear `{código} - data a definir` e renomear quando a data entrar. Fora do app do Claude (CLI, Codex), onde a ferramenta não existe, pular sem avisar. Guardar a data no estado (`--set publicacao.data=...`).

---

## Trilha R. Reel

### Fase 1. Brief (`🔍 Próximo passo: ler o brief do R0XX e os últimos Reels publicados (1 passo). Tempo estimado: cerca de 20 segundos.`)

1. Rodar `{PY} {SKILL}/scripts/peca.py brief R035`. Ele procura a peça no arquivo de Diretrizes do mês (`entregas/conteudo-social/Diretrizes_Editoracao_*.html`, o mais recente) e devolve: dia e hora, formato (descoberta, aula, notícia), título, gancho, detalhe, fonte e tipo de capa, mais as peças vizinhas no calendário (para a regra da grade) e os Reels já publicados nos últimos dois meses, com a cor da legenda de cada um.
2. Se a peça não estiver nas Diretrizes (código fora do mês, peça extra), perguntar em uma mensagem: qual é o papel dela (descoberta de segunda, quarta ou sexta, notícia; aula só se o Rodrigo pedir, a de quarta acabou em 14/11/2026) e qual a data. O resto o debate resolve.
3. Ler, da base de conhecimento, só o que o brief aponta: `meus-produtos/linha-editorial/base-conhecimento/ganchos-consolidados.md` (a seção do gancho citado) e, quando a fonte for a Sessão, `perguntas-da-sessao.md`. Não ler a base inteira.
3.1. **Quando é feito (11/11/2026) e de onde vem o tema (17/11 e 23/11/2026).** O Reel é feito na véspera da publicação. O tema sai de uma Urgência Oculta ou de um Desejo, com um trecho de Sessão Estratégica ou de mentoria; os trends do dia não são lidos. Só quando o papel do dia é notícia, buscar o fato do setor das últimas 48 horas, com fonte primária, e só se ele muda a rotina da cozinha do dono com data e vira uma decisão dele. Se o brief trouxer trend, notícia sobre a empresa de outro ou território saturado, dizer em uma linha que o tema vai sair de uma Sessão ou da mentoria na Fase 2 (o dia e o papel ficam). Regras em `regras-da-linha.md`, seções 4.1 e 15.
4. Mostrar o brief em até oito linhas (papel do dia, gancho, de onde vem, capa prevista, data e hora) e seguir direto para a Fase 2. Não pedir confirmação do brief: ele já foi aprovado na sessão de planejamento. Se algo nele contrariar `regras-da-linha.md` (tema fora do domínio, "13" solto, caso de cliente sem autorização), apontar antes de propor ângulos.

Criar a pasta da peça e gravar o estado de uma vez: `{PY} {SKILL}/scripts/peca.py estado R035 --nome NomeEmCamelCase --fase brief --brief`. O nome provisório sai do título do brief, em CamelCase sem espaços (ex.: `QuantoValeOClienteQueVolta`); se o ângulo escolhido mudar o nome, renomear na Fase 3 com `--renomear NovoNome` (o estado e o roteiro ficam dentro da pasta, nada se perde). O brief fica gravado dentro do estado.

### Fase 2. As opções da linha principal (`🔍 Próximo passo: montar as opções do R0XX com a Mandala, o desempenho e a base (1 passo). Tempo estimado: 2 a 3 minutos.`)

0. **O resultado primeiro:** `{PY} {SKILL}/scripts/peca.py resultados --trilha R`. Reel publicado há 3 ou 7 dias sem leitura é lido (relatório diário do perfil e tela de insights do post) e gravado no estado dele antes de seguir. A primeira linha para o Rodrigo é o que os três últimos Reels deram contra a hipótese deles.
1. Montar a rodada 0 pela seção 3 de `references/conselho.md`: `{PY} {SKILL}/scripts/conselho.py fontes --trilha R` (o que ler e de quando é), as Urgências Ocultas, os Desejos e os Decorados do `resumo-produto.md` da linha, a mega análise mais recente (ranking, referências e anti-referências) e o relatório diário do perfil, `conselho.py base --tema "..." --fontes S,M` para os trechos das Sessões e da mentoria (sem trecho S ou M, a opção não entra) e a `copy-social` (pela ferramenta de skills, tipo Roteiro de Reels) só para as ideias de ângulo.
2. Propor **de três a cinco opções**, cada uma nas sete linhas do conselho (território e Mandala, Urgência Oculta, tese, cena com o trecho da base e o código, o Reel parecido que já rodou e o custo por seguidor dele, a hipótese, o pedido do fim), mais a primeira frase falada (uma pessoa ou um objeto do restaurante dele, com "seu" ou "sua", no presente; nunca a frase de outro dono), a decisão que ele toma nesta semana e o que o Rodrigo precisa ter (foto, objeto, número conferido). Nenhum caso inventado.
3. Conferir cada opção contra os publicados que o brief trouxe e contra a pergunta de controle (`regras-da-linha.md`, seção 15): forma de filtro diferente do Reel anterior, território fora dos saturados, tema e gancho que a linha não usou nos últimos dois meses, capa que obedece à grade. Opção que falha na pergunta de controle não entra (vira sugestão de carrossel).
4. Recomendar uma, com o dado em uma frase. Perguntar qual ele quer (opções numeradas, mais "misturar" e "outro caminho"). **Quem escolhe a tese é ele.**
4.1. **A dona (23/11/2026).** Antes de propor, ver no estado dos dois Reels anteriores quem estava no centro da cena (`protagonista`). Se nenhum dos dois teve a dona, as opções deste Reel saem de donas reais da base, a cena é dela e a tag vira "DONO E DONA DE RESTAURANTE" (`regras-da-linha.md`, seção 3.1). Dizer isso ao Rodrigo em uma linha junto com as opções.
5. Iterar o que ele pedir. Quando ele escolher, gravar o estado: fase `angulo`, com `--set protagonista=dona` ou `dono`, o ângulo, a Urgência Oculta, o tipo da Mandala, o código do trecho da base e a hipótese (`--set hipotese.texto="..." --set hipotese.metrica=custo_por_seguidor --set hipotese.alvo=0.60`).

Pergunta de apoio, só se o brief não responder: a peça tem conta para conferir na tela, tem print de notícia, ou é só rosto? A resposta decide se a Fase 3 gera telas.

### Fase 3. Roteiro, nota, capa e telas (`🔍 Próximo passo: escrever o roteiro do R0XX com nota, legenda, capa e textos do YouTube (4 passos). Tempo estimado: 3 a 5 minutos.`)

**Passo 1/4, o roteiro.** A pasta `{PASTA}` existe desde a Fase 1 (se o nome mudou com o ângulo, renomear antes com `peca.py estado R0XX --renomear NovoNome`). Escrever nela `Reels_0XX_NomeEmCamelCase.html` pela anatomia de `references/roteiro-reel.md`: copiar a estrutura do gabarito (R019 em `Publicados/`) e os blocos de gravação e edição do último Reel publicado, nunca inventar layout. O roteiro traz: cabeçalho `.meta` (formato, tipo, duração estimada em palavras e segundos, publicação, objetivo, pilar, CTA, de onde vem), bloco `.nota` com a tabela dos sete critérios, seção 1 com a tabela Tempo / Fala / Câmera / Texto na tela (texto na tela só nos quatro casos da régua, ancorado na palavra falada), bloco de gravação, bloco de plano de edição (nos campos que a `/reels-editar` usa), seção 2 teleprompter, seção 3 legenda, seção 4 capa, seção 5 YouTube, seção 6 pendências.

**Passo 2/4, a copy, a revisão e o conselho** (`references/conselho.md`, seções 4 a 7, nesta ordem):
1. `{PY} {SKILL}/scripts/conselho.py falas --trilha R --tema "..."`: ler as quatro falas de referência (R027, R031, R028 e R037) e as três publicadas mais parecidas antes de escrever. O trecho da Sessão ou da mentoria vira cena em segunda pessoa, no presente, no restaurante de quem assiste.
2. A skill `copy-social` (via Skill tool, tipo Roteiro de Reels, formato Padrão, rede Instagram, objetivo pelo papel do dia: descoberta = atrair seguidores, notícia = engajar) dá a estrutura (blocos, tempos, filtro, pedido do fim); a fala, a legenda, o título e a descrição são escritos no jeito das falas lidas e encaixados na tabela do roteiro.
3. A skill `revisora` (via Skill tool), com o Manual da Copy; o que ela apontar é corrigido direto.
4. Gravar a fala em texto puro na pasta de rascunho e rodar `conselho.py lingua {arquivo} --trilha R`. Nenhum "proibido" segue. Conferir também as travas de `regras-da-linha.md` que não são troca de palavra (margem só com custo variável, número exato na tela, fonte conferida).
5. O dono leigo cego, depois o árbitro, que leva a lista do guardião e o portão do Reel (conselho, seções 6 e 7: a pergunta de controle, a cena de Sessão ou mentoria e os cinco padrões do fim do ranking), com a saída de `peca.py resultados --trilha R` e a mega análise mais recente; aplicar o que ele decidir. Só segue com o veredito "vai ao Rodrigo". Teto de três versões e meta de 90 minutos do brief à aprovação (seção 10 do conselho): na terceira versão sem liberar, vai a ele como "o conselho travou aqui".
6. Dar a nota com honestidade pela régua: o que perde ponto fica escrito na coluna "por quê".

**Passo 3/4, capa e telas.**
- Capa: `{EDICAO}/_CAPA_R0XX_Nome.html` (o desenho e as telas da aula ficam em `{EDICAO}`; só o PNG exportado vai para `{PASTA}`) no padrão do R032 (artboard 1080 x 1920, tag a y 330, texto entre y 330 e 1248, zonas seguras ligáveis, botão que baixa o PNG). Tipo pela grade (rosto ou número) conferida com as vizinhas do brief; fundo diferente da capa anterior; headline com sujeito ou frase literal da fala; número que está no vídeo. Capa de rosto fica com um espaço reservado para o quadro do vídeo, que entra na Fase 5, depois da cor (desde 19/11/2026 a capa é um quadro do fim da própria gravação, não uma foto à parte). Capa de número já sai pronta: exportar `CAPA_R0XX_Nome.png` na pasta.
- Aula (só quando o Rodrigo pedir; desde 14/11/2026 a quarta é Reel de descoberta): também `_CAPA_R0XX_Nome_YouTube.html` em 1920 x 1080 (painel de texto de um lado, a mesma foto de gesto do outro) e, se a aula tem conta, `_TELA_R0XX_Nome.html` com a seção 1.1 frase por frase (fala, cena, clique), que o `telas.py` da edição lê.
- Reel com cartão animado (contador, preço que cai, conta que monta, grade, régua, veredito): descrever no plano de edição o efeito, a palavra em que entra e o número exato. Efeito inédito é construído e provado em vídeo de teste antes da gravação, pela `/reels-editar`.

**Passo 4/4, mostrar.** Entregar o roteiro com `SendUserFile` (o HTML abre no navegador) e, no chat, o que a seção 9 do conselho manda (a tese escolhida e a linha de fio, a hipótese, o trecho da base que sustenta a cena, o dado que autoriza a peça, o veredito do árbitro, o que ele recusou, onde eu discordei), a nota com os três pontos mais fracos e o teleprompter inteiro em texto corrido. Perguntar:

```
1. Aprovar o roteiro
2. Quero ajustar algo
```

Ajuste pedido é cirúrgico: muda só o trecho, refaz a nota, mostra o que mudou. Abaixo de 8,0 a skill reescreve antes de mostrar; de 8,0 a 8,9 mostra e aponta o que ajustaria; 9,0 ou mais grava como está.

Com a aprovação, gravar o estado: fase `roteiro_aprovado`, com nota, duração estimada, cor da legenda, tipo de capa, a lista do que falta (bruto, foto da capa, print), `conselho.versao=4`, `conselho.versoes_mostradas`, `conselho.intervencoes_rodrigo` e, se ele corrigiu algo de gosto, `conselho.correcoes` (seção 13 do conselho).

### Fase 4. Pausa para a gravação

Uma mensagem só, e esperar:

- O que gravar: orientação (vertical; aula também na horizontal), enquadramento (espaço acima da cabeça para o título dos 3 segundos; de mais longe se houver veredito em tela cheia), e a regra de erro (respira e repete a frase inteira; fica a última tentativa completa).
- Antes de gravar, conferir se o som está vindo da lapela (do R038 ao R040 a lapela não funcionou e o áudio saiu do celular, com eco; a edição trata com o tirar eco, mas o som da lapela é sempre melhor).
- A capa sai do próprio vídeo (19/11/2026): no fim do take, sem cortar a gravação, segurar de três a cinco poses de dois segundos cada, olhando para a lente (expressão combinada com o gancho, gesto ligado ao número ou o objeto da peça na mão, mãos fora da zona do texto). Não precisa de foto à parte.
- O que mandar além do vídeo: o print da notícia quando o Reel tiver prova.
- Onde salvar: `{PASTA}` (caminho absoluto, texto copiável), e avisar com "gravei". Na edição, o bruto é movido sozinho para `{EDICAO}`.

Nada mais acontece até ele voltar. Se ele voltar com ajuste no roteiro, voltar à Fase 3 (o estado continua `roteiro_aprovado` até a nova aprovação).

### Fase 5. Edição (`🔍 Próximo passo: editar o R0XX do bruto ao vídeo final (6 passos). Tempo estimado: 4 a 6 minutos.`)

1. Confirmar que o bruto está na pasta (`peca.py estado`). Se não estiver, dizer o que falta e parar. Com o bruto lá e a fase registrada ainda em `roteiro_aprovado`, gravar `--fase gravada` (o Admin marca a gravação feita).
2. **Cor, legenda e capa, nesta ordem (pedido do Rodrigo de 19/11/2026).** A capa é um quadro do fim do próprio vídeo, por isso ela só é escolhida depois da cor. Antes, rodar o Passo 1 da `reels-editar` (`preparar.py`, transcrição e enquadramento). Depois, uma escolha por mensagem:
   1. **Cor:** `{PY} .claude/skills/reels-editar/scripts/folhas.py "{PASTA}" cores --t {segundo de rosto}` gera `_CORES_R0XX.jpg` com oito versões do mesmo quadro (bruto, padrão atual, mais frio, mais quente, mais claro, sóbrio, mais vivo, cor medida no rosto). Mandar com SendUserFile e perguntar o número.
   2. **Legenda:** `folhas.py "{PASTA}" legendas --frase "{a frase mais forte da fala}" --chave "{o trecho-chave}" --cor {a cor escolhida} --anterior {estilo:cor do Reel anterior}` gera `_LEGENDAS_R0XX.jpg` com doze combinações de estilo e cor, já sobre a cor escolhida. São dez estilos: contorno, caixa escura, marca-texto, pop, faixa, suave, neon, uma palavra por vez, frase que aparece e sombra dura. Pelo menos metade das opções tem que ser de estilos que a linha não usou nos últimos cinco Reels (do R030 ao R039 só saíram caixa, contorno e pop). Perguntar o número.
   3. **Capa:** `folhas.py "{PASTA}" capa --cor {a cor escolhida}` gera `_CAPAS_R0XX.jpg` com oito quadros dos últimos segundos do vídeo, já na cor escolhida. Ele escolhe o número; `folhas.py "{PASTA}" capa --t {segundo} --cor {cor} --salvar` grava `R0XX_foto_capa.jpg`, que entra no `_CAPA_R0XX_*.html`. Exportar `CAPA_R0XX_Nome.png` (e a do YouTube, na aula), mostrar e pedir o ok em uma pergunta. Como a capa já sai do vídeo com a mesma cor, não há ajuste de cor da foto.
   As folhas e a `R0XX_foto_capa.jpg` nascem em `{EDICAO}`; o PNG da capa aprovada é exportado em `{PASTA}`. Gravar as três escolhas no `{EDICAO}/_edicao_R0XX.json` (`cor`, `cor_ajuste`, `legenda_estilo`, `cor_legenda`) e no estado.
3. Seguir com a skill `reels-editar` (via Skill tool) como sub-skill, a partir do Passo 2: ela suprime o próprio `🔍` e segue com `⏳ Passo X/6`, sem repetir as folhas de cor e de legenda, que já foram escolhidas. Ela faz a tabela de takes para aprovação, **o mockup dos motions** (`_MOTIONS_R0XX.jpg`: título e cada cartão no quadro real em que entram, com a legenda daquele instante; regra do Rodrigo de 19/11/2026, nada é renderizado antes de ele aprovar) e o resumo da edição para aprovação, a render, a conferência (quadros, zonas, volume e respiração um a um) e entrega o `R0XX_editado.mp4` com a prévia leve. Toda aprovação dela é feita com o Rodrigo, aqui na conversa.
4. Depois do vídeo aprovado, atualizar o HTML do roteiro: a duração real no `.meta` e o bloco `id="versao-publicada"` com a fala como foi gravada (a transcrição corrigida da edição), que é a fonte do que foi ao ar. A forma do documento não muda.
5. Gravar o estado: fase `editada`, com duração real, nome do arquivo final e cor da legenda usada.
6. **Limpeza, depois da aprovação do vídeo** (pedido do Rodrigo de 05/11/2026: na pasta ficam só o original e a versão final aprovada, mais o que a peça precisa para ser republicada ou reeditada). Rodar `{PY} {SKILL}/scripts/peca.py limpar R0XX --trabalho` (sem apagar: ele lista), mostrar em uma mensagem o que sai (versões anteriores, prévias, testes, prévias de capa, cópias de transcrição e a pasta de trabalho da edição no computador) e o que fica (bruto, vídeo final, roteiro, capa e telas, legenda, o `_edicao` para reedição e as fotos), mais o que ainda estiver na raiz e vai para `{EDICAO}` (na raiz ficam só os três arquivos), e, com o ok dele, rodar de novo com `--apagar --trabalho`. Registrar no estado `--set edicao.limpeza=true`.

### Fase 6. Publicação (`🔍 Próximo passo: programar o R0XX no YouTube, no Instagram e no Facebook (5 passos). Tempo estimado: 6 a 10 minutos.`)

1. Data e hora vêm do brief (padrão 13h30; nunca entre 17h e 21h). Conferir a linha da grade com as duas peças anteriores e a seguinte: se a regra quebrar, trocar a capa, não a data.
2. Acionar a skill `publicar-reel` (via Skill tool) como sub-skill, passando o código e a data. Ela mostra a ficha 🛡️ única, programa o YouTube pela API, e conduz o Planner no Chrome, onde o Rodrigo escolhe o vídeo e a capa. Nenhuma legenda é reescrita aqui: o texto que vai ao ar é o da seção 3 do HTML.
3. Gravar o estado: fase `programada`, com data, hora, link do YouTube e os canais.

### Fase 7. Fechamento (`⏳ Passo 1/1: fechar a peça.`)

1. Rodar `{PY} {SKILL}/scripts/peca.py fechar R0XX` (só lista: o tamanho da `{EDICAO}` e o destino) e perguntar, numa pergunta só, se pode mandar `{EDICAO}` para a lixeira e mover `{PASTA}` para `{REELS}/Publicados/`. Com o ok, `peca.py fechar R0XX --confirmar`: ele recusa se a publicação não estiver registrada no estado (fase `programada` ou `publicada`), manda `{EDICAO}` inteira para a lixeira (dá para restaurar de lá) e move a pasta, que fica só com os três arquivos. O estado continua em `_estados/`.
2. Registrar a peça no catálogo de temas (memória `linha-editorial-temas-e-saturacao`: código, tema, família, data) e, se a peça trouxe lição nova de roteiro, capa ou edição, na memória correspondente.
3. Gravar o estado: fase `publicada`.
4. Encerrar com três linhas: o que saiu e quando, a hipótese e as datas de leitura (3º e 7º dia; turbinado acima de R$ 1,30 por seguidor no 3º dia pausa; abaixo de R$ 0,70 com 48 h e R$ 15 segue com R$ 10 por dia, sem corte no 5º dia) e a próxima peça do calendário com o código para abrir a próxima conversa.
5. **A leitura do 3º e do 7º dia** é gravada no estado desta peça (`peca.py estado R0XX --set resultado.d3='{...}'`, depois `resultado.d7`, `resultado.bateu` e `resultado.licao`; seção 12 do conselho), na conversa que o Rodrigo abrir para isso ou na rodada 0 da próxima peça, o que vier primeiro.

```
✅ Concluído: R0XX publicado para {dia} às {hora}. Caminho: meus-produtos/linha-editorial/entregas/reels/Publicados/R0XX - Nome/.
```

Mais o caminho absoluto em texto copiável (regra 4a do CLAUDE.md).

---

## Trilha C. Carrossel

Carrossel da Linha Editorial: terça, quinta, sábado e domingo às 16h, didático, um assunto só, oito lâminas, medido por salvamento. Não tem gravação: o que o Reel resolve na pausa e na edição, o carrossel resolve na produção (fundos e lâminas), sem depender do Rodrigo. Nunca é turbinado. Anatomia do HTML e nomes de arquivo em `references/roteiro-carrossel.md`; nota pela `{CARROSSEIS}/REGUA-NOTA-CARROSSEIS.md`.

### Fase 1. Brief (`🔍 Próximo passo: ler o brief do C### e os últimos carrosséis (1 passo). Tempo estimado: cerca de 20 segundos.`)

1. Rodar `{PY} {SKILL}/scripts/peca.py brief C012`. Para carrossel, além da linha das Diretrizes e das vizinhas na grade (carrossel conta como capa de número), ele devolve os carrosséis recentes com o **layout** de cada um (o nome que fica no comentário do CSS, ex.: "etiqueta de cozinha", "placar de duas colunas") e o texto da capa, para a rotação não repetir.
2. Peça fora das Diretrizes: perguntar o assunto e a data em uma mensagem. O horário é 16h.
3. Ler, da base de conhecimento, só o que o brief aponta (uma aula já publicada, uma seção de `ganchos-consolidados.md`, uma notícia com fonte). Carrossel que nasce de aula de quarta (ex.: "Aula R032") lê a seção 1 do roteiro daquela aula: a conta que o carrossel vai desdobrar em lâminas já está lá.
3.1. **Quando é feito (11/11/2026) e de onde vem o tema (17/11/2026).** O carrossel é feito no dia da publicação. O tema é o da linha principal; os trends do dia não são lidos. Só quando o papel do dia é notícia, buscar o fato do setor das últimas 48 horas, com fonte primária, como porta para um território da linha principal; dado esperado que ainda não saiu não segura a peça. Regra em `regras-da-linha.md`, seção 4.1.
4. Mostrar o brief em até oito linhas e seguir para a Fase 2.

Criar a pasta e gravar o estado: `{PY} {SKILL}/scripts/peca.py estado C012 --nome NomeEmCamelCase --fase brief --brief`.

### Fase 2. Caminhos (`🔍 Próximo passo: montar os caminhos do C### com a Mandala, o desempenho e a base (1 passo). Tempo estimado: 2 a 3 minutos.`)

0. **O resultado e a tese primeiro (conselho, seção 3).** Antes do formato, `{PY} {SKILL}/scripts/peca.py resultados --trilha C` (carrossel vencido sem leitura é lido e gravado antes) e a rodada 0: `{PY} {SKILL}/scripts/conselho.py fontes --trilha C`, as Urgências Ocultas e os Decorados do resumo da linha, o relatório diário do perfil (o que deu salvamento), `conselho.py base --tema "..." --fontes S,M` (Sessões e mentoria primeiro) e a Mandala. Cada caminho do item 2 carrega também o território da linha principal, a Urgência Oculta, a tese em uma frase, o trecho da base com o código, o carrossel parecido que já rodou com os salvamentos dele e a hipótese. Quem escolhe é o Rodrigo.

1. **Antes de propor, ler a sequência recente** que o brief traz: os últimos carrosséis postados e programados, com o layout, se tiveram foto, a linha e o tom de cada um. O Rodrigo quer **repertório de formatos**, não um padrão (05/11/2026): o que decide o formato da peça nova é o que está em volta dela na grade. Três seguidos sem foto pedem foto; três com foto pedem um sem; layout, linha e tom não repetem os três últimos.
1.1. **Ideias de variação pela skill `carrossel` (regra de 11/11/2026).** Acionar a skill `carrossel` (via Skill tool) só para gerar ideias: o tema do brief entra como assunto, e o que ela devolve é, para cada um dos 9 estilos (Nunca, Sempre, Odeio, Erros, Amo, Ninguém Conta, Notícia da semana, Curiosidade, Editorial), o texto da capa e a ideia que as lâminas desdobrariam. A entrevista, os slides finais, os prompts de imagem, a legenda e as pastas dela não rodam aqui. Os três caminhos do item 2 saem dessas ideias, com o estilo de cada um escrito, e o estilo não repete o dos três últimos carrosséis.
2. Propor **três caminhos, de três formatos diferentes entre si** (ex.: um com fotos do Gemini e recibo por cima, um tipográfico em blocos de cor, um jogo de pergunta e resposta), cada um em cinco linhas: o texto da capa (lâmina 1, com o filtro), a ideia que as oito lâminas desdobram, o que vale salvar (a conta, a régua, a lista), o layout (um nome novo, diferente dos três últimos) e o fundo (fotos do Gemini, só tipografia e cor, foto real do Rodrigo na capa). Os formatos já usados estão na memória `carrossel-layouts-variar` e no comentário de layout de cada HTML.
3. Conferir cada caminho contra a sequência: layout, fundo, linha e tom rotacionando; tema não usado nos últimos dois meses; capa dentro da grade; assunto dentro do domínio.
4. Recomendar um e perguntar qual ele quer (opções numeradas, mais "misturar" e "outro caminho"). Gravar o estado: fase `angulo`, com `--set estilo=... --set layout=... --set fundo=... --set linha=... --set tom=...`, que é o que o brief das próximas peças lê, e a hipótese (`--set hipotese.texto="..." --set hipotese.metrica=salvamentos --set hipotese.alvo=8`).

### Fase 3. Lâminas, legenda e nota (`🔍 Próximo passo: escrever o C### em HTML com as 8 lâminas, a legenda e a nota (3 passos). Tempo estimado: 3 a 5 minutos.`)

**Passo 1/3, o HTML.** Escrever `{PASTA}/Carrossel_###_Nome.html` pela anatomia de `references/roteiro-carrossel.md`: copiar o esqueleto de um carrossel recente (variáveis de cor, `.s` de 1080 x 1350, `.pg` com X/X, `.chip`, `body.solo` e o script do `?s=`), dar nome ao layout no comentário do CSS, e escrever as oito lâminas: capa full-bleed com "DONO DE RESTAURANTE" e pouca palavra; lâminas 2 a 7 com **uma ideia cada** e uma frase que puxa a próxima; lâmina 8 com "salva" e a pergunta de uma palavra. Números exatos, com separador; nada abaixo do bloco inferior quando houver foto. O bloco `.ficha` no topo do HTML (escondido no modo solo) guarda o brief, a nota com a tabela dos sete critérios, a legenda e os prompts de fundo. A legenda vai também em `legenda.txt`, que é o que a publicação envia.

**Passo 2/3, a copy, a revisão e o conselho** (`references/conselho.md`, seções 4 a 7, nesta ordem):
1. `{PY} {SKILL}/scripts/conselho.py falas --trilha C --tema "..."`: ler as falas de referência (R027, R031, R028 e R037) e as publicadas mais parecidas; a lâmina e a legenda falam como ele fala.
2. A skill `copy-social` (via Skill tool, tipo Carrossel, rede Instagram, objetivo Educar), no estilo da `carrossel` escolhido na Fase 2, dá a estrutura das lâminas; o texto é escrito no jeito das falas.
3. A skill `revisora` (via Skill tool), com o Manual da Copy; o que ela apontar é corrigido direto.
4. Lâminas e legenda em texto puro na pasta de rascunho, `conselho.py lingua {arquivo} --trilha C`. Nenhum "proibido" segue. Travas de `regras-da-linha.md` que não são troca de palavra: margem só com custo variável, nada fora do domínio, nenhum caso inventado.
5. O dono leigo cego e o guardião, depois o árbitro, com a saída de `peca.py resultados --trilha C`. O dono leigo recebe as lâminas na ordem, como seriam passadas. Só segue com o veredito "vai ao Rodrigo". Teto de três versões e meta de 60 minutos do brief à aprovação (seção 10 do conselho).
6. Nota pela régua, com o "por quê" em cada linha; abaixo de 8,0 reescreve antes de mostrar.

**Passo 3/3, mostrar.** Entregar o HTML com `SendUserFile` (abre no navegador com as oito lâminas empilhadas, que é a prévia do texto) e, no chat, o que a seção 9 do conselho manda (com a hipótese e o dado que autoriza a peça), a nota com os três pontos mais fracos e a legenda inteira. Perguntar:

```
1. Aprovar as lâminas
2. Quero ajustar algo
```

Ajuste é cirúrgico. Com a aprovação, gravar o estado: fase `roteiro_aprovado`, com nota, layout, fundo (tipografia ou fotos), pendências (foto real para capa de rosto, número a confirmar), `conselho.versao=4`, `conselho.versoes_mostradas`, `conselho.intervencoes_rodrigo` e `conselho.correcoes`.

### Fase 4. Produção (`🔍 Próximo passo: produzir as lâminas do C### (2 passos). Tempo estimado: {cerca de 30 segundos sem foto | 5 a 8 minutos com fotos do Gemini}.`)

**Passo 1/2, os fundos (só quando o caminho escolhido usa foto).** Foto não é padrão nem exceção: é um dos formatos do repertório, decidido na Fase 2 pela sequência do que já está postado e programado (o C010 v1 foi reprovado em 05/11/2026 porque era o quarto carrossel seguido só em tipografia e cor, depois do 007, 008 e 009: "parecido com o anterior, sinto falta de imagens"). Pelo Claude in Chrome, no Gemini, com a conta rodrigo.haertel@docustoaolucro.com (conferir a conta na tela antes de gerar). Uma conversa só para todas as fotos, para a luz não mudar. Cada prompt do `.ficha`: foto de fundo **sem texto e sem gente**, luz de dia clara, proporção pedida no prompt ("VERTICAL 4:5" para lâmina inteira; horizontal 3:2 para a metade de cima). Baixar e renomear para `Carrossel_###_Nome_fundo_0N.jpg` na pasta. Quando o Chrome barrar o download em série, usar o caminho da memória `carrossel-convencao-arquivo` (abrir a imagem pelo link direto, canvas, área de transferência e salvar pelo PowerShell). Capa com rosto usa foto real do Rodrigo (`Carrossel_###_Nome_foto_capa.jpg`), nunca gerada; se não houver foto adequada na pasta ou no kit, pedir uma a ele em uma mensagem e esperar.

**Passo 2/2, as lâminas.** Rodar `{PY} {SKILL}/scripts/laminas.py "{PASTA}"`: ele abre o HTML no Chrome sem janela, uma lâmina por vez (`?s=N`), grava `Carrossel_###_Nome_01.png` a `_08.png` em 1080 x 1350 e monta a prévia `_previa_###.jpg` (quatro por linha). Abrir a prévia e conferir: todo texto dentro da lâmina, acentos certos, X/X em todas, bloco inferior na mesma altura em todas as lâminas de conteúdo, fonte carregada (Inter, não a fonte do sistema). Problema → corrigir o HTML e rodar de novo.

Mostrar a prévia com `SendUserFile` e perguntar:

```
1. Aprovar e programar
2. Quero ajustar algo
```

Gravar o estado: fase `editada` (lâminas aprovadas), com o número de lâminas e se houve fundo gerado.

### Fase 5. Publicação (`🔍 Próximo passo: programar o C### no Instagram e no Facebook (4 passos). Tempo estimado: 3 a 5 minutos.`)

1. Data e hora do brief (16h; nunca entre 17h e 21h). Conferir a grade: as duas peças anteriores e a seguinte, com o carrossel valendo como capa de número.
2. **Ficha 🛡️ única**, e esperar o "sim": código, dia e hora, oito lâminas (nomes e tamanho total), primeiros 125 caracteres da legenda, tamanho e hashtags, canais (Facebook Rodrigo Haertel e Instagram rodrigohaertel), "Compartilhar no Story do Facebook" ligado, alertas. Reversível até o horário, pelo Planner.
3. Carregar as ferramentas do Chrome em uma chamada `ToolSearch` (`tabs_context_mcp, tabs_create_mcp, navigate, computer, find, read_page, file_upload, javascript_tool, get_page_text, browser_batch`) e seguir o roteiro de `references/roteiro-carrossel.md`, seção "Planner": abrir o calendário, Criar post, conferir "Postar em" com os dois canais, preparar o campo de arquivo (sobrescrever `HTMLInputElement.prototype.click` e `showPicker` para o input de arquivo ficar no DOM sem abrir a janela do Windows), clicar em Adicionar foto/vídeo por JavaScript, achar o input com `find` e subir as lâminas com `file_upload` em ordem (até 10 MB por chamada), conferir a contagem e a ordem na prévia, digitar a legenda de `legenda.txt` pela coordenada e conferir com `javascript_tool`, ligar "Definir data e hora", data pelo calendário e hora nos spinbuttons dos dois canais, conferir, botão azul **Programar**, fechar o aviso de turbinar em "Talvez mais tarde". Nunca "Compartilhar agora" nem "Publicar agora".
4. Confirmar os dois cards no dia e na hora. Gravar o estado: fase `programada`, com data e hora.

Se a aba travar com "Cannot access a chrome-extension:// URL", esperar até um minuto sem recarregar e tentar de novo; se não liberar, pedir ao Rodrigo um clique na aba.

### Fase 6. Fechamento (`⏳ Passo 1/1: fechar a peça.`)

1. Perguntar se pode mover `{PASTA}` para `{CARROSSEIS}/Publicados/`, avisando na mesma pergunta que a prévia `_previa_###.jpg` sai (fica o HTML, as lâminas, os fundos e a legenda). Mover e limpar (`peca.py limpar C### --apagar`) só com o ok.
2. Registrar o carrossel (código, tema, layout, tom) na memória de rotação `carrossel-convencao-arquivo`, e lição nova em `references/regras-da-linha.md` ou na régua.
3. Gravar o estado: fase `publicada`. Encerrar com três linhas: o que sai e quando, a hipótese e as datas de leitura (3º e 7º dia; salvamentos e compartilhamentos do post pela tela de insights; o alcance vem do Story do dia) e a próxima peça do calendário.
4. **A leitura do 3º e do 7º dia** entra no estado desta peça (`resultado.d3`, `resultado.d7`, `resultado.bateu`, `resultado.licao`; seção 12 do conselho).

```
✅ Concluído: C### programado para {dia} às 16h. Caminho: meus-produtos/linha-editorial/entregas/carrosseis/Publicados/Carrossel_###_Nome/.
```

---

## Trilha A. Anúncio em vídeo do Dono 14%

Anúncio de conversão da mentoria: vende a Sessão Estratégica de 30 minutos, para dono de restaurante de R$ 100 mil a R$ 300 mil por mês, em teste de 7 dias a R$ 60 por dia. A espinha é a do Reel (brief, ângulo, roteiro com nota, pausa para a gravação, edição, publicação, fechamento), com três diferenças: o brief vem da leva (não das Diretrizes), a edição carrega motion e tag fixa, e a publicação é uma escrita na conta Meta, que passa pelo gate 🛡️ do CLAUDE.md. Anatomia em `references/roteiro-anuncio.md`; regras em `references/regras-do-anuncio.md`; nota pela `{CRIATIVOS}/REGUA-NOTA-ANUNCIOS.md`.

### Fase 1. Brief (`🔍 Próximo passo: ler o brief do A## e as peças recentes da conta (1 passo). Tempo estimado: cerca de 20 segundos.`)

1. Produto ativo `dono-14`; ler `meus-produtos/dono-14/resumo-produto.md` (o contexto padrão do CLAUDE.md).
2. Rodar `{PY} {SKILL}/scripts/peca.py brief A58`. Ele procura a peça nos `briefing-*.html` da pasta de criativos (o mais recente primeiro) e devolve a linha dela (título, ângulo pela Mandala, gancho e prova, fonte, teste e capa), as outras peças da mesma leva e os **anúncios recentes** (código, título, nota, Mandala, conceito nomeado, inimigo), que servem para não repetir DNA.
3. Sem briefing com o código: perguntar em uma mensagem qual é o ângulo e a prova que ele quer (notícia com fonte, pesquisa dos 482, jornada de 5 a 14, uma ideia da call de copy), e seguir. Não inventar a leva.
4. Ler o cockpit só pela tabela do mapa (`meus-produtos/dono-14/trafego/analise/historico-criativos-a30-a38.html`) e, se existir, a régua de veredito em `meus-produtos/dono-14/trafego/reguas-criativos.md`. Não reler os roteiros antigos inteiros: o brief já trouxe o resumo.
5. Mostrar o brief em até oito linhas e seguir para a Fase 2. Se algo contrariar `regras-do-anuncio.md` (promessa acima do teto, caso de terceiro como filtro, tema fora do domínio, 13 solto), apontar antes.

Criar a pasta e gravar o estado: `{PY} {SKILL}/scripts/peca.py estado A58 --nome "Mentoria - 9x16" --fase brief --brief`.

### Fase 2. As opções da linha principal (`🔍 Próximo passo: montar as opções do A## com a Mandala, o desempenho e a base (1 passo). Tempo estimado: 2 a 3 minutos.`)

0. **O resultado primeiro:** `{PY} {SKILL}/scripts/peca.py resultados --trilha A`. Anúncio com teste vencido sem leitura é lido no caderno do Ultron e no Jarvis e gravado no estado dele antes de seguir.
1. Montar a rodada 0 pela seção 3 de `references/conselho.md`: `{PY} {SKILL}/scripts/conselho.py fontes --trilha A`, as Urgências Ocultas, os Decorados e as objeções do `resumo-produto.md` do Dono 14%, o caderno do Ultron (seções 4 a 7: o que vende, o que não vende, a conferência da próxima peça), `conselho.py base --tema "..."` para os trechos dos donos (objeções e dores) e a `copy-anuncio` (pela ferramenta de skills, fase Conversão ou Remarketing) só para as ideias de ângulo pela Mandala.
2. Propor **de três a cinco opções**, cada uma nas sete linhas do conselho (território e Mandala, Urgência Oculta, tese, cena com o trecho da base e o código, a peça parecida da ficha e o resultado dela, a hipótese em CPL de perfil e cadastros de perfil, o convite com a escassez real na frente), mais a primeira frase falada (QUEM e TAMANHO dentro dela, em segunda pessoa), o mecanismo de prova no corpo (dado com fonte e data, demonstração ou inimigo com virada) e a textura de gravação (gancho em movimento em lugar real, corpo sentado).
3. Conferir cada opção contra os recentes do brief, a seção 6 do caderno do Ultron e a seção 3 de `regras-do-anuncio.md`: DNA de peça aposentada fora (o "de cabeça eu não sei" do A47, o personagem quebrando do A48, o faturamento em terceira pessoa do A50), Mandala que rotaciona, teto de promessa, nada político.
4. Recomendar uma, com o dado em uma frase, e perguntar qual ele quer (opções numeradas, mais "misturar" e "outro caminho"). **Quem escolhe a tese é ele.** Leva com vários ganchos sobre um corpo (padrão A54 a A57) é uma opção quando há prazo e uma notícia forte. Gravar o estado: fase `angulo`, com a tese, a Urgência Oculta, o tipo da Mandala, o código do trecho da base e a hipótese (`--set hipotese.texto="..." --set hipotese.metrica=cpl_perfil --set hipotese.alvo=170`).

### Fase 3. Roteiro, nota, capa e plano de edição (`🔍 Próximo passo: escrever o roteiro do A## com nota, legenda da Meta, capa e plano de edição (4 passos). Tempo estimado: 3 a 5 minutos.`)

**Passo 1/4, o roteiro.** Escrever `{PASTA}/A## - Mentoria - roteiro.html` pela anatomia de `references/roteiro-anuncio.md`, copiando a estrutura do A52: `.meta`, nota, a prova número por número (com a tabela "como está na notícia / como vai na peça" e "o que a peça não diz"), as premissas aplicadas, A legenda da Meta, B headline e descrição, C roteiro em beats com a coluna "Na tela", D capa com os valores em pixel, E direção visual, F locução com contagem, H plano de edição com motion (um bloco por efeito, a palavra de entrada e o número exato; efeito inédito marcado), checagem Light Copy e teto de promessa, "o que o revisor marcou", "como será julgado" e "a leva".

**Passo 2/4, a copy, a revisão e o conselho** (`references/conselho.md`, seções 4 a 7, nesta ordem):
1. `{PY} {SKILL}/scripts/conselho.py falas --trilha A --tema "..."` (ou `--trilha RM`): ler o A39 e o A51 como foram ao ar e as falas publicadas mais parecidas antes de escrever.
2. A skill `copy-anuncio` (via Skill tool), só para a tese escolhida, com o brief respondendo a entrevista dela (produto ativo `dono-14`, perpétuo, Meta Ads, vídeo, fase Conversão, ou Remarketing na trilha RM, tipo da Mandala da tese), dá a estrutura de vídeo e o CTA por fase; as três variações e a geração visual dela não rodam. A locução, a legenda da Meta, a headline e a descrição são escritas no jeito das falas lidas.
3. A peça inteira (roteiro, legenda, headline, capa e tela) passa pela skill `revisor-anuncio` (via Skill tool, com o código da peça e o caminho do HTML): o que é mecânico ela corrige, o resto ela devolve como decisão com a correção escrita, e essas decisões vão para "o que o revisor marcou e não corrigiu" no HTML. As dez conferências da seção 4 de `roteiro-anuncio.md`, uma a uma.
4. A locução e a legenda em texto puro na pasta de rascunho, `conselho.py lingua {arquivo} --trilha A` (ou `RM`). Nenhum "proibido" segue.
5. O dono leigo cego e o guardião numa mensagem só, depois o árbitro, que lê o caderno do Ultron e a saída de `peca.py resultados --trilha A`; aplicar o que ele decidir. Só segue com o veredito "vai ao Rodrigo". Teto de três versões e meta de 90 minutos do brief à aprovação (seção 10 do conselho): o gargalo do anúncio é peça nova no ar, não roteiro mais polido.

Os inegociáveis do anúncio são os da seção 11 do conselho; o resto das regras é ferramenta, usada quando serve ao fio. A nota do `revisor-anuncio` pela `REGUA-NOTA-ANUNCIOS.md` fica registrada, sem inflar: nota de 9 ou mais só com os três testes aprovados (o Rodrigo não grava anúncio abaixo de 9; regra de 11/11/2026). A diferenciação compara anúncio só com anúncio, e remarketing só com os RMs do mesmo conjunto; entre A## e RM a repetição é livre. Reprovação do Rodrigo vira lição em `regras-do-revisor.md` do produto, como a `revisor-anuncio` pede.

**Passo 3/4, a capa e o efeito novo.**
- Capa: `_CAPA_A##_Nome.html` **no mesmo padrão das capas dos Reels** (molde: `_CAPA_R040_*.html`; regra do Rodrigo de 19/11/2026, no A57: "as capas dos Reels são muito melhores"). 1080 x 1920, tag pílula verde DONO DE RESTAURANTE em y 330, título curto em duas linhas logo abaixo (até y 630, acima da cabeça), Inter Black, a primeira linha em manteiga ou verde e a segunda em terracota, sombra escura descendo do topo só atrás do título, foto do quadro do fim do vídeo embaixo, sem bloco de cor sobre o rosto. Base escura ou creme, alternando com a capa anterior. Headline com sujeito ou frase literal da fala, com número que está no vídeo. A foto entra na Fase 5. O padrão antigo dos anúncios (linha branca e resposta em amarelo `#f2c14e` sobre degradê verde embaixo) está aposentado.
- Efeito de tela que ainda não existe no motor da `/reels-editar`: anotar no plano de edição e, antes da gravação, construir e provar em `_teste_motion_A##.mp4` com um bruto antigo, pela `/reels-editar` (sub-skill). Sem aprovação do visual, o roteiro não vai para gravação.

**Passo 4/4, mostrar.** `SendUserFile` com o HTML e, no chat, o que a seção 9 do conselho manda (a tese escolhida e a linha de fio, a hipótese, o trecho da base que sustenta a cena, o dado que autoriza a peça, o veredito do árbitro, o que ele recusou, onde eu discordei), a nota com os três pontos mais fracos, "o que o revisor marcou e não corrigiu" e a locução inteira em texto corrido (com a contagem de palavras e os dois tempos, a 2,2 e a 2,24 palavras por segundo). Perguntar:

```
1. Aprovar o roteiro
2. Quero ajustar algo
```

Ajuste é cirúrgico (versão N registrada no cabeçalho, com data). Ao tirar uma frase, conferir capa, título dos 3 s, headline e legenda na mesma hora. Com a aprovação, gravar o estado: fase `roteiro_aprovado`, com nota, Mandala, duração estimada, cor da legenda, pendências (dado a confirmar, foto, efeito a construir), `conselho.versao=4`, `conselho.versoes_mostradas`, `conselho.intervencoes_rodrigo` e `conselho.correcoes`.

### Fase 4. Pausa para a gravação

Uma mensagem só, e esperar:

- Onde e como: lugar real (salão, entrada ou calçada de restaurante); gancho andando, câmera acompanhando, olhar direto, sem zoom; da cena em diante sentado, câmera parada, rosto cheio. Espaço acima da cabeça e ao redor dos ombros. Errou, respira e repete a frase inteira. Lapela com folga para não saturar. Se ele quiser, cronometrar a locução antes.
- As fotos da capa, no mesmo lugar, logo depois do take: seis a oito, a expressão combinada com a capa (sério e olhar direto para notícia ruim), mãos fora da zona do texto, microfone fora do quadro.
- O print da notícia, quando houver prova em página real.
- Onde salvar: `{PASTA}` (caminho absoluto, texto copiável), com o código na frente do nome do vídeo, e avisar com "gravei".

Nada mais acontece até ele voltar.

### Fase 5. Edição (`🔍 Próximo passo: editar o A## do bruto ao vídeo final (6 passos). Tempo estimado: 4 a 6 minutos.`)

1. Confirmar o bruto na pasta (`peca.py estado`). Mesma ordem do Reel (19/11/2026): cor, legenda e só depois a capa, escolhida entre os quadros do fim do vídeo já na cor escolhida (`folhas.py` com `cores`, `legendas` e `capa`, ver a Fase 5 da trilha R). Exportar `CAPA_A##_Nome.png` com o bloco de título do vídeo (regra do A52 na `/reels-editar`). Antes da render, o mockup dos motions (`folhas.py motions`, mais o vídeo de teste de cada efeito animado, já no quadro), aprovado pelo Rodrigo, como no Reel.
2. Acionar a skill `reels-editar` (via Skill tool) como sub-skill, com o código `A##`: ela reconhece a pasta do anúncio, transcreve, monta o `_edicao_A##.json` a partir do plano de edição (tag fixa "DONO DE RESTAURANTE" do segundo 3 ao fim, capa no primeiro quadro, `titulo_sem_entrada`, cartões em tela dividida com fundo vidro, número falado igual ao da tela, positivo em verde, até cinco cartões), mostra a tabela de takes e o resumo para aprovação, renderiza, confere e entrega `A##_editado.mp4` com a prévia leve. Versão palco só se ele pedir uma B de teste.
3. **Ficha do publicado**, pela transcrição do vídeo final: duração real, ritmo e **o segundo em que o filtro de faturamento é falado**. Acima de 15 s, avisar antes de seguir (cortar ou regravar o gancho); é o que separou o A47 do A48.
4. Atualizar o HTML: seção "I. Gravado em dd/mm. Notas para o editor" (take, duração, o que mudou da locução, versão escolhida) e a duração real no `.meta`.
5. Gravar o estado: fase `editada`, com duração real, segundo do filtro, arquivo final e cor da legenda.
6. **Limpeza, depois da aprovação do vídeo**, igual à do Reel: `peca.py limpar A## --trabalho` para listar, mostrar o que sai e o que fica (os recortes e cartões que o `_edicao` usa ficam; versões anteriores, testes de motion, prévias de capa e a cópia da transcrição saem), ok do Rodrigo, `--apagar --trabalho`. Uma versão B (palco) só fica se ele pediu teste A contra B. Registrar `--set edicao.limpeza=true`.

### Fase 6. Publicação na conta (`🔍 Próximo passo: criar o teste do A## na conta de anúncios (4 passos). Tempo estimado: 3 a 5 minutos, mais o envio do vídeo.`)

**Passo 1/4, conexão e mídia.** Ler `META_AUTH_MODO` e conferir `FB_AD_ACCOUNT_ID` pelo padrão da seção "LEITURA SEGURA DO .env" do CLAUDE.md (`grep -q`, nunca mostrar valor); vazio ou inválido, acionar `/trafego-conexao` e voltar. No `MCP_CONECTOR`, primeiro conferir se `A##_editado.mp4` e `CAPA_A##_Nome.png` já estão na biblioteca (`ads_get_ad_videos` e `ads_get_ad_images`, pelo nome; a `/reels-editar` pode ter enviado). Se faltar algum, enviar pelo envio de mídia da lacuna L1 da skill `trafego-conexao` (atualizado em 20/11/2026), com o envio como uma linha do bloco 🛡️ do Passo 3: (a) envio direto pela skill (`ads_create_upload_url`, `curl --data-binary` e `ads_finalize_upload`); se a Meta responder que a ferramenta está em liberação, (b) janela de envio do conector (`ads_creative_upload_media` com `LOCAL_FILE`), em que o Rodrigo clica em "Choose files", escolhe os dois arquivos da pasta da peça (passar o caminho absoluto), clica em "Continue" e envia; (c) só se os dois falharem, Biblioteca de mídia do Gerenciador. Depois, achar o vídeo pelo título e esperar `status.video_status` `ready`, e a capa pelo nome (hash). No `APP`, subir pelo `curl` (um por chamada, `graph-video` para o vídeo, token por substituição) e esperar `video_status` `ready`.

**Passo 2/4, o plano do teste.** Ler com `ads_get_ad_entities` a campanha ABO do Dono 14% e o último conjunto aprovado (A51 ou A52): id, `targeting`, otimização, atribuição, UTM do anúncio. Montar o plano: conjunto `A## - Frio 25-55 - Feed+Reels` copiado dele, R$ 60 por dia, do dia seguinte 00h01 ao sétimo dia 23h59; criativo com o vídeo, a capa como miniatura, legenda A, headline e descrição B, botão Saiba mais, link `/sessao` com os UTMs do padrão, "vários anunciantes" desligado; anúncio `A##` em rascunho ou pausado. Leva com vários ganchos: um conjunto, N anúncios, R$ 30 por anúncio por dia. Conferir a regra "no máximo duas peças novas por vez" e dizer o que sai.

**Passo 3/4, o gate.** Mostrar o bloco 🛡️ no formato do CLAUDE.md (operação, endpoint humano, objetos, o que vai mudar linha por linha com valores, reset de aprendizado: não, porque é conjunto novo; reversível: sim, pausando) e **esperar o "sim"**. Um bloco para o lote inteiro (conjunto, criativo e anúncio). Nunca mostrar `curl` nem token.

**Passo 4/4, criar e conferir.** Com o "sim": `ads_create_ad_set` (com `source_adset_id`, orçamento na unidade que o schema pedir, datas, `advantage_audience` 0 e `advantage_audience_off_reason` ADVERTISER_REQUESTED_OFF), `ads_create_creative` (vídeo, miniatura, página, Instagram, textos, botão, link, `contextual_multi_ads` OPT_OUT se o schema aceitar), `ads_create_ad`. Conferir `active_errors`. O conector cria em **rascunho**: dizer isso com todas as letras; quem publica é o Rodrigo no Gerenciador, ou a skill com `ads_activate_entity` na campanha, só com um segundo "sim" explícito dele. Depois, ler tudo de volta com `ads_get_ad_entities` e conferir orçamento, datas, targeting, otimização, UTM e status, e lembrar: "confere no Gerenciador se 'Anúncios com vários anunciantes' está desmarcado e se o texto principal é o da seção A". No modo `APP`, os mesmos passos por `curl`, um por chamada.

Caminho alternativo, se ele preferir criar à mão: entregar a lista de configuração da peça (a mesma do bloco 🛡️) para o Gerenciador e, quando ele disser "criei", conferir pela API.

Gravar o estado: fase `programada`, com ids do conjunto, do criativo e do anúncio, datas do teste e a data do veredito (dia 8).

### Fase 7. Fechamento (`⏳ Passo 1/1: fechar a peça.`)

1. Registrar a peça no cockpit (uma linha no mapa de construção: código, ângulo e Mandala, gancho em uma frase, conceito, origem e DNA, duração real, registro, link para o roteiro) e, se a rotina das 02h tiver plano de orçamento (`scripts/dono14-orcamento.py`), a entrada e a data de fim do teste.
2. Quando o anúncio estiver no ar, rodar `peca.py fechar A##` (lista) e perguntar se pode mandar `{EDICAO}` para a lixeira e mover `{PASTA}` para `{CRIATIVOS}/Publicados/`. Com o ok, `peca.py fechar A## --confirmar` (recusa sem a fase `programada` ou `publicada` no estado; pasta de leva, como "A54 a A57", não é movida, só a `{EDICAO}` vai para a lixeira).
3. Lição nova (reprovação, padrão) entra em `references/regras-do-anuncio.md` ou na régua, na mesma sessão. Gravar o estado: fase `publicada`.
4. Encerrar com três linhas: o teste (datas e verba), a hipótese contra o que se lê no dia 3 (hook contra 33 a 40%, CTR contra o A39) e no dia 8 (CPL de perfil até R$ 170, metade no perfil, uma Sessão, lead real pelo banco), e a próxima peça da leva.
5. **A leitura do dia 3 e do dia 8** entra no estado desta peça (`resultado.d3`, `resultado.d7` com os 7 dias do teste, `resultado.bateu`, `resultado.licao`; seção 12 do conselho), pelo caderno do Ultron e pelo Jarvis, venda só pelo banco.

```
✅ Concluído: A## criado na conta, teste de {dd/mm} a {dd/mm} a R$ 60 por dia. Caminho: meus-produtos/dono-14/entregas/criativos/A## - Mentoria - 9x16/.
```

---

## Trilha RM. Remarketing do Dono 14%

Vídeo gravado para quem já visitou a `/sessao` ou a `/dono14`. É a trilha A inteira (as mesmas sete fases, a mesma régua, as mesmas regras de `regras-do-anuncio.md`), com estas diferenças, decididas em 07/11/2026:

- **Pasta:** `{CRIATIVOS}/RMKT/RM0XX - Nome/`, estado `_peca_RM0XX.json`. Código com três dígitos (RM001).
- **Brief:** `peca.py brief RM001` lê o `briefing-*.html` da pasta `RMKT/` (a leva atual é `briefing-RM001-RM006.html`), que traz a estrutura da campanha, os públicos com os ids, as exclusões, as regras do remarketing e as pendências de cada peça. Ler o briefing inteiro na Fase 1.
- **Copy:** a mesma da trilha A, pela `copy-anuncio` na fase Remarketing (CTA e botão da linha Remarketing da tabela dela) e pela `revisor-anuncio` com a fase Remarketing declarada.
- **Ângulo já aprovado:** os seis ângulos foram aprovados juntos. Na Fase 2, não propor três ângulos novos: mostrar o ângulo do briefing e propor até três versões de gancho e prova dentro dele.
- **Público morno:** mira de 55 a 70 s; filtro de tamanho até 15 s só no conjunto A; convite por conjunto (A: conversa de trinta minutos de graça; B: marcar a conversa trazendo quem decide junto); três horários por semana nos dois. Convite e ponte com redação e desenho próprios em cada vídeo, nunca reaproveitados de outra peça da leva (Rodrigo, 11/11/2026).
- **Publicação:** a campanha `[DONO14] [RMKT] Sessão` e os dois conjuntos (A e B, R$ 10 por dia cada, verba por conjunto, sem data de fim) já existem como rascunho desde 07/11/2026, com os públicos e as exclusões; os ids estão no briefing. Na Fase 6, o anúncio da peça entra no conjunto dela (bloco 🛡️), e publicar com `ads_activate_entity` põe a campanha no ar ativa, o que pede um segundo "sim". Mesmas quatro falhas do conector e legenda automática desligada. **Padrão desde o RM001 (Rodrigo, 11/11/2026): duplicar o RM001 e trocar só o criativo.** O RM001 (anúncio 120250080035970527, publicado e auditado) é o molde: o anúncio novo nasce como cópia dele, no conjunto da peça (A para RM002 e RM003, B para RM004 a RM006), com o nome do código, e muda só o vídeo, a miniatura manual com a capa nova, o texto principal, o título e a descrição da peça. URL limpa, Parâmetros de URL, botão, vários anunciantes, recursos do criativo e legenda automática vêm do molde. A cópia passa pelo bloco 🛡️ e, depois de criada, pela mesma auditoria do RM001 (ler o rascunho, conferir a expansão do público nos conjuntos e os recursos escondidos do criativo).
- **Leitura:** sem a régua de 7 dias. A Meta não aceita teto de frequência com otimização por cadastro: até 3 vezes em 7 dias por pessoa; acima de 3, baixar o conjunto para R$ 5 ou trocar o vídeo; acima de 4 por duas semanas, pausar 7 dias. O que conta são as Sessões marcadas por quem estava no público, pelo banco e pelo CRM.
- **Compradores:** a cada venda nova, acrescentar o cliente na lista "RMKT | Compradores Dono 14% (CRM)".

---

## O arquivo de estado

`{ESTADO}` nasce na Fase 1 e é atualizado ao fim de cada fase, pelo script: `{PY} {SKILL}/scripts/peca.py estado R035 --fase roteiro_aprovado --set nota=9.4 --set cor_legenda=laranja` (cada `--set chave=valor` grava um campo; o histórico de fases com data é mantido pelo script). Modelo em `references/modelo-estado.json`. Fases, nesta ordem: `brief`, `angulo`, `roteiro_aprovado`, `gravada`, `editada`, `programada`, `publicada`.

**Hipótese e resultado (conselho versão 4, 18/11/2026).** O estado guarda `hipotese` (`texto`, `metrica`, `alvo`), gravada na fase `angulo`, e o script recusa `--fase programada` sem `hipotese.texto`. Depois de publicar, `resultado.d3` e `resultado.d7` (cada um com os números, a data da leitura e a fonte), `resultado.bateu` (`sim`, `nao` ou `parcial`) e `resultado.licao`. `{PY} {SKILL}/scripts/peca.py resultados --trilha R` lista as peças da trilha com isso tudo, o tempo do brief à aprovação (pelo histórico) e as peças publicadas há 3 ou 7 dias que ainda não têm leitura.

**O Admin acompanha a fase (10/11/2026).** Toda vez que `--fase` muda, nas trilhas R e C, o script avisa o Admin do docustoaolucro (edge `editorial-ops`), que é a fonte da programação editorial: `roteiro_aprovado` vira o status "roteiro" com a etapa roteiro feita; `gravada`, "gravado" com a gravação; `editada`, "editado" com edição e capa; `programada`, "programado" com a programação; `publicada`, "publicado" (o post em si a ligação automática do servidor acha). Anúncios (A e RM) não vão. A chave de operação é lida do `.env.local` do docustoaolucro, nunca copiada para cá. Falha de rede não derruba nada: a saída do `estado` traz o campo `admin` dizendo se avisou, e o estado local fica gravado do mesmo jeito.

Para que serve: a conversa de uma peça atravessa dias (o roteiro sai hoje, a gravação é amanhã, a publicação depois). O estado deixa a retomada segura quando a conversa for resumida pelo sistema ou quando a peça for aberta em outra sessão. Ele guarda decisões, não texto: o texto vive no HTML.

Desde 23/11/2026 ele mora na pasta central `_estados/` da trilha (`{REELS}/_estados/`, `{CARROSSEIS}/_estados/`, `{CRIATIVOS}/_estados/`, `{CRIATIVOS}/RMKT/_estados/`), nunca na pasta da peça nem em `Edicao/`, porque a hipótese e as leituras do 3º e do 7º dia continuam sendo gravadas depois que a `Edicao/` vai para a lixeira e a pasta vai para `Publicados/`. Estado antigo, dentro da pasta da peça, é lido normalmente e migrado para `_estados/` na próxima gravação.

---

## Regras

- Entrada sempre por `/peca` com o código. Mensagem solta ("vamos fazer o próximo Reel") também cai aqui, mas o código é confirmado antes de criar pasta.
- A conversa se chama `{código} - {dd/mm}` (data de publicação). Sem data conhecida, perguntar antes de nomear.
- Reel e anúncio: na pasta da peça ficam só o HTML, a capa aprovada e o vídeo aprovado; o resto vive em `Edicao/` (23/11/2026). Depois da aprovação do vídeo, a limpeza lista antes e apaga e move só com o ok (`peca.py limpar`); depois da publicação registrada, `peca.py fechar` manda a `Edicao/` para a lixeira, também com o ok.
- Reel e carrossel: a copy nasce pela `copy-social` e passa pela `revisora` antes de mostrar; no carrossel, a `carrossel` entra na Fase 2 para as ideias de variação. Anúncio, remarketing e toda peça de conversão: a copy nasce pela `copy-anuncio` e passa pela `revisor-anuncio`. Sempre chamadas pela ferramenta de skills, nunca simuladas. As bases do método (Mandala, anúncios em vídeo, conteúdo, elementos literários, checklist Light Copy, revisora) entram como referência na fase do roteiro, nunca como entrevista.
- Brief vem da sessão de planejamento (Diretrizes do mês). A peça não rediscute dia nem papel. Carrossel e story são feitos no dia, Reel na véspera (11/11/2026). O **tema** é da linha principal, nunca do trend do dia (17/11/2026, `regras-da-linha.md` 4.1); na linha editorial, sai das Urgências Ocultas e dos Desejos, com as Sessões Estratégicas e a mentoria como fonte principal (23/11/2026, seção 15); a tese é escolhida pelo Rodrigo entre as opções da rodada 0.
- Uma pergunta por mensagem. Aprovação em dois pontos fixos: roteiro (Fase 3) e capa (Fase 5), mais as aprovações internas da edição e a ficha da publicação.
- Nunca mostrar JSON, HTML ou comando. Nunca dizer que rodou a revisora.
- Nada de caso, número ou depoimento inventado. Fonte real ou não entra.
- Caminho absoluto em texto copiável sempre que um arquivo for salvo.
- **Regras congeladas desde 18/11/2026** (seção 13 do conselho). Reprovação de gosto do Rodrigo vale para a peça e fica em `conselho.correcoes` no estado; vira linha em `references/regras-da-linha.md`, `regras-do-anuncio.md` ou na régua só quando se repetir em duas peças, quando o resultado mostrar que importa, ou no lugar de uma regra antiga, que sai no mesmo turno. Troca de palavra continua entrando em `lingua-do-dono.json` na hora.

---

## Arquivos da skill

| Arquivo | Função |
|---|---|
| `scripts/peca.py` | `brief` (lê as Diretrizes ou o briefing da leva, mais as peças recentes da trilha), `estado` (lê a pasta e a `Edicao/` e grava o `_peca_*.json` em `_estados/`; recusa `programada` sem `hipotese.texto`; `fora_do_lugar` aponta o que sobrou na raiz), `resultados` (hipótese, resultado do 3º e do 7º dia, se bateu, tempo do brief à aprovação e peças vencidas sem leitura), `proximo` (próximos códigos R, C e A), `limpar` (lista e, com o ok, apaga os arquivos de trabalho da edição e move para `Edicao/` o que sobrou na raiz), `fechar` (com a publicação registrada e o ok, manda a `Edicao/` para a lixeira e move a pasta para `Publicados/`) |
| `scripts/laminas.py` | exporta as lâminas do carrossel em PNG pelo Chrome sem janela e monta a prévia `_previa_###.jpg` |
| `scripts/conselho.py` | `fontes` (o que ler na rodada 0, com a data), `base` (trechos literais de donos por tema, Sessões e mentoria primeiro, `--fontes S,M` para só elas, com o aviso de base velha), `falas` (as falas do Rodrigo como foram ao ar: R027, R031, R028 e R037 na linha, sem as anti-referências; A39 e A51 no anúncio; e as mais parecidas), `lingua` (conferência automática da língua do dono) |
| `references/conselho.md` | o conselho, versão 4 (versão 5 na linha editorial, 23/11/2026: Sessões e mentoria como fonte, referências novas, portão do Reel): o resultado primeiro, rodada 0 com a escolha do Rodrigo, escrita a partir das falas, conferência automática, dois avaliadores, árbitro pelo dado, teto, hipótese e resultado, regras congeladas |
| `references/lingua-do-dono.json` | as trocas de palavra que o Rodrigo já corrigiu, lidas pelo `conselho.py lingua` |
| `references/regras-da-linha.md` | tudo que vale para toda peça: voz, filtro, linguagem, método, fontes, estrutura, tela, capa, horário |
| `references/roteiro-reel.md` | anatomia do `Reels_0XX_*.html` e os encaixes com `/reels-editar` e `/publicar-reel` |
| `references/roteiro-carrossel.md` | anatomia do `Carrossel_###_*.html`, nomes de arquivo da produção e roteiro do Planner |
| `references/roteiro-anuncio.md` | anatomia do `A## - Mentoria - roteiro.html`, nomes de arquivo, brief por leva e resumo da publicação na conta |
| `references/regras-do-anuncio.md` | o que é só do anúncio: oferta e teto de promessa, público e filtro, estrutura, duração, produção, tela, capa, linguagem, fontes, teste e veredito |
| `references/trilhas-pendentes.md` | histórico: como cada trilha foi montada e o que ainda falta calibrar |
| `references/modelo-estado.json` | modelo do arquivo de estado |
