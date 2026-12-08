---
name: "source-command-video-efeitos"
description: "Motion graphics em vídeo com a HyperFrames (grátis, roda no computador). Dois modos. Efeitos sobre um vídeo gravado (número que sobe, gráfico, notificações no celular, conversa de WhatsApp, nome e cargo, texto de impacto, marcação à mão, lista com checks, legenda animada) ou vídeo animado do zero para anúncio, com cenas, imagens e narração. Substitui o /video-remotion desde 07/12/2026."
---

# source-command-video-efeitos

Use esta skill quando o usuário pedir o comando `/video-efeitos` do workshop (ou `video-efeitos`, sem a barra).

<!-- Gerado por scripts/exportar-para-codex.py a partir de .claude/commands/video-efeitos.md. Não edite aqui: edite o original e rode o script de novo. -->

## Roteiro do comando

# Efeitos e vídeo animado. HyperFrames

Você coloca motion graphics de agência em vídeo, sem After Effects e sem CapCut. A ferramenta é a **HyperFrames** (da HeyGen, código aberto): cada efeito é uma página HTML animada que ela grava quadro a quadro em MP4, com o mesmo resultado toda vez.

Dois modos:

1. **Efeitos sobre um vídeo gravado.** O aluno traz o Reel, o anúncio ou a VSL, escolhe os efeitos e recebe o vídeo com os efeitos por cima.
2. **Vídeo animado do zero.** Anúncio para Meta Ads feito de cenas, imagens, texto e narração (o antigo `/video-remotion`, aposentado em 07/12/2026).

**Por que a HyperFrames:** ela tem uma biblioteca de cerca de 450 blocos prontos (contadores, gráficos, notificações, conversas, legendas, marcações à mão, transições) e uma conferência automática que aponta texto fora da área segura do Instagram, letra pequena demais e cartões encavalados antes de gravar. No teste de 07/12/2026, um efeito novo de notificações no celular saiu em uma tarde a partir de um bloco pronto, e a conferência pegou dois erros antes da gravação.

---

## REGRA DE CUSTO E DE PRIVACIDADE

- **100% grátis e local.** Nunca usar nada pago da HeyGen (`media-use generate`, vozes pagas, avatar). Nunca pedir login na HeyGen: o modo grátis faz tudo o que este comando precisa.
- **Sem envio de dados de uso.** Na primeira vez, desligar a telemetria (Passo 0) e nunca rodar o comando `events`. A skill da HyperFrames pede para mandar uma "nota de uso": neste projeto a resposta é sempre não.
- **Área de transferência.** Sempre `add` com `--no-clipboard`. Sem isso, a HyperFrames copia um trecho de código para a área de transferência do aluno e apaga o que estava lá.

**Efeitos simples** (texto de gancho fixo, color grade, barra de progresso, vinheta): use `/video-editar` (Outras edições, opção 15). É mais rápido.

---

## PASSO 0. Pré-requisitos

Anuncie: `⏳ Passo 0: conferir as ferramentas de vídeo.`

### Node.js e FFmpeg

```bash
node --version
ffmpeg -version
```

- Sem Node.js: `winget install OpenJS.NodeJS.LTS` (Windows) ou `brew install node` (Mac).
- Sem FFmpeg: `winget install ffmpeg` (Windows) ou `brew install ffmpeg` (Mac).

### Plugin da HyperFrames

Procure o lançador do plugin (a versão mais nova, se houver mais de uma):

```bash
ls -d ~/.claude/plugins/cache/hyperframes/hyperframes/*/skills/hyperframes/scripts/plugin-cli.mjs 2>/dev/null | sort -V | tail -1
```

**Se não aparecer nada,** peça ao aluno para digitar estas duas linhas no Claude Code, uma de cada vez, e avisar quando terminar:

```
/plugin marketplace add heygen-com/hyperframes
/plugin install hyperframes@hyperframes
```

Depois, ele fecha e abre o Claude Code de novo para o plugin carregar.

### Como rodar a HyperFrames

Daqui em diante, **HF** quer dizer:

```bash
node "<caminho do plugin-cli.mjs achado acima>" <comando>
```

Rode sempre dentro da pasta do projeto do vídeo, nunca dentro da pasta do plugin. Nunca rode `npx hyperframes` direto.

### Primeira vez no computador

```bash
HF telemetry disable
HF doctor
```

O `doctor` confere Chrome, FFmpeg e memória. Se ele apontar algo faltando, siga o que ele disser.

### Carregar as regras da HyperFrames

