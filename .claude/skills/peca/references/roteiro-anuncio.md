# Anatomia do roteiro de anúncio e os encaixes com o brief, a edição e a conta

> O arquivo `A## - Mentoria - roteiro.html` é a fonte única do anúncio: nota, prova, legenda da Meta, headline e descrição, roteiro, capa, direção, locução, plano de edição e como será julgado. A `/reels-editar` lê dele; o cockpit só resume e aponta para ele. **Copiar a estrutura do gabarito, nunca inventar layout.**

---

## 1. De onde copiar

- **Gabarito:** `meus-produtos/dono-14/entregas/criativos/A52 - Mentoria - 9x16/A52 - Mentoria - roteiro.html` (versão 3, gravado em 22/10/2026, editado pela skill com motion). Dele saem o CSS, o `.meta`, o scorecard, a tabela da prova, as seções A a I e os blocos de checagem.
- **Leva com vários ganchos sobre um corpo:** `A54 a A57 - Mentoria - 9x16/A54 a A57 - Mentoria - roteiros.html` (colunas por gancho, mecânica do teste da leva).
- **Brief de leva (prosa):** `criativos/briefing-A42-A44.html` (placar real, teto de promessa, briefing do ângulo). O brief novo, legível pelo script, está na seção 6.
- **Cockpit:** `meus-produtos/dono-14/trafego/analise/historico-criativos-a30-a38.html` (uma linha por criativo construído, com link para o roteiro).

## 2. Pasta e nomes

| Arquivo | Nome | Quem usa |
|---|---|---|
| Pasta | `meus-produtos/dono-14/entregas/criativos/A## - Mentoria - 9x16/` | tudo |
| Roteiro | `A## - Mentoria - roteiro.html` | `/reels-editar` (acha por `*roteiro*.html`), cockpit |
| Bruto | `A##_AAAAMMDDHHMMSSmmm.mp4` (o nome que sai do celular, com o código na frente) | `/reels-editar` (maior `.mp4` sem `_` e sem "editado") |
| Fotos da capa | `AAAAMMDD_HHMMSS.jpg` (as do celular) e `_A## - capa previa (foto N).jpg` | capa |
| Capa | `_CAPA_A##_Nome.html` (desenho) e `CAPA_A##_Nome.png` (exportada, 1080 x 1920) | `/reels-editar` (`CAPA_*.png`), conta (miniatura do vídeo) |
| Recortes de prova | `_A##_fonte_recorte.png` (a página da notícia), `_A##_cta.png` | plano de edição |
| Edição | `_edicao_A##.json`, `_A## - palavras.json`, `_teste_motion_A##.mp4`, `_A##_editado_vN.mp4` | `/reels-editar` |
| Vídeo final | `A##_G1_editado.mp4`, `A##_G2_editado.mp4` e `A##_G3_editado.mp4`, uma versão por gancho (desde 11/12/2026; peça antiga de gancho único: `A##_editado.mp4`; versão B: `A##_editado_palco.mp4`) | conta |
| Estado | `criativos/_estados/_peca_A##.json` (remarketing: `criativos/RMKT/_estados/`), fora da pasta da peça | `/peca` |
| Publicado | `Edicao/` na lixeira (`peca.py fechar`) e a pasta, só com os três arquivos, em `criativos/Publicados/` | histórico |

**Desde 23/11/2026, na raiz da pasta ficam só o roteiro, a capa e o vídeo:** o roteiro `* roteiro*.html`, a capa aprovada `CAPA_A##_*.png` e os vídeos aprovados (`A##_G1_editado.mp4` a `A##_G3_editado.mp4`, desde 11/12/2026). Bruto, fotos, recortes, edição, testes, versões antigas e `_CAPA_*.html` vão para a subpasta `Edicao/`.

