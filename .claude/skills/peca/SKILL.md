---
name: peca
description: Uma conversa por criativo. Conduz uma peça da Linha Editorial (Reel R###, carrossel C###) ou um anúncio do Dono 14% (A##) do brief da sessão de planejamento até a publicação, em fases: brief, debate do ângulo, roteiro em HTML com nota, capa e telas, pausa para a gravação, edição pela /reels-editar e publicação pela /publicar-reel. Guarda o estado em _peca_R0XX.json na pasta central _estados/ da trilha e retoma de onde parou, mesmo dias depois ou em outra sessão. Três trilhas completas: Reel, carrossel (sem gravação: fundos do Gemini pelo Chrome, lâminas do HTML, Planner sem o Rodrigo escolher arquivo e post de imagens no YouTube no mesmo dia e hora) e anúncio em vídeo do Dono 14% (roteiro no padrão do A52 com nota, edição com motion pela /reels-editar e anúncio criado na conta Meta com o gate 🛡️ do CLAUDE.md). Use quando o usuário disser "/peca R035", "/peca C012", "/peca A58", "vamos fazer o R035", "abre a peça do C012", "gravei o A58", "publica o R035", "próximo Reel", "próximo carrossel", "próximo anúncio".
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

**Criação em conversa (decisão do Rodrigo em 26/11/2026; vale por cima de tudo o que esta skill diz sobre a criação do Reel e do carrossel).** Com a /peca e o conselho, os Reels ficaram 57% mais caros por seguidor (R$ 1,21 contra R$ 0,77 antes) e os carrosséis não tiveram nenhum comentário (diagnóstico em `meus-produtos/_global/peca/peca-hoje-e-o-que-mudar-2026-11-26.html`). Por isso a criação do Reel e do carrossel saiu do sistema e voltou a ser uma conversa curta, e a /peca ficou com a produção (pasta, estado, fotos, lâminas, edição, capa, publicação e leitura do resultado). A regra da criação é `references/inegociaveis-da-linha.md`; o `regras-da-linha.md` é consulta, nunca checklist. Os quatro passos:
1. **A ideia.** O Rodrigo traz a cena, ou eu trago **uma** ideia da base (Sessão ou mentoria, com o código e o número). Sem rodada de opções.
2. **O esqueleto, em cinco linhas, aprovado por ele:** a cena real, a virada (o que o dono não sabia), o número ou exemplo, a lição que ele leva e o pedido do fim. Sem virada e sem lição, a peça não começa.
3. **Uma escrita só, no jeito dele,** copiando o ritmo das falas do R027, do R028 e do R031. A revisora (pela ferramenta de skills) e `conselho.py lingua` rodam por baixo e corrigem o que é mecânico, sem dizer que rodaram.
4. **Ele lê e corrige.** Só depois vêm fotos, lâminas, capa ou gravação.

Saíram do Reel e do carrossel: a rodada 0 de três a cinco opções, o dono leigo como portão da criação, o guardião, o árbitro, as voltas do conselho, a nota da régua como portão, o molde da skill `carrossel` e a estrutura da `copy-social` (as duas viram inspiração, quando ajudarem). Ficaram: a revisora, a conferência da língua, o dono leigo no fim (logo abaixo), a hipótese em uma linha antes de publicar e a leitura do 3º e do 7º dia.

**O dono leigo no fim (decisão do Rodrigo em 28/11/2026, no C021).** Como portão da criação, o leigo atrasava e não pegava os erros de fato (número irreal, foto que contradiz a tese), que são do Rodrigo. Com a peça pronta, ele acha o que trava o leitor na primeira leitura sem mexer na ideia: no C021 ele travou em oito pontos (quem era o "eu" da capa, de onde saiu o 36%, dividir por porcentagem na calculadora, "margem de contribuição" sem explicação, botão que não se aperta) e o Rodrigo aprovou quatro correções. "Desse jeito, com o Dono leigo vindo só no fim, eu consigo ver mais valor nele." Como roda:
- **Quando:** depois de o Rodrigo aprovar o texto e antes de a peça sair do texto. No Reel, ao fim da Fase 3, com o roteiro aprovado e antes da gravação (depois de gravado, a fala não muda). No carrossel, na Fase 4, logo depois da aprovação do texto, enquanto as fotos são geradas, e o resultado chega junto com a prévia das lâminas.
- **Como:** um agente só (ferramenta de agentes, `subagent_type` padrão), com o prompt fixo da seção 8 de `references/conselho.md` e nada mais: no Reel, a fala do teleprompter; no carrossel, o texto das lâminas na ordem, com uma linha descrevendo a foto de cada uma. Sem tema, fonte, público, legenda, nota ou raciocínio meu. Sem guardião, sem árbitro e sem volta.
- **O que o Rodrigo recebe:** a recontagem em uma linha (bateu ou não com a peça) e só as correções cirúrgicas do que travou, cada uma com a frase antes e depois, numa pergunta só (aplicar todas, escolher, ou nenhuma). Trava que pede mudar a ideia, o número ou a foto não vira correção: vai como observação, e a decisão é dele. Recontagem errada no fato é aviso em destaque.
- **Registro:** `--set conselho.dono_leigo="..."` no estado, com a recontagem em uma frase, o número de travas e quantas correções ele aprovou. Meta: 30 minutos no carrossel e 45 no Reel, do brief à aprovação, com até uma correção dele. Conferência em 10/12/2026: Reel a R$ 0,77 por seguidor ou menos e carrossel com 3 ou mais comentários. O anúncio e o remarketing seguem com o conselho até essa conferência.

**Skills de copy por tipo de peça (regra do Rodrigo de 11/11/2026, vale por cima de qualquer outra linha desta skill).** Cada tipo tem a sua geradora e o seu revisor, e as duas são **chamadas de verdade pela ferramenta de skills**, nunca simuladas (lição do RM001 v1):

| Peça | Gera a copy | Ideias de variação | Revisa antes de mostrar |
|---|---|---|---|
| Reel (R) | escrita em conversa (desde 26/11/2026; a `copy-social` só como inspiração) | | `revisora` |
| Carrossel (C) | escrita em conversa (desde 26/11/2026; a `copy-social` só como inspiração) | `carrossel`, só se ajudar na ideia | `revisora` |
| Anúncio (A), remarketing (RM) e qualquer peça de conversão | `copy-anuncio` | | `revisor-anuncio` |

Como chamar sem repetir a entrevista: o brief e o ângulo respondem o que cada skill perguntaria (tipo, rede, objetivo, fase do funil, tipo da Mandala, produto), e a `/peca` passa essas respostas junto com a chamada. Das skills geradoras, a `/peca` usa só a geração de texto e as regras de estilo: o que elas fariam depois (salvar `.md` próprio em `entregas/criativos/`, gerar imagem, chamar `criativo-estatico`, criar pastas em `conteudo-social/`) não roda, porque o entregável é o HTML da peça. A `anthropic-skills:revisor-copy` (revisão de página de vendas) saiu da `/peca` em 11/11/2026.

**O conselho, versão 4 (auditoria de 18/11/2026, aprovada pelo Rodrigo; desde 26/11/2026 vale só para o anúncio e o remarketing; o Reel e o carrossel seguem a criação em conversa).** A medida da peça é o resultado de mercado, não a quantidade de correção. Nenhum roteiro chega ao Rodrigo sem passar pelo caminho de `references/conselho.md`, nesta ordem:
1. **Rodada 0: o resultado primeiro, depois as opções** (seção 3 do conselho). `scripts/peca.py resultados --trilha X` mostra o que as últimas peças deram contra a hipótese delas; peça vencida sem leitura é lida e gravada antes. Depois, de três a cinco opções com as Urgências Ocultas e os Decorados do resumo, o desempenho, os trechos literais da base (`scripts/conselho.py base`), a Mandala e a skill geradora na função de ideias, cada uma com a peça parecida que já rodou e a hipótese. **O Rodrigo escolhe a tese.** O trend do dia não entra.
2. **A primeira versão nasce de uma fala dele** (seção 4): `scripts/conselho.py falas` traz as falas como foram ao ar (R027, R031, R028 e R037 na linha; A39 e A51 no anúncio) e as mais parecidas; a skill geradora dá a estrutura; a redação copia o jeito das falas; a cena do dono vem antes da conta.
3. **A revisão da skill** (`revisora` ou `revisor-anuncio`, pela ferramenta de skills).
4. **A conferência automática da língua do dono** (seção 5): `scripts/conselho.py lingua`, com as regras de `references/lingua-do-dono.json`. Nada "proibido" segue.
5. **Dois avaliadores** (seção 6): o dono leigo cego e o guardião. No Reel, desde 23/11, o guardião vai dentro do árbitro. O painel em sombra e o avaliador de voz e língua saíram em 18/11.
6. **O árbitro decide pelo dado** (seção 7): a peça parecida que já rodou autoriza essa escolha? Dado que desautoriza a escolha principal dá "mais uma volta", nunca vai ao Rodrigo como nota de rodapé.
7. **Teto** (seção 10): no máximo três versões antes do Rodrigo; meta de 60 minutos no carrossel e 90 no Reel e no anúncio, do brief à aprovação.
8. **Hipótese antes de publicar e resultado depois** (seção 12): o script não deixa a peça ir para `programada` sem `hipotese.texto`; o 3º e o 7º dia entram no estado.

**Versão 5 na linha editorial (23/11/2026), substituída em 26/11/2026 pela criação em conversa.** Continuam valendo dela: a fonte principal nas Sessões (S) e na mentoria (M), as falas de referência R027, R031, R028 e R037 e a pergunta de controle do Reel, que agora está nos inegociáveis.

A nota da régua fica registrada, honesta, mas não é o portão. A correção do Rodrigo é medida secundária (meta de até 1,5 de média). **As regras estão congeladas desde 18/11** (seção 13 do conselho): regra nova de julgamento só com dado de resultado ou no lugar de uma antiga. Eu sou consultor, não executor: discordo com dado, recomendo um caminho e só mostro peça que eu mesmo gravaria.

**O tema vem do negócio, não do trend (17/11/2026).** "Trending é algo passageiro; o meu negócio é o tema real e principal." Os trends do dia não entram no ângulo de nenhuma peça. Notícia só quando o papel da peça nas Diretrizes é notícia ou quando o Rodrigo pedir, sempre como porta para a linha principal (custo, ficha técnica, margem, preço, cardápio, compra, caixa, equipe, canal, salário do dono, lucro operacional). **Na linha editorial, desde 23/11/2026, o tema sai das Urgências Ocultas e dos Desejos dos donos, com as gravações das Sessões Estratégicas e da mentoria como fonte principal**; no Reel, notícia só quando muda a rotina da cozinha dele com data e vira uma decisão dele (6x1, escala), nunca a campanha ou o imposto da empresa de outro.

**Bases do método (Venda Todo Santo Dia).** O que as skills de método carregam entra como referência, lida na fase do roteiro: `.claude/skills/mandala-de-anuncios/SKILL.md` (os 18 tipos e os 3 extras, com os nomes oficiais; obrigatória no anúncio e na diferenciação do Reel e do carrossel), `.claude/skills/anuncios-video/SKILL.md` (estrutura, tempos e direção do anúncio em vídeo), `.claude/skills/conteudo/SKILL.md` (formatos de Reels e carrosséis, ganchos que funcionam e os que são clichê), `.claude/skills/elementos-literarios/SKILL.md` (1 a 3 elementos por peça, nunca mais), `.claude/rules/copy/checklist-light-copy.md` (os 12 itens, frase por frase) e a `revisora` com o Manual da Copy, sempre, antes de mostrar. O `resumo-produto.md` do produto ativo traz Quadro, Furadeira, Decorados e Urgências Ocultas: o gancho e o Decorado em dinheiro saem de lá.

---

## Passo 0. Código, pasta e estado

1. **Código.** Vem da mensagem (R035, C012, A58). Sem código: rodar `{PY} {SKILL}/scripts/peca.py proximo` e perguntar, com opções numeradas, se é o próximo Reel, o próximo carrossel ou o próximo anúncio (mostrando o código que cada um receberia).
2. **Trilha pela letra.** R = Reel, C = carrossel, E = estático, ST = story, A = anúncio em vídeo do Dono 14% e RM = remarketing do Dono 14% (as trilhas estão abaixo; RM começa com R, então o código RM001 nunca é Reel). Letra desconhecida: perguntar.
   **Código para tudo o que é publicado (pedido do Rodrigo de 08/12/2026, "para eu conseguir apurar e rastrear").** Estático é `E###`, em `entregas/estaticos/E### - Nome/`, e story é `ST###`, em `entregas/stories/ST### - Nome/`, os dois com estado em `_estados/` da pasta, como o carrossel. Story que só avisa de outra peça (o "post novo" de um carrossel) também ganha o seu ST, com `--set origem=C030` no estado; story que é versão de um estático leva `origem=E###`. O código só é dado **depois que o Rodrigo escolhe** a peça: opção mostrada para escolha vai sem código (Opção 1, 2, 3). Na Fábrica, a pasta do post leva o número da Fábrica e o código da peça (`ORG 020 · C030 · ...`), e o estado guarda `fabrica`. Depois de programar ou publicar, `peca.py registro` atualiza `entregas/registro-de-pecas.csv`, a planilha de todas as peças (formato, tema, origem, data, hora, hipótese e resultado), que é onde se apura.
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
2. Se a peça não estiver nas Diretrizes (código fora do mês, peça extra), perguntar em uma mensagem: qual é o papel dela (descoberta de segunda ou sexta, vídeo longo de relacionamento na quarta, notícia) e qual a data. O resto o debate resolve.
3. Ler, da base de conhecimento, só o que o brief aponta: `meus-produtos/linha-editorial/base-conhecimento/ganchos-consolidados.md` (a seção do gancho citado) e, quando a fonte for a Sessão, `perguntas-da-sessao.md`. Não ler a base inteira.
3.1. **Quando é feito (11/11/2026) e de onde vem o tema (17/11 e 23/11/2026).** O Reel é feito na véspera da publicação. O tema sai de uma Urgência Oculta ou de um Desejo, com um trecho de Sessão Estratégica ou de mentoria; os trends do dia não são lidos. Só quando o papel do dia é notícia, buscar o fato do setor das últimas 48 horas, com fonte primária, e só se ele muda a rotina da cozinha do dono com data e vira uma decisão dele. Se o brief trouxer trend, notícia sobre a empresa de outro ou território saturado, dizer em uma linha que o tema vai sair de uma Sessão ou da mentoria na Fase 2 (o dia e o papel ficam). Regras em `regras-da-linha.md`, seções 4.1 e 15.
4. Mostrar o brief em até oito linhas (papel do dia, gancho, de onde vem, capa prevista, data e hora) e seguir direto para a Fase 2. Não pedir confirmação do brief: ele já foi aprovado na sessão de planejamento. Se algo nele contrariar `regras-da-linha.md` (tema fora do domínio, "13" solto, caso de cliente sem autorização), apontar antes de propor ângulos.

Criar a pasta da peça e gravar o estado de uma vez: `{PY} {SKILL}/scripts/peca.py estado R035 --nome NomeEmCamelCase --fase brief --brief`. O nome provisório sai do título do brief, em CamelCase sem espaços (ex.: `QuantoValeOClienteQueVolta`); se o ângulo escolhido mudar o nome, renomear na Fase 3 com `--renomear NovoNome` (o estado e o roteiro ficam dentro da pasta, nada se perde). O brief fica gravado dentro do estado.

### Fase 2. A ideia e o esqueleto (criação em conversa)

0. Antes, `{PY} {SKILL}/scripts/peca.py resultados --trilha R`: Reel publicado há 3 ou 7 dias sem leitura é lido e gravado no estado dele. Uma linha ao Rodrigo com o que os últimos Reels deram.
1. **A ideia.** Se o Rodrigo trouxe a cena, é ela. Se não, eu trago **uma** ideia: uma cena de Sessão ou de mentoria (`conselho.py base --tema "..." --fontes S,M`), num território que não está saturado, com a dona no centro quando nenhum dos dois Reels anteriores teve (`protagonista` no estado).
2. **O esqueleto, em cinco linhas** (`references/inegociaveis-da-linha.md`): a cena, a virada, o número, a decisão que ele toma nesta semana e o pedido do fim. Mais a primeira frase falada, com uma pessoa ou um objeto do restaurante dele e "seu" ou "sua", e **a frase da resposta, que entra até os 20 segundos** (as quatro regras de valor de 23/12/2026, seção 17 de `regras-da-linha.md`). A decisão da semana diz o que ele pega, o que faz e quanto, e um dono sem ficha técnica consegue cumprir. Dizer se este é o **Reel para salvar** da semana (um dos dois de descoberta; se a semana ainda não tem, propor que seja este). Uma pergunta: aprova o esqueleto?
3. Com o sim, gravar o estado: fase `angulo`, `--set protagonista=...`, a cena com o código da base e a hipótese em uma linha (`--set hipotese.texto="..." --set hipotese.metrica=custo_por_seguidor --set hipotese.alvo=0.77`). No Reel para salvar: `--set hipotese.metrica=salvamentos --set hipotese.alvo=2` (por mil visualizações do turbinado).

### Fase 3. Roteiro, nota, capa e telas (`🔍 Próximo passo: escrever o roteiro do R0XX com nota, legenda, capa e textos do YouTube (4 passos). Tempo estimado: 3 a 5 minutos.`)

**Passo 1/4, o roteiro.** A pasta `{PASTA}` existe desde a Fase 1 (se o nome mudou com o ângulo, renomear antes com `peca.py estado R0XX --renomear NovoNome`). Escrever nela `Reels_0XX_NomeEmCamelCase.html` pela anatomia de `references/roteiro-reel.md`: copiar a estrutura do gabarito (R019 em `Publicados/`) e os blocos de gravação e edição do último Reel publicado, nunca inventar layout. O roteiro traz: cabeçalho `.meta` (formato, tipo, duração estimada em palavras e segundos, publicação, objetivo, pilar, CTA, de onde vem), bloco `.nota` com a tabela dos sete critérios, seção 1 com a tabela Tempo / Fala / Câmera / Texto na tela (texto na tela só nos quatro casos da régua, ancorado na palavra falada), bloco de gravação, bloco de plano de edição (nos campos que a `/reels-editar` usa), seção 2 teleprompter, seção 3 legenda, seção 4 capa, seção 5 YouTube, seção 6 pendências.

**Passo 2/4, a copy.** Escrever a fala uma vez, a partir do esqueleto aprovado, no jeito das falas do R027, do R028 e do R031 (`conselho.py falas --trilha R`). A revisora (via Skill tool) e `conselho.py lingua` corrigem o que é mecânico, por baixo. Sem avaliadores, sem árbitro, sem voltas. Conferir os inegociáveis frase por frase e as três perguntas do fim da seção 17 de `regras-da-linha.md` (segundo da resposta, decisão que cabe na mão dele, Reel para salvar da semana). As falas do R027, do R028 e do R031 dão a voz; a ordem é a da seção 17.

**Passo 3/4, capa e telas.**
- Capa: `{EDICAO}/_CAPA_R0XX_Nome.html` (o desenho e as telas da aula ficam em `{EDICAO}`; só o PNG exportado vai para `{PASTA}`) no padrão do R032 (artboard 1080 x 1920, tag a y 330, texto entre y 330 e 1248, zonas seguras ligáveis, botão que baixa o PNG). Tipo pela grade (rosto ou número) conferida com as vizinhas do brief; fundo diferente da capa anterior; headline com sujeito ou frase literal da fala; número que está no vídeo. Capa de rosto fica com um espaço reservado para o quadro do vídeo, que entra na Fase 5, depois da cor (desde 19/11/2026 a capa é um quadro do fim da própria gravação, não uma foto à parte). Capa de número já sai pronta: exportar `CAPA_R0XX_Nome.png` na pasta.
- Vídeo longo de quarta (história ou aula, 5 a 10 minutos, desde 24/12/2026; seção 17, item 4, de `regras-da-linha.md`): também `_CAPA_R0XX_Nome_YouTube.html` em 1920 x 1080 (painel de texto de um lado, a mesma foto de gesto do outro) e, se a aula tem conta, `_TELA_R0XX_Nome.html` com a seção 1.1 frase por frase (fala, cena, clique), que o `telas.py` da edição lê.
- Reel com cartão animado (contador, preço que cai, conta que monta, grade, régua, veredito): descrever no plano de edição o efeito, a palavra em que entra e o número exato. Efeito inédito é construído e provado em vídeo de teste antes da gravação, pela `/reels-editar`.

**Passo 4/4, mostrar.** Entregar o roteiro como página do Claude (regra "Todo HTML vira página", em Regras) e, no chat, o teleprompter inteiro em texto corrido e a hipótese em uma linha. Perguntar:

```
1. Aprovar o roteiro
2. Quero ajustar algo
```

Ajuste pedido é cirúrgico: muda só o trecho. Com a aprovação, gravar o estado: fase `roteiro_aprovado`, com duração estimada, cor da legenda, tipo de capa, a lista do que falta e `criacao=conversa`.

**Antes da gravação, o dono leigo** (`⏳ Passo 1/1: conferir a fala com um dono que ouve pela primeira vez.`), como diz "O dono leigo no fim", no topo: só a fala do teleprompter, a recontagem em uma linha e as correções cirúrgicas numa pergunta só. Correção aprovada entra no roteiro (teleprompter, tabela e legenda, se ela repetir a frase) e não volta ao leigo. Depois disso, a Fase 4.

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
2. **Rodada 1 única, sempre na página de escolhas (padrão desde 19/12/2026, pedido do Rodrigo no R057, para Reel, anúncio e remarketing).** Ele clica nas opções numa página com vídeo, áudio e botões, e o chat leva só o link e uma frase. Como montar, criar e ler as respostas: `reels-editar/references/pagina-de-escolhas.md`. Os cinco blocos abaixo dizem **o que preparar**; cada um vira uma pergunta da página, nunca texto no chat. Tudo o que se decide antes da render sai de uma vez (pedido de 04/12/2026, no R046). Antes, sem falar com ele: o Passo 1 da `reels-editar` (`preparar.py`), a leitura da `fala_por_fala.txt` pelo sentido (regravações, improvisos, frases cortadas) e o JSON de edição com o plano (`editar_reel.py` em modo plano). Depois, o material da página, em cinco blocos:
   1. **Cor e legenda, uma folha para cada:** `folhas.py "{PASTA}" cores --t {segundo de rosto}` (o mesmo quadro em oito cores) e `folhas.py "{PASTA}" legendas --t {segundo} --frase ... --chave ... --cor {cor sugerida} --anterior ...` (a mesma cena em doze letras); a pose não é pergunta, vem com a capa. O mockup que mistura os três fica para quando ele pedir a visão geral: `{PY} .claude/skills/reels-editar/scripts/folhas.py "{PASTA}" mockup --frase "{a frase mais forte da fala, como ele disse}" --chave "{o trecho-chave}" --anterior {estilo:cor do Reel anterior},{estilo:cor do outro anterior}` gera `_MOCKUP_R0XX.jpg`: **10 quadros em duas linhas de 5**, cada um com uma pose do fim do vídeo, uma cor e uma legenda diferentes, escritas embaixo. Olhar a folha antes de mandar: pose repetida ou com a mão borrada na frente do rosto se troca com `--tempos` (dez segundos); legenda na cor da camisa some (`--estilos estilo:cor,...`).
   2. **Áudio em quatro versões:** `{PY} .claude/skills/reels-editar/scripts/audio_opcoes.py "{PASTA}" --de {início} --ate {fim}` (um trecho de **8 s** com uma frase, uma pausa e uma respiração; no R046 foram 15,7 s e a comparação passou de um minuto) gera `_AUDIO_R0XX_comparacao.mp4` com Original, Opção 1 (preset `dji`), Opção 2 (sem eco + aprimorar voz 100) e Opção 3 (só reduzir ruído e compressor leve), todas a -14 LUFS, e as versões inteiras em `R0XX_audio_opcao{0 a 3}.wav`. Medir o ruído numa pausa de cada uma: a melhor entra na página como sugestão.
   3. **Trechos:** a lista do que entra e do que sai (tentativas repetidas, frases cortadas, "tchau" do fim), com o tempo final estimado. Quando houver duas versões gravadas da mesma parte (no R046, o final do roteiro contra o improvisado), um vídeo curto `_TRECHOS_R0XX.mp4` com as versões em sequência, o nome de cada uma na tela e o áudio da minha sugestão, e a palavra duvidosa da transcrição dita (no R046, "em vista" no lugar de "à vista"). Sem alternativa, a pergunta `cortes` mostra o vídeo inteiro já cortado e a lista do que saiu vai na frase de apoio.
   4. **Cinco capas em cinco layouts:** escrever as cinco headlines pelas regras de `reels-editar/references/capas-layouts.md` (Urgências Ocultas e Decorados do resumo, afirma e nunca pergunta, uma headline diferente por capa, revisora por baixo), gravar `{EDICAO}/_capas5_R0XX.json` (com `rosto` lido na folha) e rodar `{PY} .claude/skills/reels-editar/scripts/capas.py "{PASTA}" _capas5_R0XX.json`, que gera `_CAPAS5_R0XX.jpg` com `bomba`, `numero`, `antes_depois`, `faixas` e `versus` lado a lado. As capas usam a pose e a cor que eu sugiro no bloco 1; a escolhida é refeita na pose e na cor que ele escolher.
   5. **Motions:** um vídeo de teste curto por motion, no quadro real e com a fala, cada um com os botões "Fica" e "Tirar" (`itens` na página); cartão parado entra como imagem do mockup (`folhas.py "{PASTA}" motions`). Pelo catálogo de `reels-editar/references/motions-novos.md`, cada vídeo usa **pelo menos 2 famílias que não apareceram nos 3 Reels anteriores**, entre as que já estão construídas.
   **A página:** escrever `{EDICAO}/_escolhas_R0XX.json`, rodar `{PY} .claude/skills/reels-editar/scripts/pagina_escolhas.py "{PASTA}"`, conferir as mídias, criar a página e mandar só o link. Toda pergunta leva a minha sugestão. Quando ele escrever "pronto", ler as respostas e os ajustes escritos no banco da página.
   **Com a resposta, sem nova pergunta:** `folhas.py capa --t {segundo da pose} --cor {cor} --salvar` (depois do plano, pela regra do `cor_filtro.json`), `capas.py ... --so {capa}` grava `CAPA_R0XX_Nome.png` na pose e na cor escolhidas, o JSON recebe cor, legenda, áudio (a Opção 1 é `"audio": "dji"`; as outras entram como `audio_limpo`), trechos e capa, e a render começa. As folhas antigas (`cores`, `legendas`, `capa`, uma por mensagem) ficam no script para quando ele pedir só uma delas.
   **Rodadas depois disso:** a 2 é o vídeo final com a capa pronta, na mesma página e no mesmo link (`rodada` 2, botões "Aprovar" e "Quero ajustar"); a 3 é a limpeza da pasta. Antes eram 8 rodadas depois do "gravei".
   Tudo isso nasce em `{EDICAO}`; o PNG da capa aprovada vai para `{PASTA}`. Gravar as escolhas no `{EDICAO}/_edicao_R0XX.json` e no estado (`cor`, `cor_ajuste`, `legenda_estilo`, `cor_legenda`, `capa_pose`, `capa_layout`, `audio` ou `audio_opcao`, `trechos`).
3. Seguir com a skill `reels-editar` (via Skill tool) como sub-skill, a partir do Passo 2: ela suprime o próprio `🔍` e segue com `⏳ Passo X/6`, sem repetir nada do que a rodada 1 já decidiu (cor, legenda, capa, áudio, trechos e motions): vai direto da render à conferência e ao vídeo final. A tabela de takes, o mockup dos motions e o resumo da edição já foram para a rodada 1 (item 2); aqui ela faz a render, a conferência (quadros, zonas, volume e respiração um a um) e entrega o `R0XX_editado.mp4` pela rodada 2 da página de escolhas. A aprovação é sempre do Rodrigo, na página ou aqui na conversa.
4. Depois do vídeo aprovado, atualizar o HTML do roteiro: a duração real no `.meta` e o bloco `id="versao-publicada"` com a fala como foi gravada (a transcrição corrigida da edição), que é a fonte do que foi ao ar. A forma do documento não muda.
5. Gravar o estado: fase `editada`, com duração real, nome do arquivo final e cor da legenda usada.
6. **Limpeza, depois da aprovação do vídeo** (pedido do Rodrigo de 05/11/2026: na pasta ficam só o original e a versão final aprovada, mais o que a peça precisa para ser republicada ou reeditada). Rodar `{PY} {SKILL}/scripts/peca.py limpar R0XX --trabalho` (sem apagar: ele lista), mostrar em uma mensagem o que sai (versões anteriores, prévias, testes, prévias de capa, cópias de transcrição e a pasta de trabalho da edição no computador) e o que fica (bruto, vídeo final, roteiro, capa e telas, legenda, o `_edicao` para reedição e as fotos), mais o que ainda estiver na raiz e vai para `{EDICAO}` (na raiz ficam só os três arquivos), e, com o ok dele, rodar de novo com `--apagar --trabalho`. Registrar no estado `--set edicao.limpeza=true`.

### Fase 6. Publicação (`🔍 Próximo passo: programar o R0XX no YouTube, no Instagram e no Facebook (5 passos). Tempo estimado: 6 a 10 minutos.`)

1. Data e hora vêm do brief (padrão 19h). Conferir a linha da grade com as duas peças anteriores e a seguinte: se a regra quebrar, trocar a capa, não a data.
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

Carrossel da Linha Editorial: terça, quinta, sábado e domingo às 12h, **relacionamento com a base** (decisão do Rodrigo em 26/11/2026): quem já segue conhece o Rodrigo, aprende, interage e comenta, e isso constrói autoridade. Não é ponte para a Sessão (a Sessão é outro funil). Cada dia tem o seu modelo, de um repertório de oito, e a medida principal é o comentário (`regras-da-linha.md`, seção 16). Não tem gravação: o que o Reel resolve na pausa e na edição, o carrossel resolve na produção (fundos e lâminas), sem depender do Rodrigo. Vai para a base na leva semanal da campanha de relacionamento (conjunto só de carrosséis). Anatomia do HTML e nomes de arquivo em `references/roteiro-carrossel.md`; nota pela `{CARROSSEIS}/REGUA-NOTA-CARROSSEIS.md`.

### Fase 1. Brief (`🔍 Próximo passo: ler o brief do C### e os últimos carrosséis (1 passo). Tempo estimado: cerca de 20 segundos.`)

1. Rodar `{PY} {SKILL}/scripts/peca.py brief C012`. Para carrossel, além da linha das Diretrizes e das vizinhas na grade (carrossel conta como capa de número), ele devolve os carrosséis recentes com o **layout** de cada um (o nome que fica no comentário do CSS, ex.: "etiqueta de cozinha", "placar de duas colunas") e o texto da capa, para a rotação não repetir.
2. Peça fora das Diretrizes: perguntar o assunto e a data em uma mensagem. O horário é 12h.
3. Ler, da base de conhecimento, só o que o brief aponta (uma aula já publicada, uma seção de `ganchos-consolidados.md`, uma notícia com fonte). Carrossel que nasce de aula de quarta (ex.: "Aula R032") lê a seção 1 do roteiro daquela aula: a conta que o carrossel vai desdobrar em lâminas já está lá.
3.1. **Quando é feito (11/11/2026) e de onde vem o tema (17/11/2026).** O carrossel é feito no dia da publicação. O tema é o da linha principal; os trends do dia não são lidos. Só quando o papel do dia é notícia, buscar o fato do setor das últimas 48 horas, com fonte primária, como porta para um território da linha principal; dado esperado que ainda não saiu não segura a peça. Regra em `regras-da-linha.md`, seção 4.1.
4. Mostrar o brief em até oito linhas e seguir para a Fase 2.

Criar a pasta e gravar o estado: `{PY} {SKILL}/scripts/peca.py estado C012 --nome NomeEmCamelCase --fase brief --brief`.

### Fase 2. A ideia e o esqueleto (criação em conversa)

0. Antes, `{PY} {SKILL}/scripts/peca.py resultados --trilha C`: carrossel vencido sem leitura é lido (orgânico pela tela do post e pago pela leva da base) e gravado. Uma linha ao Rodrigo com o que os últimos deram.
1. **A ideia.** O papel do dia (`regras-da-linha.md`, seção 16: terça interagir, quinta e sábado aprender, domingo te conhecer) é ponto de partida, não molde. Se o Rodrigo trouxe o tema, é ele. Se não, eu trago **uma** ideia da base (Sessão ou mentoria, com o código e o número), longe do tema dos três últimos carrosséis e do Reel vizinho.
2. **O esqueleto, em cinco linhas** (`references/inegociaveis-da-linha.md`): a cena, a virada, o número ou exemplo, a lição (nos dias de aprender, uma ação que o dono cumpre hoje) e a pergunta do fim ligada ao tema. Mais a lista das lâminas, uma linha por lâmina, cada uma com uma ideia nova. Uma pergunta: aprova o esqueleto?
3. Com o sim, gravar o estado: fase `angulo`, `--set layout=... --set fundo=... --set linha=... --set tom=...` e a hipótese em uma linha (`--set hipotese.texto="..." --set hipotese.metrica=comentarios --set hipotese.alvo=3`).

### Fase 3. Lâminas, legenda e nota (`🔍 Próximo passo: escrever o C### em HTML com as lâminas, a legenda e a nota (3 passos). Tempo estimado: 3 a 5 minutos.`)

**Passo 1/3, o HTML.** Escrever `{PASTA}/Carrossel_###_Nome.html` pela anatomia de `references/roteiro-carrossel.md`: copiar o esqueleto de um carrossel recente (variáveis de cor, `.s` de 1080 x 1350, `.pg` com X/X, `.chip`, `body.solo` e o script do `?s=`), dar nome ao layout no comentário do CSS, e escrever as lâminas no número que o esqueleto aprovado pede (6 a 8): capa com uma frase de até 8 palavras e no máximo uma linha de apoio, sem fonte e sem segundo bloco; lâmina 2 como segundo gancho; uma ideia por lâmina, com a frase que puxa a próxima; a última lâmina com o pedido que abre conversa (uma palavra, A ou B, a experiência dele; "salva" só na ferramenta). Números exatos, com separador; nada abaixo do bloco inferior quando houver foto. O bloco `.ficha` no topo do HTML (escondido no modo solo) guarda o brief, a legenda e os prompts de fundo. A legenda vai também em `legenda.txt`, que é o que a publicação envia.

**Passo 2/3, a copy.** Escrever lâminas e legenda uma vez, a partir do esqueleto aprovado, no jeito das falas do Rodrigo. A revisora (via Skill tool) e `conselho.py lingua --trilha C` corrigem o que é mecânico, por baixo. Sem avaliadores, sem árbitro, sem voltas, sem molde de estilo. Conferir: nenhuma lâmina repete a anterior com outras palavras.

**Passo 3/3, mostrar.** Antes de gerar fotos e lâminas, mostrar o texto das lâminas e a legenda no chat. Perguntar:

```
1. Aprovar o texto
2. Quero ajustar algo
```

Ajuste é cirúrgico. Com a aprovação, gravar o estado: fase `roteiro_aprovado`, com layout, fundo e `criacao=conversa`. As fotos podem ser geradas enquanto ele lê, porque não dependem do texto. Com o texto aprovado, chamar o dono leigo ("O dono leigo no fim", no topo) com o texto das lâminas e a descrição das fotos, enquanto a Fase 4 corre.

### Fase 4. Produção (`🔍 Próximo passo: produzir as lâminas do C### (2 passos). Tempo estimado: {cerca de 30 segundos sem foto | 5 a 8 minutos com fotos do Gemini}.`)

**Passo 1/2, os fundos (só quando o caminho escolhido usa foto).** Foto não é padrão nem exceção: é um dos formatos do repertório, decidido na Fase 2 pela sequência do que já está postado e programado (o C010 v1 foi reprovado em 05/11/2026 porque era o quarto carrossel seguido só em tipografia e cor, depois do 007, 008 e 009: "parecido com o anterior, sinto falta de imagens"). Pelo Claude in Chrome, no Gemini, com a conta rodrigo.haertel@docustoaolucro.com (conferir a conta na tela antes de gerar). Uma conversa só para todas as fotos, para a luz não mudar. Cada prompt do `.ficha`: foto **sem texto**, **com gente trabalhando** (pedido do Rodrigo em 26/11/2026: "sempre senti falta das pessoas nas imagens"; a mesma família ou equipe em todas as lâminas, ninguém olhando para a câmera, rostos naturais; restaurante moderno e bem cuidado do Brasil de 2026, nada velho ou descascado; para manter as mesmas pessoas, conversa nova com as fotos de referência enviadas), luz de dia clara, proporção pedida no prompt ("VERTICAL 4:5" para lâmina inteira; horizontal 3:2 para a metade de cima). Baixar e renomear para `Carrossel_###_Nome_fundo_0N.jpg` na pasta. Quando o Chrome barrar o download em série, usar o caminho da memória `carrossel-convencao-arquivo` (abrir a imagem pelo link direto, canvas, área de transferência e salvar pelo PowerShell). Capa com rosto usa foto real do Rodrigo (`Carrossel_###_Nome_foto_capa.jpg`), nunca gerada; se não houver foto adequada na pasta ou no kit, pedir uma a ele em uma mensagem e esperar.

**Passo 2/2, as lâminas.** Rodar `{PY} {SKILL}/scripts/laminas.py "{PASTA}"`: ele abre o HTML no Chrome sem janela, uma lâmina por vez (`?s=N`), grava `Carrossel_###_Nome_01.png` a `_08.png` em 1080 x 1350 e monta a prévia `_previa_###.jpg` (quatro por linha). Abrir a prévia e conferir: todo texto dentro da lâmina, acentos certos, X/X em todas, bloco inferior na mesma altura em todas as lâminas de conteúdo, fonte carregada (Inter, não a fonte do sistema). Problema → corrigir o HTML e rodar de novo.

Mostrar a prévia com `SendUserFile` e, junto, o que o dono leigo achou (a recontagem em uma linha e as correções cirúrgicas, cada uma com antes e depois). Com correções, perguntar primeiro quais aplicar, aplicar no HTML, rodar `laminas.py` de novo e mostrar a prévia nova. Sem correções (ou depois delas), perguntar:

```
1. Aprovar e programar
2. Quero ajustar algo
```

Gravar o estado: fase `editada` (lâminas aprovadas), com o número de lâminas e se houve fundo gerado.

### Fase 5. Publicação (`🔍 Próximo passo: programar o C### no Instagram, no Facebook e no YouTube (5 passos). Tempo estimado: 5 a 7 minutos.`)

1. Data e hora do brief (12h). Conferir a grade: as duas peças anteriores e a seguinte, com o carrossel valendo como capa de número.
2. **Ficha 🛡️ única**, e esperar o "sim": código, dia e hora, as lâminas (nomes e tamanho total), primeiros 125 caracteres da legenda, tamanho e hashtags, canais (Facebook Rodrigo Haertel, Instagram rodrigohaertel e post de imagens no YouTube @RodrigoHaertel, no mesmo dia e hora), "Compartilhar no Story do Facebook" ligado, a troca de "me segue" por "se inscreve no canal" na legenda do YouTube (quando houver), alertas. Reversível até o horário, pelo Planner e pela aba Programado do YouTube.
3. Carregar as ferramentas do Chrome em uma chamada `ToolSearch` (`tabs_context_mcp, tabs_create_mcp, navigate, computer, find, read_page, file_upload, javascript_tool, get_page_text, browser_batch`) e seguir o roteiro de `references/roteiro-carrossel.md`, seção "Planner": abrir o calendário, Criar post, conferir "Postar em" com os dois canais, preparar o campo de arquivo (sobrescrever `HTMLInputElement.prototype.click` e `showPicker` para o input de arquivo ficar no DOM sem abrir a janela do Windows), clicar em Adicionar foto/vídeo por JavaScript, achar o input com `find` e subir as lâminas com `file_upload` em ordem (até 10 MB por chamada), conferir a contagem e a ordem na prévia, digitar a legenda de `legenda.txt` pela coordenada e conferir com `javascript_tool`, ligar "Definir data e hora", data pelo calendário e hora nos spinbuttons dos dois canais, conferir, botão azul **Programar**, fechar o aviso de turbinar em "Talvez mais tarde". Nunca "Compartilhar agora" nem "Publicar agora".
4. Confirmar os dois cards no dia e na hora.
5. **YouTube** (desde 04/12/2026, decisão do Rodrigo): na mesma conversa do Chrome, programar o post de imagens na aba Posts do canal, com as mesmas lâminas, a legenda de `legenda.txt` ("me segue" vira "se inscreve no canal") e o mesmo dia e hora, pelo roteiro de `references/roteiro-carrossel.md`, seção 8. Conferir na aba Programado o dia, a hora e o número de imagens. Gravar o estado: fase `programada`, com data e hora, e `--set publicacao.youtube="post de imagens programado, {N} imagens"`.

Se a aba travar com "Cannot access a chrome-extension:// URL", esperar até um minuto sem recarregar e tentar de novo; se não liberar, pedir ao Rodrigo um clique na aba.

### Fase 6. Fechamento (`⏳ Passo 1/1: fechar a peça.`)

1. Perguntar se pode mover `{PASTA}` para `{CARROSSEIS}/Publicados/`, avisando na mesma pergunta que a prévia `_previa_###.jpg` sai (fica o HTML, as lâminas, os fundos e a legenda). Mover e limpar (`peca.py limpar C### --apagar`) só com o ok.
2. Registrar o carrossel (código, tema, layout, tom) na memória de rotação `carrossel-convencao-arquivo`, e lição nova em `references/regras-da-linha.md` ou na régua.
3. Gravar o estado: fase `publicada`. Encerrar com três linhas: o que sai e quando, a hipótese e as datas de leitura (3º e 7º dia; comentários, curtidas, compartilhamentos e salvamentos, somando o orgânico do post e o pago da leva da base, por mil pessoas alcançadas; os comentários e as curtidas do post no YouTube entram numa linha à parte, sem somar com o Instagram) e a próxima peça do calendário.
4. **A leitura do 3º e do 7º dia** entra no estado desta peça (`resultado.d3`, `resultado.d7`, `resultado.bateu`, `resultado.licao`; seção 12 do conselho).

```
✅ Concluído: C### programado para {dia} às 12h no Instagram, no Facebook e no YouTube. Caminho: meus-produtos/linha-editorial/entregas/carrosseis/Publicados/Carrossel_###_Nome/.
```

---

## Trilha A. Anúncio em vídeo do Dono 14%

Anúncio de conversão da mentoria: vende a Sessão Estratégica de uma hora (desde 13/11/2026, página /sessao60), para dono de restaurante que fatura mais de R$ 100 mil por mês, em teste de 7 dias a R$ 60 por dia. A espinha é a do Reel (brief, ângulo, roteiro com nota, pausa para a gravação, edição, publicação, fechamento), com três diferenças: o brief vem da leva (não das Diretrizes), a edição carrega motion e tag fixa, e a publicação é uma escrita na conta Meta, que passa pelo gate 🛡️ do CLAUDE.md. Anatomia em `references/roteiro-anuncio.md`; regras em `references/regras-do-anuncio.md`; nota pela `{CRIATIVOS}/REGUA-NOTA-ANUNCIOS.md`.

**Desde 11/12/2026, todo anúncio sai com três headlines e três ganchos** (seção 8 de `references/roteiro-anuncio.md`): o Rodrigo escolhe uma headline, que vai na capa e no título da Meta, e grava os três ganchos sobre o mesmo corpo. Saem três versões do vídeo (`A##_G1` a `A##_G3`), cada uma com a sua capa (Rodrigo, 25/12/2026), e o teste mede o conjunto de gancho e capa.

**Dois modos (Rodrigo, 17/12/2026).** O modo é decidido na Fase 1 e gravado no estado (`--set modo=tema` ou `--set modo=brief_fechado`):

| | **Tema** (padrão) | **Brief fechado** |
|---|---|---|
| Quando | Anúncio que nasce da linha ou da leva | Tarefa do plano de ação da mentoria, ou o Rodrigo chega com o criativo já definido |
| Ângulo | Mandala aberta, olhando as dores maiores (`{CRIATIVOS}/../anuncios/dores-mais-citadas-sessoes-mentoria.md`) | O da tarefa, sem propor outro |
| Fase 2 | Rodada de três a cinco opções | Pulada |
| Fase 3 | Conselho inteiro | Conferência da língua, `revisor-anuncio` com nota 9 ou mais e o dono leigo cego |
| Saída | Três ganchos sobre um corpo | Três ganchos sobre um corpo, e variações do corpo quando a tarefa pedir |

Nos dois modos valem o filtro só acima de R$ 100 mil, o CTA campeão, os 14% como Decorado, nenhuma pergunta no gancho e nenhum teto de duração (`references/regras-do-anuncio.md`, seções 1, 2, 4 e 5).

### Fase 1. Brief (`🔍 Próximo passo: ler o brief do A## e as peças recentes da conta (1 passo). Tempo estimado: cerca de 20 segundos.`)

1. Produto ativo `dono-14`; ler `meus-produtos/dono-14/resumo-produto.md` (o contexto padrão do CLAUDE.md).
2. Rodar `{PY} {SKILL}/scripts/peca.py brief A58`. Ele procura a peça nos `briefing-*.html` da pasta de criativos (o mais recente primeiro) e devolve a linha dela (título, ângulo pela Mandala, gancho e prova, fonte, teste e capa), as outras peças da mesma leva e os **anúncios recentes** (código, título, nota, Mandala, conceito nomeado, inimigo), que servem para não repetir DNA.
3. Sem briefing com o código: perguntar em uma mensagem qual é o ângulo e a prova que ele quer (notícia com fonte, pesquisa dos 482, jornada de 5 a 14, uma ideia da call de copy), e seguir. Não inventar a leva.
4. Ler o cockpit só pela tabela do mapa (`meus-produtos/dono-14/trafego/analise/historico-criativos-a30-a38.html`) e, se existir, a régua de veredito em `meus-produtos/dono-14/trafego/reguas-criativos.md`. Não reler os roteiros antigos inteiros: o brief já trouxe o resumo.
5. **No brief fechado:** copiar a tarefa como ela veio (avatar, objetivo, momento de consumo, itens do criativo, o que evitar) e apontar em uma linha o que nela contraria uma decisão do Rodrigo; vale a decisão dele (ex.: a tarefa sugere pergunta no gancho, e ela vira afirmação). Item da tarefa que ficou sem definição se pergunta agora, antes de escrever.
6. Mostrar o brief em até oito linhas, com o modo e o momento de consumo, e seguir para a Fase 2 (no brief fechado, para a Fase 3). Se algo contrariar `regras-do-anuncio.md` (promessa acima do teto, caso de terceiro como filtro, tema fora do domínio, 13 solto), apontar antes.

Criar a pasta e gravar o estado: `{PY} {SKILL}/scripts/peca.py estado A58 --nome "Mentoria - 9x16" --fase brief --brief`.

### Fase 2. As opções da linha principal (`🔍 Próximo passo: montar as opções do A## com a Mandala, o desempenho e a base (1 passo). Tempo estimado: 2 a 3 minutos.`)

**Só no modo Tema.** No brief fechado, gravar a fase `angulo` com a tese da tarefa, a Urgência Oculta, o tipo da Mandala e a hipótese, e ir para a Fase 3.

0. **O resultado primeiro:** `{PY} {SKILL}/scripts/peca.py resultados --trilha A`. Anúncio com teste vencido sem leitura é lido no caderno do Ultron e no Jarvis e gravado no estado dele antes de seguir.
1. Montar a rodada 0 pela seção 3 de `references/conselho.md`: `{PY} {SKILL}/scripts/conselho.py fontes --trilha A`, as dores mais citadas nas Sessões e na mentoria (`{CRIATIVOS}/../anuncios/dores-mais-citadas-sessoes-mentoria.md`: a opção nasce das maiores), as Urgências Ocultas, os Decorados e as objeções do `resumo-produto.md` do Dono 14%, o caderno do Ultron (seções 4 a 7: o que vende, o que não vende, a conferência da próxima peça), `conselho.py base --tema "..."` para os trechos dos donos (objeções e dores) e a `copy-anuncio` (pela ferramenta de skills, fase Conversão ou Remarketing) só para as ideias de ângulo pela Mandala. Ler também `references/panorama-angulos-dono14.md` (o mapa de 07/12/2026: Mandala saturada e nunca usada, matriz de 24 casas, nicho × ângulo, banco de ganchos e pendências): pelo menos uma das opções sai de uma casa vazia ou de um tipo da Mandala nunca usado, e quando uma casa for testada, o código e o veredito entram lá.
2. Propor **de três a cinco opções**, cada uma nas sete linhas do conselho (território e Mandala, Urgência Oculta, tese, cena com o trecho da base e o código, a peça parecida da ficha e o resultado dela, a hipótese em CPL de perfil e cadastros de perfil, os dois colchetes do CTA campeão preenchidos), mais a primeira frase falada (gancho simples: tensão nas 6 primeiras palavras, até 15 palavras, QUEM dentro da frase; o TAMANHO e o "dono de restaurante" literal na primeira frase do corpo, em segunda pessoa; seção 8 de `references/roteiro-anuncio.md`), o mecanismo de prova no corpo (dado com fonte e data, demonstração ou inimigo com virada) e a textura de gravação (em casa ou no escritório; a cena de restaurante entra por motion ou tela dividida, ver `references/regras-do-anuncio.md`).
3. Conferir cada opção contra os recentes do brief, a seção 6 do caderno do Ultron e a seção 3 de `regras-do-anuncio.md`: DNA de peça aposentada fora (o "de cabeça eu não sei" do A47, o personagem quebrando do A48, o faturamento em terceira pessoa do A50), Mandala que rotaciona, teto de promessa, nada político.
4. Recomendar uma, com o dado em uma frase, e perguntar qual ele quer (opções numeradas, mais "misturar" e "outro caminho"). **Quem escolhe a tese é ele.** Os três ganchos da peça (desde 11/12/2026) nascem na Fase 3, dentro da tese escolhida aqui. Gravar o estado: fase `angulo`, com a tese, a Urgência Oculta, o tipo da Mandala, o código do trecho da base e a hipótese (`--set hipotese.texto="..." --set hipotese.metrica=cpl_perfil --set hipotese.alvo=170`).

### Fase 3. Roteiro, nota, capa e plano de edição (`🔍 Próximo passo: escrever o roteiro do A## com nota, legenda da Meta, capa e plano de edição (4 passos). Tempo estimado: 3 a 5 minutos.`)

**Passo 1/4, o roteiro.** Escrever `{PASTA}/A## - Mentoria - roteiro.html` pela anatomia de `references/roteiro-anuncio.md`, copiando a estrutura do A52: `.meta`, nota, a prova número por número (com a tabela "como está na notícia / como vai na peça" e "o que a peça não diz"), as premissas aplicadas, A legenda da Meta, B as três headlines (com a recomendada), B2 os três ganchos falados em colunas, C roteiro em beats com a coluna "Na tela", D capa com os valores em pixel, E direção visual, F locução com contagem, H plano de edição com motion (um bloco por efeito, a palavra de entrada e o número exato; efeito inédito marcado), checagem Light Copy e teto de promessa, "o que o revisor marcou", "como será julgado" e "a leva".

**Passo 2/4, a copy, a revisão e o conselho** (`references/conselho.md`, seções 4 a 7, nesta ordem):
1. `{PY} {SKILL}/scripts/conselho.py falas --trilha A --tema "..."` (ou `--trilha RM`): ler o A39 e o A51 como foram ao ar e as falas publicadas mais parecidas antes de escrever.
2. A skill `copy-anuncio` (via Skill tool), só para a tese escolhida, com o brief respondendo a entrevista dela (produto ativo `dono-14`, perpétuo, Meta Ads, vídeo, fase Conversão, ou Remarketing na trilha RM, tipo da Mandala da tese), dá a estrutura de vídeo e o CTA por fase; as três variações e a geração visual dela não rodam. A locução, a legenda da Meta, a headline e a descrição são escritas no jeito das falas lidas.
3. A peça inteira (roteiro, legenda, as três headlines, os três ganchos, capa e tela) passa pela skill `revisor-anuncio` (via Skill tool, com o código da peça e o caminho do HTML): o que é mecânico ela corrige, o resto ela devolve como decisão com a correção escrita, e essas decisões vão para "o que o revisor marcou e não corrigiu" no HTML. As conferências da seção 4 de `roteiro-anuncio.md`, uma a uma.
4. A locução e a legenda em texto puro na pasta de rascunho, `conselho.py lingua {arquivo} --trilha A` (ou `RM`). Nenhum "proibido" segue.
5. **No brief fechado, só o dono leigo cego** (seção 6 do conselho); o que ele não entender ou não souber recontar é corrigido e a peça vai ao Rodrigo. **No modo Tema:** o dono leigo cego e o guardião numa mensagem só, depois o árbitro, que lê o caderno do Ultron e a saída de `peca.py resultados --trilha A`; aplicar o que ele decidir. Só segue com o veredito "vai ao Rodrigo". Teto de três versões e meta de 90 minutos do brief à aprovação (seção 10 do conselho): o gargalo do anúncio é peça nova no ar, não roteiro mais polido.

Os inegociáveis do anúncio são os da seção 11 do conselho; o resto das regras é ferramenta, usada quando serve ao fio. A nota do `revisor-anuncio` pela `REGUA-NOTA-ANUNCIOS.md` fica registrada, sem inflar: nota de 9 ou mais só com os três testes aprovados (o Rodrigo não grava anúncio abaixo de 9; regra de 11/11/2026). A diferenciação compara anúncio só com anúncio, e remarketing só com os RMs do mesmo conjunto; entre A## e RM a repetição é livre. Reprovação do Rodrigo vira lição em `regras-do-revisor.md` do produto, como a `revisor-anuncio` pede.

**Passo 3/4, a capa e o efeito novo.**
- Capa: `_CAPA_A##_Nome.html` **no mesmo padrão das capas dos Reels** (molde: `_CAPA_R040_*.html`; regra do Rodrigo de 19/11/2026, no A57: "as capas dos Reels são muito melhores"). 1080 x 1920, tag pílula verde DONO DE RESTAURANTE com o tamanho (+ DE R$ 100 MIL POR MÊS) em y 330, título curto em duas linhas logo abaixo (até y 630, acima da cabeça), Inter Black, a primeira linha em manteiga ou verde e a segunda em terracota, sombra escura descendo do topo só atrás do título, foto do quadro do fim do vídeo embaixo, sem bloco de cor sobre o rosto. Base escura ou creme, alternando com a capa anterior. O título da capa é a headline que o Rodrigo escolheu entre as três (até a escolha, a capa não é desenhada). Cada gancho tem a sua capa, três desenhos diferentes (Rodrigo, 25/12/2026). A foto entra na Fase 5. O padrão antigo dos anúncios (linha branca e resposta em amarelo `#f2c14e` sobre degradê verde embaixo) está aposentado.
- Efeito de tela que ainda não existe no motor da `/reels-editar`: anotar no plano de edição e, antes da gravação, construir e provar em `_teste_motion_A##.mp4` com um bruto antigo, pela `/reels-editar` (sub-skill). Sem aprovação do visual, o roteiro não vai para gravação.

**Passo 4/4, mostrar.** O HTML como página do Claude (regra "Todo HTML vira página", em Regras) e, no chat, o que a seção 9 do conselho manda (a tese escolhida e a linha de fio, a hipótese, o trecho da base que sustenta a cena, o dado que autoriza a peça, o veredito do árbitro, o que ele recusou, onde eu discordei), a nota com os três pontos mais fracos, "o que o revisor marcou e não corrigiu" e a locução inteira em texto corrido (com a contagem de palavras e os dois tempos, a 2,2 e a 2,24 palavras por segundo). Mostrar também, em bloco próprio, **as três headlines** (frase, mecanismo, por que deve dar CTR, risco, a recomendada marcada) e **os três ganchos** (frase, tipo, origem, segundos), cada gancho emendado na primeira frase do corpo. Perguntar:

```
1. Aprovar o roteiro com a headline 1
2. Aprovar o roteiro com a headline 2
3. Aprovar o roteiro com a headline 3
4. Quero ajustar algo
```

Ajuste é cirúrgico (versão N registrada no cabeçalho, com data). Ao tirar uma frase, conferir capa, título dos 3 s, headline e legenda na mesma hora. Com a aprovação, gravar o estado: fase `roteiro_aprovado`, com a headline escolhida (`--set roteiro.headline="..."`), os três ganchos (`--set roteiro.ganchos.G1="..."`, G2 e G3), nota, Mandala, duração estimada, cor da legenda, pendências (dado a confirmar, foto, efeito a construir), `conselho.versao=4`, `conselho.versoes_mostradas`, `conselho.intervencoes_rodrigo` e `conselho.correcoes`.

### Fase 4. Pausa para a gravação

Uma mensagem só, e esperar:

- O que gravar, num arquivo só e nesta ordem: o gancho 1, o gancho 2, o gancho 3 e o corpo uma vez, com três segundos de silêncio entre um gancho e o próximo (os três ganchos e o corpo vão escritos na mensagem, prontos para ler).
- Onde e como: em casa ou no escritório (desde 11/12/2026 "lugar real" deixou de ser regra; a cena de restaurante entra na edição por motion ou tela dividida); quando der, gancho andando pelo corredor, câmera acompanhando, olhar direto, sem zoom; da cena em diante sentado, câmera parada, rosto cheio. Espaço acima da cabeça e ao redor dos ombros. Errou, respira e repete a frase inteira. Lapela com folga para não saturar. Se ele quiser, cronometrar a locução antes.
- As fotos da capa, no mesmo lugar, logo depois do take: seis a oito, a expressão combinada com a capa (sério e olhar direto para notícia ruim), mãos fora da zona do texto, microfone fora do quadro.
- O print da notícia, quando houver prova em página real.
- Onde salvar: `{PASTA}` (caminho absoluto, texto copiável), com o código na frente do nome do vídeo, e avisar com "gravei".

Nada mais acontece até ele voltar.

### Fase 5. Edição (`🔍 Próximo passo: editar o A## do bruto ao vídeo final (6 passos). Tempo estimado: 4 a 6 minutos.`)

1. Confirmar o bruto na pasta (`peca.py estado`). Mesma ordem do Reel (19/11/2026): cor, legenda e só depois a capa, escolhida entre os quadros do fim do vídeo já na cor escolhida (`folhas.py` com `cores`, `legendas` e `capa`, ver a Fase 5 da trilha R). Exportar `CAPA_A##_Nome.png` com o bloco de título do vídeo (regra do A52 na `/reels-editar`). Antes da render, o mockup dos motions (`folhas.py motions`, mais o vídeo de teste de cada efeito animado, já no quadro). **Tudo isso vai para o Rodrigo numa página só, a página de escolhas, como no Reel (padrão desde 19/12/2026, `reels-editar/references/pagina-de-escolhas.md`):** áudio, cor, legenda, capa, cortes e motions com botões, e no chat só o link. No anúncio, os três ganchos entram como `itens`, um vídeo cortado por gancho ("Fica" ou "Tirar").
2. Acionar a skill `reels-editar` (via Skill tool) como sub-skill, com o código `A##`, uma vez por gancho e com uma transcrição só (seção 8 de `references/roteiro-anuncio.md`): a primeira versão remove G2 e G3 no `remover`; as outras duas são cópias do `_edicao_A##.json` que trocam só o `remover`, o plano do gancho e o nome do arquivo final, renomeado para `A##_G{n}_editado.mp4` depois de cada render. A skill ela reconhece a pasta do anúncio, transcreve, monta o `_edicao_A##.json` a partir do plano de edição (tag fixa "DONO DE RESTAURANTE" do segundo 3 ao fim, capa no primeiro quadro, `titulo_sem_entrada`, cartões em tela dividida com fundo vidro, número falado igual ao da tela, positivo em verde, até cinco cartões), leva os takes e os motions para a página de escolhas, renderiza, confere e entrega as três versões pela rodada 2 da mesma página, uma pergunta por gancho, com os `A##_G{n}_editado.mp4`. Versão palco só se ele pedir uma B de teste.
3. **Ficha do publicado**, para cada uma das três versões, pela transcrição do vídeo final: duração real, ritmo e **o segundo em que o filtro de faturamento é falado**. Acima de 15 s, avisar antes de seguir (cortar ou regravar o gancho); é o que separou o A47 do A48. Conferir também que a pílula com DONO DE RESTAURANTE e o tamanho está no primeiro quadro de cada versão.
4. Atualizar o HTML: seção "I. Gravado em dd/mm. Notas para o editor" (take, duração, o que mudou da locução, versão escolhida) e a duração real no `.meta`.
5. Gravar o estado: fase `editada`, com duração real, segundo do filtro, arquivo final e cor da legenda.
6. **Limpeza, depois da aprovação do vídeo**, igual à do Reel: `peca.py limpar A## --trabalho` para listar, mostrar o que sai e o que fica (os recortes e cartões que o `_edicao` usa ficam; versões anteriores, testes de motion, prévias de capa e a cópia da transcrição saem), ok do Rodrigo, `--apagar --trabalho`. Uma versão B (palco) só fica se ele pediu teste A contra B. Registrar `--set edicao.limpeza=true`.

### Fase 6. Publicação na conta (`🔍 Próximo passo: criar o teste do A## na conta de anúncios e conferir no Gerenciador (5 passos). Tempo estimado: 9 a 15 minutos, mais o envio do vídeo.`)

**Passo 1/5, conexão e mídia.** Ler `META_AUTH_MODO` e conferir `FB_AD_ACCOUNT_ID` pelo padrão da seção "LEITURA SEGURA DO .env" do CLAUDE.md (`grep -q`, nunca mostrar valor); vazio ou inválido, acionar `/trafego-conexao` e voltar. No `MCP_CONECTOR`, primeiro conferir se os três vídeos (`A##_G1_editado.mp4` a `A##_G3_editado.mp4`) e `CAPA_A##_Nome.png` já estão na biblioteca (`ads_get_ad_videos` e `ads_get_ad_images`, pelo nome; a `/reels-editar` pode ter enviado). Se faltar algum, enviar pelo envio de mídia da lacuna L1 da skill `trafego-conexao` (atualizado em 20/11/2026), com o envio como uma linha do bloco 🛡️ do Passo 3: (a) envio direto pela skill (`ads_create_upload_url`, `curl --data-binary` e `ads_finalize_upload`); se a Meta responder que a ferramenta está em liberação, (b) janela de envio do conector (`ads_creative_upload_media` com `LOCAL_FILE`), em que o Rodrigo clica em "Choose files", escolhe os quatro arquivos da pasta da peça (passar o caminho absoluto), clica em "Continue" e envia; (c) só se os dois falharem, Biblioteca de mídia do Gerenciador. Depois, achar cada vídeo pelo título e esperar `status.video_status` `ready`, e a capa pelo nome (hash). No `APP`, subir pelo `curl` (um por chamada, `graph-video` para o vídeo, token por substituição) e esperar `video_status` `ready`.

**Passo 2/5, o plano do teste.** Ler com `ads_get_ad_entities` a campanha ABO do Dono 14% e o último conjunto aprovado (A51 ou A52): id, `targeting`, otimização, atribuição, UTM do anúncio. Montar o plano: conjunto `A## - Frio 25-55 - Feed+Reels` copiado dele, verba perguntada ao Rodrigo neste passo (decisão em aberto desde 11/12/2026: R$ 30 por gancho, R$ 90 no conjunto, ou R$ 60 divididos nos três), do dia seguinte 00h01 ao sétimo dia 23h59; três criativos, um por versão (`A##_G1_editado.mp4` a `A##_G3_editado.mp4`), cada um com a capa do seu gancho como miniatura, legenda A, a headline escolhida e a descrição B, botão Saiba mais, link `/sessao60` com os UTMs do padrão, "vários anunciantes" desligado; três anúncios `A##-G1`, `A##-G2` e `A##-G3` em rascunho ou pausados. Peça antiga de gancho único: R$ 60 por dia e um anúncio `A##`. Conferir a regra "no máximo duas peças novas por vez" e dizer o que sai.

**Passo 3/5, o gate.** Mostrar o bloco 🛡️ no formato do CLAUDE.md (operação, endpoint humano, objetos, o que vai mudar linha por linha com valores, reset de aprendizado: não, porque é conjunto novo; reversível: sim, pausando) e **esperar o "sim"**. Um bloco para o lote inteiro (conjunto, criativo e anúncio). O bloco já lista, como última linha, os ajustes à mão no Gerenciador do Passo 5 (vários anunciantes desligado, link de exibição, capa como miniatura): eles levam o anúncio à configuração aprovada e não pedem outro "sim". Nunca mostrar `curl` nem token.

**Passo 4/5, criar e conferir por código.** Com o "sim": `ads_create_ad_set` (com `source_adset_id`, orçamento na unidade que o schema pedir, datas, `advantage_audience` 0 e `advantage_audience_off_reason` ADVERTISER_REQUESTED_OFF), `ads_create_creative` (vídeo, miniatura, página, Instagram, textos, botão, link, `contextual_multi_ads` OPT_OUT se o schema aceitar), `ads_create_ad`. Conferir `active_errors`. O conector cria em **rascunho**: dizer isso com todas as letras; quem publica é o Rodrigo no Gerenciador, ou a skill com `ads_activate_entity` na campanha, só com um segundo "sim" explícito dele. Depois, ler tudo de volta com `ads_get_ad_entities` (`object_state` draft) e `ads_get_creatives`, e conferir orçamento, datas, targeting, otimização, UTM, vídeo de cada gancho, textos e status. A capa por posicionamento se confere pelo `ads_get_ad_preview` (Instagram Reels, Facebook Reels, feed). No modo `APP`, os mesmos passos por `curl`, um por chamada.

**Nunca abrir o rascunho do conector no editor do Gerenciador** (A58, 13/12/2026). O editor abre o rascunho pela metade (link, texto e mídia vazios, formulário instantâneo sugerido) e salva sozinho uma versão mexida do criativo. Rascunho se confere só por código e pela prévia. Se abriu, devolver o criativo aprovado com `ads_update_entity` (`{"creative":{"creative_id":"..."}}`) e ler de novo.

**Passo 5/5, publicar e conferir pelo Chrome** (regra do Rodrigo de 13/12/2026, no A58: "ter essa checagem sempre também pelo Chrome"). Publicado, o anúncio abre inteiro no editor. Antes disso a conferência é "mais ou menos".
1. Com o segundo "sim" explícito do Rodrigo, `ads_activate_entity` no conjunto com `object_ids` (o conjunto e os três anúncios) e `publish_as_active` false. A entrega só começa na hora marcada do conjunto. Ler de volta: tudo `ACTIVE` e `IN_PROCESS`.
2. Pelo Claude in Chrome, abrir cada anúncio em `https://adsmanager.facebook.com/adsmanager/manage/ads/edit/standalone/?act={conta}&selected_ad_ids={id}` (os outros se abrem pela árvore da esquerda). Esperar uns 15 segundos e ler os campos com `javascript_tool`: o checkbox cujo rótulo tem "vários anunciantes", os campos com placeholder "Insira o URL" e "Insira o link para mostrar", o texto "Configuração do criativo (0/3)", os rádios marcados, "Anúncio em parceria", "Otimizar texto por pessoa" e a presença do título, do texto principal e da descrição da peça.
3. **O que sempre precisa de ajuste à mão, mesmo com o rascunho certo** (os três aconteceram no A58):
   - **"Anúncios com vários anunciantes" vem marcado.** A Meta liga na publicação, mesmo com o rascunho desmarcado. Desmarcar.
   - **"Link de exibição" vem vazio.** Preencher com `docustoaolucro.com/sessao`, o mesmo do A55.
   - **A miniatura vem do primeiro quadro do vídeo, em qualidade baixa**, mesmo com a capa enviada pelo código. Trocar: Mídia, "Editar mídia", "Editar vídeo" (a janela diz "Editando 4 posicionamentos"), "Miniatura", "Manual", "Carregar". A janela "Selecionar imagens" abre a biblioteca da conta: escolher `CAPA_A##_...` (1080 × 1920, a primeira da lista; um clique a mais desmarca), "Continuar" e "Salvar".
4. Conferir também: URL do site `/sessao60` (ou o destino da peça), Complementos para navegador em "Nenhum", título, texto principal, descrição, botão Saiba mais, "Anúncio em parceria" desativado, "Otimizar texto por pessoa" desabilitado e a capa nos dois grupos (Feeds e "Stories, Status e Reels", com "Limpe as personalizações do grupo" ao lado).
5. **Publicar.** O botão do editor publica só o anúncio aberto. Os outros ficam em "Conferir e publicar (N)", no alto da lista. O aviso "o vídeo está qualificado apenas para o Instagram Stories" aparece no vídeo 9:16 e não impede a publicação.
6. **Última conferência.** Ler de novo pela conta (`ads_get_creatives`: vídeo, `image_hash` da capa, `display_link`, link e UTMs) e reabrir os três no Chrome: vários anunciantes desmarcado e os campos do item 4. O status passa a "Em análise". Fechar a aba.

Caminho alternativo, se ele preferir criar à mão: entregar a lista de configuração da peça (a mesma do bloco 🛡️) para o Gerenciador e, quando ele disser "criei", conferir pela API.

Gravar o estado: fase `programada`, com ids do conjunto, do criativo e do anúncio, datas do teste e a data do veredito (dia 8).

### Fase 7. Fechamento (`⏳ Passo 1/1: fechar a peça.`)

1. Registrar a peça no cockpit (uma linha no mapa de construção: código, ângulo e Mandala, gancho em uma frase, conceito, origem e DNA, duração real, registro, link para o roteiro) e, se a rotina das 02h tiver plano de orçamento (`scripts/dono14-orcamento.py`), a entrada e a data de fim do teste.
2. Quando o anúncio estiver no ar, rodar `peca.py fechar A##` (lista) e perguntar se pode mandar `{EDICAO}` para a lixeira e mover `{PASTA}` para `{CRIATIVOS}/Publicados/`. Com o ok, `peca.py fechar A## --confirmar` (recusa sem a fase `programada` ou `publicada` no estado; pasta de leva, como "A54 a A57", não é movida, só a `{EDICAO}` vai para a lixeira).
3. Lição nova (reprovação, padrão) entra em `references/regras-do-anuncio.md` ou na régua, na mesma sessão. Gravar o estado: fase `publicada`.
4. Encerrar com três linhas: o teste (datas e verba), a hipótese contra o que se lê no dia 3 (hook contra 33 a 40% e CTR contra o A39, de cada gancho) e no dia 8 (CPL de perfil até R$ 170, metade no perfil, uma Sessão, lead real pelo banco), e a próxima peça da leva.
5. **A leitura do dia 3 e do dia 8** entra no estado desta peça, por gancho (`resultado.d3`, `resultado.d7` com os 7 dias do teste, `resultado.vencedor` com o gancho que ganhou, `resultado.bateu`, `resultado.licao`; seção 12 do conselho), pelo caderno do Ultron e pelo Jarvis, venda só pelo banco.

```
✅ Concluído: A## criado na conta, teste de {dd/mm} a {dd/mm} a R$ 60 por dia. Caminho: meus-produtos/dono-14/entregas/criativos/A## - Mentoria - 9x16/.
```

---

## Trilha RM. Remarketing do Dono 14%

Vídeo gravado para quem já visitou a `/sessao` ou a `/dono14`. É a trilha A inteira (as mesmas sete fases, a mesma régua, as mesmas regras de `regras-do-anuncio.md`), com estas diferenças, decididas em 07/11/2026:

- **Pasta:** `{CRIATIVOS}/RMKT/RM0XX - Nome/`, estado `_peca_RM0XX.json`. Código com três dígitos (RM001).
- **Brief:** `peca.py brief RM001` lê o `briefing-*.html` da pasta `RMKT/` (a leva atual é `briefing-RM001-RM006.html`), que traz a estrutura da campanha, os públicos com os ids, as exclusões, as regras do remarketing e as pendências de cada peça. Ler o briefing inteiro na Fase 1.
- **Copy:** a mesma da trilha A, pela `copy-anuncio` na fase Remarketing (CTA e botão da linha Remarketing da tabela dela) e pela `revisor-anuncio` com a fase Remarketing declarada.
- **O que o vídeo diz (24/12/2026):** seção 10.1 de `references/regras-do-anuncio.md`. Não abrir pela objeção, reforçar a dor que continua ou o desejo, e um motivo diferente por vídeo do conjunto.
- **Ângulo já aprovado:** os seis ângulos foram aprovados juntos, menos o do RM004, que nasce de objeção e precisa de ângulo novo (24/12/2026). Na Fase 2, não propor três ângulos novos: mostrar o ângulo do briefing e propor até três versões de gancho e prova dentro dele.
- **O que não vem da trilha A:** o CTA campeão e os dois modos (17/12/2026) são só do anúncio; o remarketing segue com ponte e convite próprios por peça.
- **Público morno:** mira de 55 a 70 s; filtro de tamanho até 15 s só no conjunto A; convite por conjunto (A: conversa de uma hora, de graça; B: marcar a conversa trazendo quem decide junto); três horários por semana nos dois. Convite e ponte com redação e desenho próprios em cada vídeo, nunca reaproveitados de outra peça da leva (Rodrigo, 11/11/2026).
- **Publicação:** a campanha `[DONO14] [RMKT] Sessão` e os dois conjuntos (A e B, R$ 10 por dia cada, verba por conjunto, sem data de fim) já existem como rascunho desde 07/11/2026, com os públicos e as exclusões; os ids estão no briefing. Na Fase 6, o anúncio da peça entra no conjunto dela (bloco 🛡️), e publicar com `ads_activate_entity` põe a campanha no ar ativa, o que pede um segundo "sim". Mesmas quatro falhas do conector e legenda automática desligada. **Padrão desde o RM001 (Rodrigo, 11/11/2026): duplicar o RM001 e trocar só o criativo.** O RM001 (anúncio 120250080035970527, publicado e auditado) é o molde: o anúncio novo nasce como cópia dele, no conjunto da peça (A para RM002 e RM003, B para RM004 a RM006), com o nome do código, e muda só o vídeo, a miniatura manual com a capa nova, o texto principal, o título e a descrição da peça. URL limpa, Parâmetros de URL, botão, vários anunciantes, recursos do criativo e legenda automática vêm do molde. A cópia passa pelo bloco 🛡️ e, depois de criada, pela mesma auditoria do RM001 (ler o rascunho, conferir a expansão do público nos conjuntos e os recursos escondidos do criativo).
- **Leitura:** sem a régua de 7 dias. A Meta não aceita teto de frequência com otimização por cadastro: até 3 vezes em 7 dias por pessoa; acima de 3, baixar o conjunto para R$ 5 ou trocar o vídeo; acima de 4 por duas semanas, pausar 7 dias. O que conta são as Sessões marcadas por quem estava no público, pelo banco e pelo CRM.
- **Compradores:** a cada venda nova, acrescentar o cliente na lista "RMKT | Compradores Dono 14% (CRM)".

---

## O arquivo de estado

`{ESTADO}` nasce na Fase 1 e é atualizado ao fim de cada fase, pelo script: `{PY} {SKILL}/scripts/peca.py estado R035 --fase roteiro_aprovado --set nota=9.4 --set cor_legenda=laranja` (cada `--set chave=valor` grava um campo; o histórico de fases com data é mantido pelo script). Modelo em `references/modelo-estado.json`. Fases, nesta ordem: `brief`, `angulo`, `roteiro_aprovado`, `gravada`, `editada`, `programada`, `publicada`.

**Hipótese e resultado (conselho versão 4, 18/11/2026).** O estado guarda `hipotese` (`texto`, `metrica`, `alvo`), gravada na fase `angulo`, e o script recusa `--fase programada` sem `hipotese.texto`. Depois de publicar, `resultado.d3` e `resultado.d7` (cada um com os números, a data da leitura e a fonte), `resultado.bateu` (`sim`, `nao` ou `parcial`) e `resultado.licao`. `{PY} {SKILL}/scripts/peca.py resultados --trilha R` lista as peças da trilha com isso tudo, o tempo do brief à aprovação (pelo histórico) e as peças publicadas há 3 ou 7 dias que ainda não têm leitura.

**O Admin acompanha a fase (10/11/2026).** Toda vez que `--fase` muda, nas trilhas R e C, o script avisa o Admin do docustoaolucro (edge `editorial-ops`), que é a fonte da programação editorial: `roteiro_aprovado` vira o status "roteiro" com a etapa roteiro feita; `gravada`, "gravado" com a gravação; `editada`, "editado" com edição e capa; `programada`, "programado" com a programação; `publicada`, "publicado" (o post em si a ligação automática do servidor acha). Peça que ainda não está lá é criada sozinha com dia, hora, formato e título (desde 23/12/2026): na Fase 1, gravar sempre `--set titulo="{título em português corrente, com acento}"` e `--set publicacao.data=AAAA-MM-DD`; sem os dois, o campo `admin` diz o que falta. Anúncios (A e RM) não vão. A chave de operação é lida do `.env.local` do docustoaolucro, nunca copiada para cá. Falha de rede não derruba nada: a saída do `estado` traz o campo `admin` dizendo se avisou, e o estado local fica gravado do mesmo jeito.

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
- **Todo HTML vira página (Rodrigo, 22/12/2026, no R059).** HTML gerado para ele ler vai como página particular do Claude (`mcp__claude-artifacts__publish_files`, com o arquivo como `index.html` e as imagens embutidas), que abre no visual pelo cartão da conversa; caminho de arquivo clicado abre no código. O link vem primeiro e o caminho depois, só como texto. Editou o HTML, atualizar a mesma página (mesmo `slug`), para o link não mudar; o link fica no estado em `pagina_roteiro`. Fora do app do Claude, onde a ferramenta não existe, usar `SendUserFile`.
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
| `references/roteiro-carrossel.md` | anatomia do `Carrossel_###_*.html`, nomes de arquivo da produção, roteiro do Planner e do post no YouTube |
| `references/roteiro-anuncio.md` | anatomia do `A## - Mentoria - roteiro.html`, nomes de arquivo, brief por leva e resumo da publicação na conta |
| `references/regras-do-anuncio.md` | o que é só do anúncio: oferta e teto de promessa, público e filtro, estrutura, duração, produção, tela, capa, linguagem, fontes, teste e veredito |
| `references/panorama-angulos-dono14.md` | mapa para explorar ângulos novos no anúncio (não é regra): Mandala na conta de A30 a A59, matriz de 24 casas, nicho × ângulo, banco de 35 ganchos, linha de produção proposta, checklist do Nível Básico e pendências com o Rodrigo |
| `references/trilhas-pendentes.md` | histórico: como cada trilha foi montada e o que ainda falta calibrar |
| `references/modelo-estado.json` | modelo do arquivo de estado |
