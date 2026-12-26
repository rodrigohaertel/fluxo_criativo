# O conselho da peça

> **Desde 26/11/2026, o conselho vale só para o anúncio e o remarketing.** O Reel e o carrossel saíram dele e seguem a criação em conversa (SKILL.md e `inegociaveis-da-linha.md`), porque as peças da linha que passaram pelo conselho ficaram mais caras por seguidor e o carrossel não teve comentário.

> **Versão 5 na linha editorial, de 23/11/2026** (Reel e carrossel; o anúncio e o remarketing seguem a versão 4). Nasceu da mega análise da linha (`meus-produtos/linha-editorial/trafego/analise/mega-analise-linha-editorial-2026-11-23.html`) e do pedido do Rodrigo: "o roteiro e o conselho estão piorando a qualidade dos Reels"; "esquecer os trending tópicos e focar nas Urgências Ocultas e nos desejos dos donos, usando principalmente as gravações das Sessões Estratégicas e das mentorias". O que a análise mostrou: os seis Reels que fazem seguidor mais barato (R027 a R$ 0,30, R031, R028, R037, R016 e R013 a R$ 0,72) nasceram antes do conselho; os que passaram por ele ficaram no fim (R039 a R$ 1,86; R040 a R$ 1,15, em andamento), e o tempo do brief à aprovação foi de 160 a 1.208 minutos, contra a meta de 90. Três causas dentro do próprio conselho:
> 1. **O modelo estava errado.** A fala de referência era o R009, que abre com "Se você tem restaurante" (proibido desde 24/09), e as "parecidas" que o `conselho.py falas` entregava eram o R039 e o R038, os piores de novembro. O R027, o R028 e o R031 nem apareciam (não tinham o bloco `versao-publicada`).
> 2. **A base vinha sem ordem de fonte**, e a escrita "a partir da fala de um dono" virou abertura com citação ("um dono me disse", R034 e R039), o padrão mais caro do ranking.
> 3. **O árbitro media regra e clareza**, não as duas coisas que fazem seguidor: uma coisa do restaurante dele nos 3 primeiros segundos e uma decisão dele no fim.
>
> O que mudou:
> - **Fonte principal: Sessões Estratégicas (S) e mentoria (M)**, pela Urgência Oculta ou pelo Desejo que elas mostram. Áudio (A) e WhatsApp (W) só completam. Trend fora, nem como porta; notícia só quando muda a rotina da cozinha dele com data (seção 3).
> - **Referências trocadas:** R027, R031, R028 e R037. Anti-referências fora do modelo: R018, R039, R033 e R038 (seção 4). O script lê a fala da legenda `.srt` ou do teleprompter quando falta o bloco publicado.
> - **A pergunta de controle virou portão do Reel** (seção 7).
> - **Reel com dois agentes, não três:** o dono leigo cego e o árbitro, que leva a lista do guardião (seção 6).
>
> **Versão 4, de 18/11/2026**, a partir da auditoria de 18/11 (`meus-produtos/_global/peca/auditoria-conselho-2026-11-18.html`), aprovada pelo Rodrigo ("Sim, aplica"). O que a auditoria mostrou: as peças campeãs (A39, R009, A51) são anteriores à `/peca`; nenhum anúncio frio que passou pelo conselho foi ao ar; o tempo do brief à aprovação foi de 30 minutos (C011) para quase 3 horas (C016, R040); e o R040 saiu com zero correção do Rodrigo e um aviso de mercado ignorado ("falta cena que dói"), porque o dado não travava nada. O que mudou:
> - **A medida principal virou o resultado de mercado** (seção 12). A correção do Rodrigo passou a ser medida secundária.
> - **O resultado volta.** Toda peça grava a hipótese antes de publicar e o número do 3º e do 7º dia; a rodada 0 da próxima lê isso (`peca.py resultados`).
> - **Menos simulação.** Saíram o painel em sombra (os três donos, o editor de fio e o analista de funil) e o avaliador de voz e língua (a conferência automática e a escrita a partir das falas já cobrem). Ficaram o dono leigo cego e o guardião.
> - **O árbitro decide pelo dado** (seção 7): a peça parecida que já rodou autoriza essa escolha?
> - **Teto** (seção 10): no máximo três versões antes de chegar ao Rodrigo; meta de 60 minutos no carrossel e 90 no Reel e no anúncio, do brief à aprovação.
> - **Regras congeladas** (seção 13): regra nova só entra com dado de resultado ou no lugar de uma antiga.
>
> Histórico: versões 1 e 2 de 11/11/2026 ("crie um conselho de skills, conversando e debatendo entre si"); portão do dono que reconta de 17/11 (R039); versão 3 de 17/11 (o Rodrigo escolhe a tese, escrita a partir das falas, conferência automática da língua, árbitro separado, teste do núcleo contra o painel; o teste foi encerrado pela auditoria de 18/11, antes da sexta peça).