A pasta de trabalho da edição é `%LOCALAPPDATA%\reels-editar\trabalho\A##\` (o `preparar.py` reconhece `A\d{2,3}` no começo do nome da pasta).

## 3. As seções do HTML, na ordem do A52

**Cabeçalho e `.meta`.** `<h1>A##. Título</h1>`; linha "Leva A50-A53 · A52 · versão N · gravado em dd/mm/aaaa"; `.meta` com: Produto e oferta de topo; **Mandala** (tipo principal, tipo de apoio, base herdada); Estrutura de roteiro (os beats em uma linha); Fase (Conversão, Perpétuo, destino Sessão Estratégica na `/sessao60`); **momento de consumo** (Prontidão, Urgência Oculta ou Oportunidade, com a ordem do vídeo que cada um pede, seção 1 de `regras-do-anuncio.md`); no remarketing, o **motivo do vídeo** (dor que continua, desejo, prova ou aula densa, seção 10.1); **modo** (Tema ou brief fechado); Formato (9:16, gancho em take em movimento, corpo sentado, edição pela skill); Conceito nomeado; Inimigo concreto; CTA campeão com os dois colchetes preenchidos e botão; Público (dono de restaurante, mais de R$ 100 mil por mês); Fonte (nome, título, data da publicação, data dos dados); Duração (palavras e segundos na régua de 2,2 por segundo; sem teto).

**Nota do criativo** (`.scorecard`): o número grande (`9.5 / 10`), o veredito em um parágrafo (o que herda, o que muda de propósito, as versões com data), a tabela Critério / Peso / Nota / Por quê com os sete critérios de `REGUA-NOTA-ANUNCIOS.md` e a linha Total.

**A prova: a notícia, número por número.** Fonte, título, data de publicação e dos dados, data da leitura. Tabela Dado / Como está na notícia / Como vai na peça. Parágrafo "O que a peça não diz, de propósito". Comparação com a pesquisa anterior, quando houver.

**As premissas aplicadas.** As cinco premissas da call de copy (filtro nos 3 s, movimento e lugar real, dúvida antes de explicar, prova no meio, CTA campeão ligado à tese pelos dois colchetes), cada uma dizendo como a peça cumpre.

**A. Legenda do anúncio (texto principal da Meta).** Abre pelo filtro, carrega os números que a fala não diz, a história, a conta, o convite com a escassez e o filtro de faturamento, "Clica em Saiba mais".

**B. As três headlines, headline e descrição.** As três headlines da seção 8 (frase, mecanismo, por que deve dar CTR, risco), a recomendada marcada e, depois da aprovação, a escolhida pelo Rodrigo. Ela vai na capa e no campo de título da Meta; descrição com fonte e data. Observação sobre onde cada uma aparece.

**B2. Os três ganchos falados.** Uma coluna por gancho (G1, G2 e G3), no molde das colunas da leva A54 a A57: a frase inteira, o tipo, de onde vem (código do arsenal ou do banco do panorama), a contagem de palavras e de segundos, o que entra na tela e a ponte para a primeira frase do corpo, que é a mesma nas três versões (seção 8).

**C. Roteiro do Reels 9:16.** O corpo é um só; o beat do gancho aponta para a B2. Os beats com a contagem de palavras; tabela Tempo / Cena e fala / Na tela, cada efeito com a palavra em que entra.

**D. A capa.** Mockup em escala, a frase da capa e de onde ela vem na fala, as regras (padrão das capas dos Reels desde 19/11/2026: tag pílula verde DONO DE RESTAURANTE com o tamanho (+ DE R$ 100 MIL POR MÊS) em y 330, título curto em duas linhas acima da cabeça, segunda linha em terracota, rosto limpo; ver `regras-do-anuncio.md`, seção 7). **D1** a foto escolhida e as descartadas, enquadramento. **D2** tabela de valores (elemento, posição y, fonte, cor).

**E. Direção visual.** Gancho andando, lugar real, troca para a notícia, números em tela dividida, corpo sentado, sem b-roll, texto na tela e paleta.

**F. Locução para copiar e colar.** Na ordem da gravação: G1, G2, G3 e o corpo (seção 8). Uma frase por linha, botão de copiar, contagem de palavras e segundos, "para" e "em um".