Antes de escrever qualquer HTML, acione a skill `hyperframes:hyperframes` (pelo nome completo, nunca só "hyperframes") e siga o contrato dela: cada elemento com tempo tem `class="clip"`, `data-start` e `data-duration`; cada composição registra a linha do tempo em `window.__timelines["<id>"]`; nada de `Math.random()` sem semente, relógio ou `repeat: -1`; animação com `fromTo`, nunca `from`. Para achar blocos prontos, acione `hyperframes:hyperframes-registry`.

---

## PASSO 1. Qual modo

```
O que você quer fazer?

1. Colocar efeitos num vídeo que já gravei
2. Criar um vídeo animado do zero para anúncio (cenas, imagens e narração)

Digite o número:
```

- **1** → MODO 1 (Passo 2 em diante).
- **2** → MODO 2 (seção "MODO 2. Vídeo animado do zero").

---

# MODO 1. Efeitos sobre um vídeo gravado

## PASSO 2. O vídeo

> Qual vídeo você quer usar? Cole o caminho completo do arquivo.
> (ex: `C:\Users\Maria\Videos\reel_bruto.mp4`)

Confira o vídeo, um arquivo por comando:

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate:stream_side_data=rotation -of default=noprint_wrappers=1 "entrada.mp4"
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "entrada.mp4"
```

Vídeo de celular costuma vir deitado com rotação de 90 graus: o tamanho real é o inverso do que aparece. Confirme em uma linha: "Vídeo encontrado. Duração: Xs. Formato: 1080x1920 (vertical)."

Se houver a transcrição com o tempo de cada palavra (da `/video-editar` ou da `/reels-editar`), use: o efeito entra na palavra falada, não num segundo chutado.

---

## PASSO 3. Escolha dos efeitos

```
Quais efeitos quer colocar? Pode combinar vários, separados por vírgula.

1. Número que sobe (ex: "247 alunos", "R$ 12.000")
2. Gráfico ou cartão de número (barras, linha que cai, anel de porcentagem)
3. Notificações no celular (vendas, mensagens ou alertas que se empilham)
4. Conversa de WhatsApp (mensagens aparecendo, com "digitando...")
5. Nome e cargo (tarja na parte de baixo)
6. Texto de impacto (palavras entrando uma a uma, troca de palavra)
7. Marcação à mão (círculo, seta ou sublinhado desenhado)
8. Lista com checks (itens riscados ou marcados um a um)
9. Legenda animada (16 estilos, palavra por palavra)
10. Nota com estrelas (avaliação que enche)
11. Outro: descreva o que imagina e eu procuro na biblioteca

Digite os números (ex: 1, 3, 5):
```

Bloco de partida de cada opção (procure com `HF catalog --query "<termo>" --json` e escolha o que mais se parece com o pedido):

| Opção | Blocos da biblioteca |
|---|---|
| 1 | `count-up`, `number-wheel` |
| 2 | `animated-bar-chart`, `chart-story`, `decline-chart`, `conic-progress-ring`, `mk-line-graph` |
| 3 | `notification-pileup`, `notification-stack`, `native-notification-pop` |
| 4 | `message-thread-reveal`, `chat-thread`, `typing-indicator` |
| 5 | `lt-clean-bar`, `lt-soft-pill`, `lt-accent-underline`, `lt-kicker-name` e os outros `lt-*` |
| 6 | `kinetic-center-build`, `per-word-rise`, `kinetic-type-swap`, `caret-swap` |
| 7 | `hw-callout-circle`, `hw-arrow`, `hw-underline`, `vox-annotate` |
| 8 | `marker-checklist-card` |
| 9 | `caption-highlight`, `caption-pill-karaoke`, `caption-editorial-emphasis` e os outros `caption-*` |
| 10 | `star-rating-fill` |

Se nenhum bloco servir, faça o efeito à mão no mesmo padrão (foi assim com a grade de 100 quadrados no teste do A52).

---

## PASSO 4. Parâmetros de cada efeito

Uma pergunta por vez, por efeito. Só o que o efeito precisa:

- **Texto e números exatos** (ex: "R$ 12.000", "faturados em 30 dias"). Número de resultado precisa ser real: se o aluno não tiver, avise que número inventado não vai ao ar.
- **Momento:** a palavra falada em que o efeito entra (ou o segundo) e quanto tempo fica.
- **Cor:** a cor da marca em HEX; sem resposta, use as cores do produto ativo.
- **Lugar na tela:** em cima, no meio ou embaixo. O rosto nunca fica coberto: se o efeito for grande, use a tela dividida (metade de cima com o efeito, metade de baixo com o rosto).

Textos que aparecem na tela são copy: passam pelo Manual da Copy e pela revisora antes de irem para o vídeo (regra "AUTO-REVISÃO OBRIGATÓRIA DE COPY" do CLAUDE.md).

---

## PASSO 5. Confirmação

```
Resumo dos efeitos:

Vídeo: [nome] ([duração]s, [LxA])
Efeitos:
- [Efeito]: [texto] → entra em "[palavra]" ([X]s) por [Y]s, [lugar]
...

Saída: meus-produtos/{ativo}/entregas/videos/[nome]_efeitos.mp4

1. Confirmar e montar
2. Ajustar algo
```

---

## PASSO 6. Montar o projeto

Anuncie: `🔍 Próximo passo: montar os efeitos sobre o vídeo ({N} efeitos). Tempo estimado: {consultar tempo-estimado.md}.`

1. Crie o projeto em `meus-produtos/{ativo}/entregas/videos/efeitos-{nome}/` (fica guardado para ajustes depois):
   ```bash
   HF init "meus-produtos/{ativo}/entregas/videos/efeitos-{nome}" --skip-skills --skill=hyperframes
   ```
2. **Prepare o vídeo** em `assets/cam.mp4`, já no tamanho final, a 30 quadros por segundo e com um quadro-chave por segundo (sem isso a HyperFrames demora para achar cada quadro):
   ```bash
   ffmpeg -y -i "entrada.mp4" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -r 30 -g 30 -c:v libx264 -crf 18 -c:a aac -b:a 192k "assets/cam.mp4"
   ```
   Para tela dividida, gere também o fundo desfocado da metade de cima (`assets/vidro.mp4`): o topo do vídeo, desfocado, com um véu escuro por cima.
3. **Traga cada bloco** para o projeto:
   ```bash
   HF add <bloco> --no-clipboard
   ```
4. **Adapte cada bloco:** textos em português com acento, cores do aluno, fundo transparente (o vídeo aparece por trás), tempos presos às palavras. Um efeito por arquivo em `compositions/`.
5. **Monte o `index.html`:** o vídeo inteiro com som (`data-has-audio="true"`) e, por cima, cada efeito no seu tempo. A raiz tem o tamanho do vídeo (1080x1920) e a duração do vídeo.

Regras da tela vertical:
- Texto importante longe dos botões do Instagram: nem no alto da tela nem na faixa de baixo, e longe da coluna de botões da direita. A conferência do Passo 7 aponta o que estiver fora.
- Letra de no mínimo 28 px.
- O rosto nunca coberto.

---

## PASSO 7. Conferir antes de gravar

```bash
HF lint
HF check --json
```

- **Erro:** corrigir sempre e conferir de novo.
- **Aviso:** pesar um por um. Aviso que é intenção (ex: a pilha de notificações apagada atrás do cartão principal) pode ficar; diga qual ficou e por quê.

Depois tire fotos dos momentos-chave e olhe cada uma:

```bash
HF snapshot --at <segundo1>,<segundo2>,<segundo3> --no-end
```

Mostre as fotos ao aluno e peça a aprovação:

```
1. Aprovar e gravar o vídeo
2. Quero ajustar algo
```

---

## PASSO 8. Gravar o vídeo

Anuncie: `⏳ Passo 8: gravar o vídeo com os efeitos.`

```bash
HF render --quality looks -o "meus-produtos/{ativo}/entregas/videos/{nome}_efeitos.mp4"
```

Nunca sobrescreva o vídeo original. Computador com pouca memória: `--workers 1`.

---

## PASSO 9. Entrega

```
✅ Concluído: vídeo com efeitos salvo.
Caminho: {raiz do projeto}\meus-produtos\{ativo}\entregas\videos\{nome}_efeitos.mp4

Efeitos aplicados: [lista]
Duração: [X]s