Vale para toda peça da `/peca`: anúncio (A##), remarketing (RM###), Reel (R###) e carrossel (C###).

## 0. A postura: consultor, não executor

O Rodrigo quer um mentor que debate ("você sempre me dá razão", 11/11/2026). Eu discordo dele quando o dado do funil ou das Sessões manda, recomendo um caminho só e digo por quê. Decisão dele, depois do debate, vence regra. Eu não mostro peça que eu mesmo não gravaria, e não subo nota para a peça andar.

## 1. Por que a nota sozinha não serve

Do A36 ao A55, todos os anúncios tiveram nota entre 9,2 e 9,8, e só dois viraram venda que se sustentou (o A39 e o A51, pelo caderno do Ultron); o A47 teve o hook recorde e vendeu zero. Uma nota que dá 9,5 para tudo não filtra. A nota da régua continua no HTML, honesta, para comparar peças. Zero correção do Rodrigo também não prova nada: quer dizer que a peça obedece às regras, não que ela traz seguidor ou cadastro (R040, 17/11). **Quem decide se a peça fica no ar é o funil** (no anúncio: cadastro de perfil, Sessão e venda pelo banco; na linha: seguidor dono, salvamento e comentário).

## 2. O caminho da peça, em ordem

1. **Rodada 0: o que as peças anteriores deram, e as opções da linha principal.** Eu leio os resultados (`peca.py resultados`), monto de três a cinco opções com dado, e o Rodrigo escolhe a tese (seção 3).
2. **A escrita a partir da fala dele.** A skill de copy dá a estrutura; a redação copia o jeito das falas gravadas (seção 4).
3. **A revisão da skill.** A `revisora` (Reel e carrossel) ou a `revisor-anuncio` (anúncio e remarketing), sempre pela ferramenta de skills.
4. **A conferência automática da língua do dono.** Nada proibido segue adiante (seção 5).
5. **Dois avaliadores, numa mensagem só:** o dono leigo cego e o guardião (seção 6).
6. **O árbitro,** que decide pelo dado (seção 7).
7. **O Rodrigo recebe uma peça só,** com a hipótese escrita (seção 9). Teto de três versões (seção 10).
8. **Depois de publicar,** o resultado do 3º e do 7º dia entra no estado (seção 12).

## 3. Rodada 0: o resultado primeiro, depois as opções (o Rodrigo escolhe)

**Antes de qualquer opção:** `{PY} {SKILL}/scripts/peca.py resultados --trilha X`. Ele lista as últimas peças da trilha com a hipótese, o resultado do 3º e do 7º dia, se a hipótese bateu e o tempo do brief à aprovação, e aponta as peças publicadas sem leitura. **Peça vencida sem leitura é lida primeiro** (relatório diário do perfil e insights do post na linha; caderno do Ultron e Jarvis no anúncio) e gravada com `peca.py estado {código} --set resultado.d7=...`, antes de propor a peça nova. A primeira linha da rodada 0, para o Rodrigo, é o que as últimas três peças da trilha deram contra a hipótese delas.

**O tema vem do negócio, não do trend.** A linha principal são os territórios do método Do Custo ao Lucro: custo da mercadoria, ficha técnica, margem do prato, preço e cardápio, compra, caixa e o dinheiro que some, equipe e folha, canal (salão e delivery), salário do dono, lucro operacional. Os trends do dia (`meus-produtos/linha-editorial/trends/`) não entram na rodada 0. Notícia só entra quando o papel da peça nas Diretrizes é notícia ou quando o Rodrigo pedir, e sempre a serviço da linha principal. **No Reel de descoberta (23/11/2026), notícia só quando muda a rotina da cozinha do dono com data marcada e vira uma decisão dele** (6x1 e escala: R031 a R$ 0,45, R037 a R$ 0,66). Notícia sobre a empresa de outro (a Black Friday do iFood, R$ 1,42; o imposto da cervejaria, R$ 0,98) fica fora.

**Na linha (Reel e carrossel), a opção nasce de uma Sessão ou de uma mentoria (versão 5, 23/11/2026).** Ordem de montagem de cada opção:
1. a Urgência Oculta ou o Desejo do `resumo-produto.md` da linha;
2. o trecho literal de Sessão Estratégica (S) ou de mentoria (M) que mostra essa dor ou esse desejo, por `conselho.py base --tema "..." --fontes S,M`. Sem trecho S ou M, a opção não entra; áudio e WhatsApp só completam;
3. a cena no restaurante de quem assiste, no presente, com uma pessoa ou um objeto e "seu" ou "sua" (a esposa no caixa, o marido no caixa, a escala na parede, o fornecedor de sempre);
4. a decisão que ele toma nesta semana.

Território usado nos últimos 30 dias (memória de temas e saturação) não abre opção sem pedido do Rodrigo. **A dona (23/11/2026):** quando nenhum dos dois Reels anteriores teve a dona no centro da cena (`protagonista` no estado), as opções deste saem de donas reais da base e a cena é dela (`regras-da-linha.md`, seção 3.1). Os territórios com espaço e os saturados estão em `regras-da-linha.md`, seção 15.

**As fontes**, listadas com data por `{PY} {SKILL}/scripts/conselho.py fontes --trilha X`:
- **Os resultados das peças anteriores** (`peca.py resultados`), por cima de qualquer outra fonte de desempenho.
- **Urgências Ocultas e Decorados** do `resumo-produto.md` do produto (`dono-14` no anúncio, `linha-editorial` no Reel e no carrossel).
- **Desempenho.** Anúncio: o caderno do Ultron (`meus-produtos/dono-14/ultron/caderno.md`, seções 4 a 7). Reel e carrossel: a leitura por formato (`mega-analise-*.html`, a mais recente: ranking, referências e anti-referências, que valem por cima do resto), o relatório diário do perfil (`linha-editorial/trafego/analise/perfil-diario/`, o mais recente) e as memórias de seguidores por criativo e de temas e saturação.
- **A base de conhecimento**: `{PY} {SKILL}/scripts/conselho.py base --tema "palavras do território"` devolve os trechos literais de donos com código. Se a base tiver mais de 7 dias, dizer ao Rodrigo em uma linha e oferecer a atualização; a peça não espera por ela.
- **A Mandala**: `.claude/skills/mandala-de-anuncios/SKILL.md`, rotacionando contra as peças recentes do brief.
- **A skill geradora na função de ideias, chamada pela ferramenta de skills**: `copy-anuncio` no anúncio e no remarketing, `copy-social` no Reel e no carrossel, e a `carrossel` (os 9 estilos) no carrossel. Dela, usar só as ideias de ângulo.

**Cada opção, em sete linhas:**
1. O território da linha principal e o tipo da Mandala.
2. A Urgência Oculta, com a categoria e o item como está no resumo.
3. A tese em uma frase: a causa do problema, dita como o dono entenderia.
4. A cena do dono, com o trecho literal da base que a sustenta e o código (S, A, W ou M; na linha, S ou M).
5. A peça parecida que já rodou e o número dela (cadastro de perfil, Sessão e venda no anúncio; custo por seguidor, salvamento e comentário na linha). Sem peça parecida medida, dizer "sem precedente" com todas as letras.
6. A hipótese: o que esta peça deve trazer, em número, e por quê (seção 12).
7. O convite (anúncio) ou o que vale salvar e o pedido do fim (linha).

Depois das opções, a minha recomendação, com o dado em uma frase, e a pergunta com as opções numeradas (mais "misturar" e "outro caminho"). **Quem escolhe é o Rodrigo.** Se o brief dele contrariar o dado, o debate aparece aqui, uma vez, com o número.

## 4. A primeira versão nasce de uma fala dele

1. Rodar `{PY} {SKILL}/scripts/conselho.py falas --trilha X --tema "palavras da tese"`. Ele devolve as falas de referência como foram ao ar (Reel e carrossel: R027, R031, R028 e R037, que abrem com uma coisa do restaurante dele e fazem seguidor mais barato; anúncio e remarketing: o A39 e o A51) e as três falas publicadas mais parecidas com o tema. Na linha, as anti-referências (R018, R039, R033 e R038) nunca entram como parecidas. Ler todas antes de escrever.
2. Chamar a skill geradora (`copy-anuncio` ou `copy-social`) pela ferramenta de skills com a tese escolhida, **para a estrutura**: os blocos e os tempos, o filtro, o CTA da fase do funil, o tipo da Mandala, os elementos literários (1 a 3). As frases dela não vão para a peça.
3. Escrever cada bloco no jeito das falas: cena em frases curtas com "você"; "Só que" para virar; "Ou seja" para explicar; "E" para emendar; expressões de dono; o mecanismo dito em palavras, nunca deixado para o ouvinte deduzir; o sacrifício do dono validado antes da tese. **A cena que o dono vive vem antes da conta** (lição do R009 e do aviso ignorado do R040). A cena usa as palavras dos donos da base, nunca uma metáfora minha. **Na linha, o trecho da Sessão ou da mentoria vira cena em segunda pessoa, no presente, no restaurante de quem assiste** ("Sua esposa fica no caixa, sua mãe fica na cozinha"). Citação de dono ("um dono me disse") nunca abre Reel de descoberta; no meio da fala, pode.
4. Proibido: frase de efeito em par, metáfora que precisa ser decifrada, conceito com nome inventado, citação como quebra-cabeça, frase que só cumpre regra.

## 5. A conferência automática da língua do dono

`{PY} {SKILL}/scripts/conselho.py lingua {arquivo da fala}.txt --trilha X` (a fala em texto puro, gravada na pasta de rascunho da sessão). As regras estão em `references/lingua-do-dono.json`: cada uma tem o que procurar, a troca, o motivo e a origem.
- **"proibido"**: a fala não segue com nenhum. Corrigir e rodar de novo.
- **"conferir"**: não reprova; a lista vai para o guardião, que decide frase por frase.
- Trecho entre aspas (citação literal de dono) nunca reprova sozinho: desce para "conferir".

**O que fica com o guardião, porque é julgamento e não troca de palavra:**
- O teste do "qual?" de sentido: o dono ouve uma vez e não pode perguntar "qual?", "isso o quê?", "fica de quê?".
- Uma promessa só: o que o dono leva da Sessão é dito uma vez, numa frase.
- O salário do dono é conta fixa, igual ao aluguel; nunca entra no preço do prato (R025).
- Família, cônjuge ou sócio como argumento só no remarketing de quem já fez a Sessão.
- Nunca culpar a cozinha, a equipe ou o dono no anúncio, nem acusar roubo ou erro. **Desperdício e perda estão liberados no anúncio (decisão do Rodrigo em 17/11/2026):** entram como consequência do prato sem ficha técnica e da falta de controle, que é problema do sistema, nunca como descuido de quem trabalha na cozinha. Furto, lixo, o que estraga e porção maior continuam fora do anúncio. Na linha editorial, desperdício e furto entram como portas do papel contra o caixa (regras-da-linha, seções 5 e 11).
- Frase que não se liga à anterior de ouvido.
- Frase que soa escrita, de efeito, de consultor ou de professor perto das falas dele (o que era do avaliador de voz e língua até a versão 3).

**Correção nova do Rodrigo:** troca de palavra entra em `lingua-do-dono.json` no mesmo turno (é barata e não pesa na leitura). Regra de julgamento nova segue a seção 13.

## 6. Os dois avaliadores

Chamados pela ferramenta de agentes, `subagent_type` padrão, os dois na mesma mensagem, cada um só com o que a tabela diz. Nenhum recebe o meu raciocínio, a minha nota, as versões anteriores nem o ângulo explicado. Nenhum escreve arquivo.

| Avaliador | Recebe | Devolve |
|---|---|---|
| **O dono leigo cego** | Só a fala, como seria ouvida, e o prompt fixo da seção 8. Nada sobre o tema, a fonte, o público ou o Rodrigo | A recontagem com as palavras dele (o que aconteceu, com quem, o que o Rodrigo pediu) e toda frase em que pensou "como assim?" ou "qual?". Errou o fato, precisou adivinhar o mecanismo ou trouxe um "como assim?": reprova |
| **O guardião do método** | A fala inteira, a lista "conferir" do script, a lista de julgamento da seção 5, `regras-do-anuncio.md` ou `regras-da-linha.md`, `regras-do-revisor.md` do produto, as três falas de `conselho.py falas` e o índice de memórias do Rodrigo | Cada frase conferida: causa certa, terminologia, número com origem, fato da operação, o "qual?", uma promessa só, frase que se liga à anterior, frase que não soa como ele. A frase corrigida e **liberada** ou **não liberada** |

**No Reel e no carrossel, desde 28/11/2026, o dono leigo roda sozinho e no fim:** depois de o Rodrigo aprovar o texto, sem guardião, sem árbitro e sem volta, como diz "O dono leigo no fim" na `SKILL.md`. Esta seção e as seções 7 e 9 seguem valendo para o anúncio e o remarketing.

**No Reel (versão 5, 23/11/2026), o guardião não é chamado à parte:** a lista dele (a desta tabela e a da seção 5) vai para o árbitro, que decide numa passada só. Carrossel, anúncio e remarketing seguem com os dois avaliadores.

O painel de donos simulados (`meus-produtos/dono-14/entregas/criativos/conselho-donos-reais.md`) não entra mais na peça. Fica como consulta da rodada 0 quando o Rodrigo pedir.

## 7. O árbitro decide pelo dado

Um agente separado, que não escreveu a peça. Ele recebe:
- a fala, a legenda e a capa (e a locução com a contagem de palavras);
- a tese escolhida, com o tipo da Mandala, a Urgência Oculta, a fase do funil e **a hipótese escrita**;
- a saída de `peca.py resultados --trilha X` (o que as peças parecidas deram, com número);
- a saída da conferência automática e os dois pareceres, com o nome de cada avaliador, sem o meu comentário;
- a ordem de ler, antes de decidir: o caderno do Ultron, seções 4 a 7 (anúncio), ou a mega análise mais recente, o relatório diário do perfil e a régua de seguidor por criativo (linha); o Manual da Copy (`.claude/skills/revisora/references/manual-copy.md`); a Mandala; `regras-do-anuncio.md` ou `regras-da-linha.md`.

A pergunta dele, para cada decisão da peça (a abertura, a cena, a prova, o convite, a duração): **a peça parecida que já rodou autoriza isso?** Ele aponta o número que autoriza ou que desautoriza. Onde não há peça parecida medida, a escolha é aposta, e ele diz isso em uma linha, para a hipótese medir.

Depois, os **três testes** (passa ou não passa):
1. **Uma história só.** A peça inteira cabe em uma linha de fio: quem, em que cena, qual virada, o que muda na vida dele.
2. **O dono sente.** Existe uma cena que o dono vive e que dói ou constrange (o nome dele no fim da lista de pagamento, no A51), mostrada e não explicada, **antes da conta**. Dinheiro é argumento, não emoção.
3. **O convite resolve o gancho.** O ganho do convite é a resolução da mesma cena do gancho. Na linha editorial, o pedido do fim nasce da virada da peça.

**Portão do Reel (versão 5, 23/11/2026), antes dos três testes.** A pergunta de controle da mega análise, mais duas conferências:
- Nos 3 primeiros segundos aparece uma pessoa ou um objeto do restaurante dele, com "seu" ou "sua"?
- No fim, sobra uma decisão que ele toma nesta semana?
- A cena nasce de um trecho de Sessão (S) ou de mentoria (M)?
- A abertura foge dos cinco padrões do fim do ranking: frase de outro dono, trend do dia, jogo ou placar abstrato, conta de vários degraus e território saturado?

Qualquer "não": mais uma volta. Se a segunda versão ainda falhar na pergunta de controle, a ideia vai para carrossel e o Reel volta à rodada 0 com outra opção.

**Portão:** se o dado das peças parecidas desautoriza a escolha principal da peça (por exemplo: formato conta abrindo o Reel quando as contas recentes deram seguidor mais caro, ou falta a cena que dói), o veredito é **mais uma volta**, nunca "vai ao Rodrigo" com o aviso numa nota de rodapé.

Ele devolve, em até 400 palavras:
- para cada parecer, **acata** ou **recusa**, com o motivo em uma frase;
- a lista de mudanças, cada uma com a frase nova pronta, no jeito das falas do Rodrigo;
- o dado que autoriza ou desautoriza cada escolha principal, com o número;
- a hipótese revisada, se ele mudou a peça;
- o veredito: **vai ao Rodrigo** ou **mais uma volta**.

Eu aplico as mudanças como ele escreveu. Discordância minha vai para a entrega, como "onde eu discordei do árbitro", nunca aplicada por conta própria.

## 8. Os prompts

O guardião e o árbitro começam por: "Você avalia {um anúncio em vídeo | um Reel | um carrossel} de Rodrigo Haertel, mentor de donos de restaurante. Seja duro: o roteirista tende a se dar razão. Responda em português do Brasil, com acentuação, em até 250 palavras (o árbitro, até 400)."

**O dono leigo cego (fixo, sem nada além da fala):**
> Você é dono de restaurante (no Reel com a dona no centro: "Você é dona de restaurante") e terminou o ensino médio. Está rolando o Instagram e vai ouvir a fala abaixo uma vez só, sem voltar. Conte com as suas palavras, em até cinco frases: o que aconteceu, com quem, e o que a pessoa do vídeo pediu para você fazer. Depois, liste toda frase em que você pensou "como assim?" ou "qual?". Não tente adivinhar o que o autor quis dizer: diga só o que você entendeu. Responda em português do Brasil.

No carrossel, a mesma pergunta com a leitura no lugar da escuta: "Está rolando o Instagram e vai passar as lâminas abaixo uma vez só, na ordem, sem voltar. Cada lâmina traz o texto e, entre colchetes, o que a foto mostra." Depois da lista do "como assim?", mais uma linha: "Diga também se alguma foto pareceu contar outra história que não a do texto."

**O guardião:** a lista de arquivos para ler (seção 6), a lista "conferir" do script e os seis testes (o "qual?", língua do dono, soa como ele, método e verdade, uma promessa só, fio).

**O árbitro:** o que a seção 7 lista, nesta ordem: os arquivos para ler, os resultados das peças parecidas, a tese com a hipótese, a fala, a saída do script, os pareceres.

## 9. O que o Rodrigo recebe

Uma peça só, nunca três variações. No chat:
- a tese que ele escolheu e a linha de fio em uma frase;
- **a hipótese**: o número que a peça deve trazer até o 7º dia e por quê;
- o trecho da base que sustenta a cena, com o código;
- o veredito do árbitro: o dado que autoriza a peça, os três testes, o dono leigo e o guardião, e o que ele recusou, com o motivo;
- onde eu discordei do árbitro, se discordei;
- a locução inteira, com a contagem;
- uma linha do que eu não sei (o dado que só ele tem).

No HTML, a seção "O conselho" registra a hipótese e os pareceres resumidos de cada volta.

## 10. O teto: três versões e o relógio

- **No máximo três versões antes de chegar ao Rodrigo** (a primeira e até duas voltas do árbitro). Se a terceira não liberar, a peça vai a ele como "o conselho travou aqui", com os dois caminhos e a minha recomendação. Ele decide; não existe quarta volta sozinha.
- **Meta de tempo, do brief à aprovação:** 60 minutos no carrossel, 90 no Reel, no anúncio e no remarketing. O tempo é contado pelo histórico do estado (`peca.py resultados` mostra). Passou da meta sem a peça estar pronta para mostrar: mostrar a melhor versão que existe, com o que falta dito em uma linha, em vez de abrir mais uma volta.
- **Frase nova depois do conselho.** Ajuste do Rodrigo aplicado ao pé da letra (a palavra que ele mesmo escreveu) não volta ao conselho. Frase que eu escrevo para atender um ajuste passa pela conferência automática e pelo guardião, retomando o mesmo agente (rápido); o dono leigo só se a frase mudar o fato ou o pedido. No A55, a frase do desperdício nasceu depois do conselho, foi direto para ele e ofendia o dono.

## 11. O que não se negocia no anúncio (o resto é ferramenta)

1. O filtro (dono de restaurante, mais de R$ 100 mil por mês) inteiro na tela desde o primeiro quadro, e o tamanho falado até 15 segundos, em segunda pessoa, com verbo: "dono de restaurante que fatura mais de cem mil por mês". A fala abre pela tensão, nunca igual às peças recentes (17/12/2026).
2. Os três testes.
3. Verdade: nada inventado, número com origem, dentro do teto de promessa da Sessão (`regras-do-anuncio.md`, seção 1). Nunca prometer quanto o dono vai tirar nem número de lucro.
4. Uma ação, pelo CTA campeão (texto travado em `regras-do-anuncio.md`, seção 1): só os dois colchetes mudam.
5. Uma promessa só.
6. A língua do dono (seção 5) e o Light Copy sem vício absoluto.

Conta, prova com fonte, autoridade, os 14% (Decorado, sempre "depois do imposto, da folha e do seu salário") e o Decorado em dinheiro são ferramentas: entram quando servem ao fio. Não existe teto de duração (Rodrigo, 17/12/2026); a duração não reprova peça. Para medir, 2,24 palavras por segundo mais 3 a 5 segundos de pausa (o A39 tem 165 palavras e 77 s; o A51, 117 palavras e 49 s).

No Reel e no carrossel, os inegociáveis são as travas de `regras-da-linha.md`, os três testes e a língua do dono.

**O gargalo do anúncio é peça nova no ar, não roteiro mais polido** (auditoria de 18/11: o A51 cansando, A55 a A57 parados). Peça de anúncio aprovada vai para gravação e teste; ajuste fino depois do teste, pelo número.

## 12. A medida que importa: o resultado de mercado

**Antes de publicar, a hipótese.** Toda peça grava no estado, até a fase `programada`, o que deve trazer e por quê:
`peca.py estado {código} --set hipotese.texto="..." --set hipotese.metrica=... --set hipotese.alvo=...`
O script não deixa a peça passar para `programada` sem `hipotese.texto`.

| Trilha | Métrica principal (`hipotese.metrica`) | Como se escreve o alvo |
|---|---|---|
| Reel | `custo_por_seguidor` (turbinado), com comentários e salvamentos ao lado | "abaixo de R$ 0,60 porque abre com a esposa no caixa e deixa a decisão com ele, como o R027 (R$ 0,30)" |
| Carrossel | `comentarios` por post (desde 26/11/2026, `regras-da-linha.md` seção 16), somando o orgânico (tela de insights do post) e o pago da leva da base (campanha de relacionamento, conjunto de carrosséis); curtidas por mil alcançados, compartilhamentos e salvamentos ao lado. Até 25/11 a métrica era salvamento, e deu zero do C010 ao C019 | "3 ou mais comentários porque a capa traz a fala de um dono e o fim pergunta como é no restaurante dele" |
| Anúncio | `cpl_perfil` e `cadastros_perfil` em 7 dias de teste, depois Sessão e venda pelo banco | "CPL de perfil até R$ 170 com 5 ou mais cadastros de perfil" |
| Remarketing | `sessoes` marcadas por quem estava no público | "uma Sessão por semana no conjunto A" |

**Depois de publicar, o resultado.** No 3º dia (`resultado.d3`) e no 7º dia (`resultado.d7`), cada um com os números da métrica, a data da leitura e a fonte. No 7º dia, `resultado.bateu` = `sim`, `nao` ou `parcial`, e `resultado.licao` em uma frase quando não bateu. Quem lê: a rodada 0 da próxima peça da mesma trilha (seção 3), ou o Rodrigo quando pedir. Fonte: na linha, o relatório diário do perfil e a tela de insights do post; no anúncio, o caderno do Ultron e o Jarvis (venda só pelo banco).

**Medida secundária:** `conselho.intervencoes_rodrigo` (rodadas de correção dele até a aprovação) e `conselho.versoes_mostradas`, gravadas na aprovação. Meta de até 1,5 de média, só de gosto, nunca de erro que uma regra já cobre.

**Metas da versão 4, conferidas em 09/12/2026 com o Rodrigo:** 100% das peças publicadas a partir de 19/11 com o resultado do 7º dia no estado; carrossel até 60 minutos e Reel até 90 do brief à aprovação; na linha, com a mesma verba, custo por seguidor de volta a R$ 0,55 ou menos e 10 ou mais comentários por semana; no anúncio, 4 peças frias com 7 dias fechados, ao menos uma com CPL de perfil até R$ 170 e 5 ou mais cadastros de perfil.

## 13. Regras congeladas

O conjunto de regras (esta skill, `regras-da-linha.md`, `regras-do-anuncio.md`, `regras-do-revisor.md` e a régua) está congelado desde 18/11/2026. Regra nova de julgamento só entra:
- **com dado de resultado** (uma peça que bateu ou não bateu a hipótese, e o porquê), ou
- **no lugar de uma regra antiga**, que sai no mesmo turno.

A versão 5 (23/11/2026) entrou pelo primeiro caminho: o ranking de 24 Reels da mega análise. Ela substituiu duas regras antigas: a citação de dono como forma de abrir o Reel e o R009 como fala de referência.

Correção de gosto do Rodrigo vale para a peça em que ele corrigiu e fica anotada no estado (`conselho.correcoes`). Vira regra quando se repetir em duas peças, ou quando o resultado mostrar que ela importa. Troca de palavra (o que o script confere) continua entrando em `lingua-do-dono.json` no mesmo turno, porque não pesa na leitura.