**H. Plano de edição com motion.** Um bloco por efeito (H1, H2, ...): tipo no motor (`distancia`, `destaque`, `grade`, `regua`, `rosca`, `contador`, `troca`, `conta`, `veredito`), a palavra falada em que entra, o que acontece, o número exato, a fonte no cartão, o que ainda não existe e precisa ser construído e provado. Título dos 3 s, zoom, cor da legenda, palavras-chave, tag fixa.

**I. Gravado em dd/mm. Notas para o editor.** Entra depois da gravação: take, duração do bruto, o que saturou, o que mudou da locução, versões da edição e qual foi escolhida.

**Checagem Light Copy e teto de promessa.** Bloco A (vícios absolutos), B (argumento e especificidade: cada número com a origem), C (estrutura VTSD: razão e emoção, conceito, inimigo, Quadro e Decorado, autoridade com virada), D (loop e referências: cada "isso" apontando), terminologia, fatos da oferta que vão ao ar, teto de promessa.

**O que o revisor de anúncio marcou e não corrigiu.** Numerado, com a aposta e o critério de leitura ("se o hook ficar abaixo de 30%, a leitura é essa").

**Como será julgado.** Os sete dias, o que se lê no dia 3 (hook contra 33 a 40%, CTR contra o A39), o que se lê no dia 8 (CPL de perfil, metade no perfil, uma Sessão), base mínima, o controle.

**A leva.** Onde a peça entra no plano (o que sai, o que fica, verba da conta).

## 4. Conferências antes de mostrar o roteiro

1. Gancho simples da seção 8 (tensão nas 6 primeiras palavras, até 15 palavras, uma ideia, sem "Dono de restaurante" na frente e sem começar como as peças recentes); filtro inteiro na tela desde o primeiro quadro (dono de restaurante, mais de R$ 100 mil por mês); tamanho falado até 15 s, na primeira frase do corpo, em segunda pessoa, com verbo ("que fatura mais de cem mil por mês"); pelo menos dois dos cinco elementos do filtro de copy (ambiente, palavras, objetos, frases, sons).
2. Um argumento só; mecanismo de prova no corpo; cena antes de estatística no gancho. A cena do gancho tem desfecho no corpo: se dá para tirar a cena sem o anúncio perder o sentido, ela é enfeite. A ordem do vídeo é a do momento de consumo declarado.
3. Cada número com a origem (notícia com data, pesquisa dos 482, aritmética sobre a jornada); o que a fala arredonda, a tela mostra exato; nada inventado; "até" em estimativa.
4. O CTA campeão palavra por palavra, só com os dois colchetes trocados (seção 1 de `regras-do-anuncio.md`). Teto de promessa: uma promessa só; nada de prato a prato, Painel na sessão, quanto o dono vai tirar nem número de lucro.
5. Terminologia (lucro x margem, ordem da DRE), proibidos da seção 8 de `regras-do-anuncio.md`, nada político, 13 nunca solto.
6. Palavras contadas por extenso; duração a 2,2 por segundo e a 2,24, como informação. Não existe teto: cortar só o beat que não paga a atenção.
7. Capa: a headline escolhida entre as três da seção 8, número que está no vídeo, chip em y 330. Uma capa por gancho, três desenhos diferentes (Rodrigo, 25/12/2026).
8. Plano de edição com a palavra de entrada e o número exato de cada efeito; efeito inédito marcado para teste.
9. DNA conferido contra as peças aposentadas e as recentes (o brief traz a lista).
10. Nota com o "por quê" em cada linha; o que o revisor marcou e não corrigiu, escrito.
11. As três headlines e os três ganchos pela seção 8: cada um de um mecanismo diferente, nenhum resumindo o outro, os três ganchos encaixando na mesma primeira frase do corpo (lida em voz alta) e o filtro de tamanho falado até 15 s em qualquer das três versões.
12. A língua do dono pela `scripts/conselho.py lingua` sem nenhum "proibido", o guardião do método dizendo "liberada" e o árbitro dizendo "vai ao Rodrigo" (`conselho.md`, versão 4, 18/11/2026). No modo brief fechado, a conferência da língua, a nota 9 do revisor e o dono leigo bastam (sem guardião nem árbitro). Faixa de faturamento com verbo: "dono de restaurante que fatura mais de cem mil por mês". Os 14%, quando citados, com "depois do imposto, da folha e do seu salário". Uma promessa só no convite. Nada de culpar cozinha, equipe ou dono.