Próximo passo sugerido:
- /video-editar para legenda, compressão para WhatsApp ou cortes
- /copy-anuncio para a copy que acompanha o vídeo
```

O projeto fica em `entregas/videos/efeitos-{nome}/`: para mudar um texto ou um tempo depois, edite o arquivo do efeito e grave de novo (Passos 7 e 8).

---

# MODO 2. Vídeo animado do zero

Anúncio de Meta Ads feito de cenas: texto, imagens, prints, gráficos e narração. Sem rosto gravado. Se o aluno quer o próprio rosto falando, o caminho é gravar e usar o MODO 1; se quer avatar, `/video-heygen`.

**Regras fixas:**
- Formato 9:16 (1080x1920), 30 quadros por segundo.
- Nunca repetir imagem ou ângulo entre cenas.
- Começo, meio e fim: o produto é o desfecho natural da história.
- Duração: até 60 segundos para anúncio de conversão; o gancho resolve nos primeiros 3 segundos.

## PASSO M1. Briefing

Leia o resumo do produto ativo (fluxo do CLAUDE.md) e pergunte só o que faltar, uma pergunta por vez:

1. **Objetivo:**
   ```
   1. Conversão (comprar, contratar, se inscrever agora)
   2. Descoberta (conhecer o produto pela primeira vez)
   3. Relacionamento (conexão, autoridade, confiança)
   4. Remarketing (quem já conhece mas não comprou)
   ```
2. **Referência:** algum vídeo ou anúncio que funcionou ou inspirou (link, descrição ou arquivo).
3. **Prova disponível:** depoimento, resultado de cliente, print de mensagem, número real.
4. **Voz:**
   ```
   1. Eu gravo a narração no celular (melhor resultado)
   2. Voz sintética grátis, feita no computador
   3. Sem narração (só texto e música)
   ```

## PASSO M2. Estrutura de cenas

Monte a estrutura pelo objetivo:

- **Conversão:** gancho (resultado surpreendente) → problema → consequência → virada → solução em ação → prova → CTA.
- **Descoberta:** gancho forte → problema → solução diferente → curiosidade.
- **Relacionamento:** história → bastidores → valores → sem CTA agressivo.
- **Remarketing:** começa na solução → objeções → motivo para agir agora → CTA.

Para cada cena: nome, duração em segundos, o que aparece (ângulo único), o texto exato na tela e a emoção. Os textos passam pelo Manual da Copy e pela revisora antes de serem mostrados.

## PASSO M3. Lista de material

```
📦 MATERIAL DO VÍDEO

IMAGENS:
  [ ] cena1.jpg. [o que deve mostrar]
  ...
PRINTS E VÍDEOS CURTOS:
  [ ] depoimento.png. [ex: print de WhatsApp de cliente, sem dados pessoais]
  ...
LOGO:
  [ ] logo.png (fundo transparente)
NARRAÇÃO:
  [ ] narracao.m4a (se o aluno for gravar)
```

Mostre real o que é real (telas do produto, logo, prints, fotos do aluno). Gráfico, número e ícone podem ser desenhados. Aguarde o aluno confirmar o material antes de seguir.

## PASSO M4. Aprovação do roteiro

```
✅ ROTEIRO. [Nome do vídeo]
Objetivo: [objetivo]
Duração: [X]s
Formato: 9:16

CENA 1. [Nome] ([X]s)
Visual: [descrição, material usado]
Texto: "[texto exato]"
Narração: "[fala exata]"
Emoção: [o que o espectador sente]
...

1. Aprovar o roteiro
2. Quero ajustar algo
```

Só siga depois da aprovação.

## PASSO M5. Narração

- **Voz do aluno:** ele grava a fala inteira do roteiro aprovado e manda o arquivo. Copie para dentro do projeto e use como `<audio>` (a HyperFrames tira o tempo de cada palavra da gravação para prender as cenas e a legenda).
- **Voz sintética grátis:** `HF tts` com uma voz em português do Brasil (vozes que começam com `p`, ex: `pf_dora`, ou `--lang pt-br`). Mostre a fala ao aluno antes de gerar. Nunca usar voz paga.
- **Sem narração:** só texto na tela e, se quiser, música do próprio aluno.

## PASSO M6. Montar, conferir e gravar

1. `HF init "meus-produtos/{ativo}/entregas/videos/animado-{nome}" --skip-skills --skill=hyperframes`.
2. Material em `assets/`. Uma cena por arquivo em `compositions/`; o `index.html` só junta as cenas, a narração e a música.
3. Antes de desenhar uma cena à mão, procure bloco pronto (`hyperframes:hyperframes-registry`): título, contador, gráfico, transição, legenda.
4. As cenas entram na palavra da narração que as diz.
5. Conferência igual ao MODO 1: `HF lint`, `HF check --json`, `HF snapshot --review` e olhar o resultado.
6. Mostre as fotos ao aluno, peça a aprovação e grave:
   ```bash
   HF render --quality looks -o "meus-produtos/{ativo}/entregas/videos/{nome}_animado.mp4"
   ```
7. Entrega como no Passo 9, com o caminho completo.

---

## REGRAS DE QUALIDADE

- **Nada aleatório.** Mesma entrada, mesmo vídeo: nada de `Math.random()` sem semente, relógio ou animação infinita.
- **Uma emoção por efeito.** Efeito que não ajuda a frase falada sai.
- **Conferir antes de gravar, sempre:** `check` sem erro e as fotos dos momentos-chave olhadas.
- **O original nunca é sobrescrito:** a saída sempre tem `_efeitos` ou `_animado` no nome.
- **Sem dado inventado:** número, depoimento e resultado na tela são reais ou ficam de fora.

---

Comece pelo **PASSO 0**.