## 5. O que a edição espera e devolve

O `preparar.py` da `/reels-editar` aceita a pasta `A## - ...`: acha o bruto, `CAPA_*.png`, o roteiro por `*roteiro*.html`, transcreve e grava o trabalho em `trabalho\A##\`. O `_edicao_A##.json` segue o modelo do Reel com os campos do anúncio: `tag_fixa` ("DONO DE RESTAURANTE"), `tag_y`, `titulo_sem_entrada`, `pilula` (fonte e data), `titulo` (as linhas da capa), `contadores` com os efeitos de `animacoes2.py`, `fundo_divisao` "vidro", `cor_esfriar`, `cor_legenda`. Devolve `A##_editado.mp4` e a prévia leve. Depois da edição, a ficha do publicado sai da transcrição (`trabalho\A##\fala.txt`): duração real, ritmo e o segundo em que o filtro de faturamento é falado.

## 6. O brief por leva, legível pelo script

Arquivo `meus-produtos/dono-14/entregas/criativos/briefing-{leva}.html` (ex.: `briefing-A58-A60.html`), escrito pela sessão que planeja a leva. Pode ter o texto em prosa que quiser (placar, lições, teto de promessa), desde que traga **uma tabela com uma linha por peça** neste formato, que o `peca.py brief A58` lê:

```html
<table class="pecas">
<tr><th>Peça</th><th>Ângulo (Mandala)</th><th>Gancho e prova</th><th>Fonte</th><th>Teste e capa</th></tr>
<tr>
  <td><span class="pc">A58</span><br>Título curto da peça</td>
  <td>Atualidades (18) com Contraste (11), sobre a base do A39</td>
  <td><div class="quote">A primeira frase falada, que abre pela tensão.</div>O que a peça prova, o conceito nomeado, o inimigo, o CTA.</td>
  <td>Abrasel, 02/10/2026; pesquisa dos 482 donos</td>
  <td>7 dias a R$ 60 a partir de 12/11; capa de número, chip ABRASEL · 02/10</td>
</tr>
</table>
```

O script procura o código no `span.pc` (ou em um `td.pc`), lê as cinco colunas nesta ordem e devolve a linha, as outras peças da mesma leva e os anúncios recentes (título, nota, Mandala e conceito de cada roteiro). Sem briefing com o código, a skill pergunta o ângulo ao Rodrigo e segue.

## 7. Publicação na conta (resumo; o passo a passo está na Fase 6 da trilha A)

- Modo da conexão pelo `META_AUTH_MODO` do `.env` (padrão da seção "LEITURA SEGURA DO .env" do CLAUDE.md): `MCP_CONECTOR` usa as tools `ads_*`; `APP` usa `curl` com o token por substituição, um por chamada.
- **Vídeo e capa na biblioteca da conta.** No conector, pelo envio de mídia da lacuna L1 da `trafego-conexao` (desde 20/11/2026; teste com o R040): envio direto pela skill (`ads_create_upload_url` + `curl --data-binary` + `ads_finalize_upload`) ou, enquanto a Meta não liberar esse envio para a conta, a janela do conector (`ads_creative_upload_media` com `LOCAL_FILE`: o Rodrigo clica em "Choose files", escolhe `A##_editado.mp4` e `CAPA_A##_*.png`, "Continue" e envia). Gerenciador só como última reserva. O nome do arquivo vira o nome na biblioteca. Depois, a skill acha o vídeo com `ads_get_ad_videos` (pelo título, até `ready`) e a imagem com `ads_get_ad_images` (hash). No modo App, `POST graph-video /advideos` e `POST /adimages`, miniatura `is_preferred` do vídeo ou a capa.
- **Conjunto de teste** criado com `ads_create_ad_set` a partir do último conjunto aprovado (`source_adset_id` do A51/A52, lido com `ads_get_ad_entities`, nunca de memória), nome `A## - Frio 25-55 - Feed+Reels`, R$ 60 por dia em centavos na unidade que o schema pedir, `start_time` 00h01 e `end_time` 23h59 do sétimo dia, `targeting_automation.advantage_audience` 0 com `advantage_audience_off_reason` ADVERTISER_REQUESTED_OFF (pedido do Rodrigo, conferido no targeting dos conjuntos anteriores).
- **Criativo** com `ads_create_creative`: `video_id`, `image_hash` da capa (miniatura obrigatória), `page_id` e `instagram_user_id` da conta (lidos com `ads_get_ad_account_pages` e `ads_get_ig_accounts`), `message` = legenda A, `headline` e `description` = seção B, `call_to_action_type` LEARN_MORE, `link_url` = `/sessao60` com os UTMs dinâmicos do padrão da conta, `name` = `A## - {título}`. "Vários anunciantes" desligado: `contextual_multi_ads` com `enroll_status` OPT_OUT no criativo quando o schema aceitar; conferir depois no Gerenciador.
- **Anúncio** com `ads_create_ad` no conjunto novo, `creative_id` do criativo, nome `A##`. O conector cria em rascunho: quem publica é o Rodrigo no Gerenciador, ou a skill com `ads_activate_entity` na campanha, só com um segundo "sim" explícito.
- **Conferência pela API** depois de criar: orçamento, datas, targeting (Advantage+ 0, idades, Brasil, Feed e Reels, só celular), otimização Lead, atribuição, UTM, status. Texto principal e vídeo de anúncio criado a partir de publicação não são legíveis: conferir no Gerenciador.
- **Caminho alternativo:** o Rodrigo cria o conjunto e o anúncio no Gerenciador seguindo a lista de configuração da peça aprovada, e a skill confere pela API.

## 8. As três headlines e os três ganchos (Rodrigo, 11/12/2026)

Todo anúncio novo sai com **três headlines**, das quais o Rodrigo escolhe uma, e **três ganchos falados**, que ele grava todos. O corpo é um só. Saem três versões do vídeo, uma por gancho, cada uma com a sua capa (Rodrigo, 25/12/2026, no A63), a mesma legenda e o mesmo título: o teste mede o conjunto de gancho e capa.

### As três headlines (alto CTR)

A headline é a frase da capa (o primeiro quadro e a miniatura do vídeo) e, com até 40 caracteres, também o título da Meta. É o que faz o dono parar e tocar.

- **Três mecanismos, uma headline de cada:**
  1. **Número com perda:** o valor em reais ou o tempo que o dono perde, que o vídeo prova (ex. de forma: "R$ 72 MIL POR ANO" sobre a linha "NO SEU CMV").
  2. **Contraste ou inimigo:** a contradição que o dono vive ou o culpado concreto (ex. de forma: "O PRATO QUE MAIS VENDE / É O QUE MAIS TIRA").
  3. **Lacuna:** diz que existe uma coisa e não diz qual, e o vídeo responde (ex. de forma: "A CONTA QUE O CONTADOR NÃO FAZ").
- **Regras:** até 6 palavras e 40 caracteres, em duas linhas; frase própria, nunca o resumo do gancho (resumo é mais fraco que o gancho); o dono se reconhece em um segundo; número só se estiver no vídeo; promessa que o vídeo não cumpre fica fora (clique sem perfil sobe o CPL de perfil); sem pergunta, sem exclamação, sem travessão; ligada à Urgência Oculta da tese.
- **Como mostrar:** para cada uma, a frase, o mecanismo, por que deve dar CTR alto (com dado da conta quando houver: a capa ou o título de peça parecida e o CTR dela no cockpit) e o risco. Recomendar uma. Quem escolhe é o Rodrigo; a capa só é desenhada com a escolhida.

### Os três ganchos falados (três versões)

- **Gancho simples (Rodrigo, 11/12/2026: "a gente perde muito tempo com dono de restaurante e tenta fazer um gancho muito complexo"):**
  - **Uma ideia só**, numa frase.
  - **A tensão nas primeiras 6 palavras** (cerca de 3 segundos falados): perda concreta, contradição, cena reconhecível ou crença derrubada. Nada de contexto, apresentação ou preparação antes dela.
  - **No máximo 15 palavras** (cerca de 7 segundos).
  - **O QUEM dentro da frase**, sem gastar a abertura: "seu restaurante" no meio da tensão, mais a pílula na tela desde o primeiro quadro, com DONO DE RESTAURANTE e o tamanho (+ DE R$ 100 MIL POR MÊS). Ex.: "O prato que mais vende no seu restaurante pode ser o que mais te dá prejuízo." e "A segunda-feira vazia do seu restaurante paga o mesmo aluguel do sábado cheio."
- **Os três ganchos começam diferente entre si e diferente dos anúncios recentes (Rodrigo, 17/12/2026: "eu não quero todas as falas começando igual").** Nenhum abre com "Dono de restaurante" na frente: quem carrega o filtro no primeiro segundo é a tela, e a fala começa pela tensão. O controle do G1 (11/12/2026) está encerrado; nos ganchos gravados do A58 ao A60 ele já não era usado.
- **O filtro falado continua:** a primeira frase do corpo, igual nas três versões, diz "dono de restaurante" com o TAMANHO (ex.: "Isso vale para dono de restaurante que fatura mais de cem mil por mês"), e assim os dois caem dentro dos 15 s em qualquer versão.
- **Três tipos, um de cada:** cena que o dono vive; número ou dado com fonte e data; e crença errada ou inimigo com virada. Os três defendem a mesma tese.
- **Encaixe:** os três terminam de modo que a primeira frase do corpo entra sem ajuste. Conferir lendo em voz alta gancho e corpo, um por um.
- **De onde vêm:** os ganchos aprovados do arsenal (`meus-produtos/dono-14/entregas/criativos/arsenal-de-ganchos-validacao.html`) e o banco da seção 5 de `panorama-angulos-dono14.md`; um pode ser novo. Anotar o código de origem de cada um.
- **Os três combinam com o título escolhido**, e cada capa se liga ao seu gancho.
- **Cena de restaurante no gancho:** entra por motion ou tela dividida, com plano próprio por gancho na seção H (H0-G1, H0-G2, H0-G3).
- **Conferência:** os três passam pela `revisor-anuncio` e pela `conselho.py lingua`. A nota do roteiro é dada com o G1; G2 e G3 não podem ficar abaixo dele no critério do gancho (25 pontos).

### Gravação, edição e conta

- **Gravação, num arquivo só e nesta ordem:** G1, G2, G3 e o corpo uma vez, com três segundos de silêncio entre um gancho e o próximo. Errou, repete a frase inteira.
- **Edição:** uma transcrição só. O `_edicao_A##.json` da primeira versão remove G2 e G3; as outras duas são cópias que trocam só o `remover`, o plano do gancho (H0) e o nome do arquivo final, renomeado para `A##_G{n}_editado.mp4` depois de cada render. A ficha do publicado sai para cada versão, com o segundo do filtro de tamanho.
- **Conta:** um conjunto `A## - Frio 25-55 - Feed+Reels`, com os três anúncios `A##-G1`, `A##-G2` e `A##-G3`, uma capa por gancho, mesma legenda, título e link. Verba em aberto (o Rodrigo decide depois, 11/12/2026): R$ 30 por gancho (R$ 90 no conjunto) ou R$ 60 divididos nos três; até lá, perguntar na Fase 6. Teste de 7 dias.
- **Leitura:** no dia 3, a taxa de gancho e o CTR de cada versão (contra 33 a 40% e contra o A39); no dia 8, o CPL de perfil e os cadastros de perfil de cada uma. O gancho vencedor e o veredito entram no estado (`resultado.vencedor`) e na casa da matriz em `panorama-angulos-dono14.md`.

