# Avaliação de ferramentas de vídeo para o Severino

Passagem da sessão na nuvem de 06 e 07/12/2026 para uma conversa local, no computador do Rodrigo.

> Para a conversa local: isto é continuação de uma dúvida técnica sobre o projeto (exceção 3 da "REGRA DE ABERTURA DE SESSÃO" do CLAUDE.md). **Não acionar o `produto-novo`.** Responder em pt-BR, uma pergunta por vez, sem mostrar código ao Rodrigo.

A sessão na nuvem não alterou nenhum arquivo do projeto além deste. As avaliações vieram dos READMEs oficiais e, no caso do FFmpeg, do código-fonte do filtro. Nenhuma ferramenta foi instalada nem testada ainda.

---

## Resumo

| Ferramenta | Custo | Veredito |
|---|---|---|
| HyperFrames (HeyGen) | Grátis no render local | **Testar** no motion dos anúncios A## |
| Taste Skill | Grátis | Só o conferidor, ou um site institucional |
| Remotion | Grátis até 3 funcionários; empresa maior paga | **Não investir**; o `/video-remotion` precisa de reforma ou aposentadoria |
| Whisper no FFmpeg 8 | Grátis | **Manter** o da `/reels-editar`; melhoria opcional no `/video-editar` |
| Mapa "Claude Video Editor Map" | Grátis | Quase tudo já existe no Severino; 3 ideias novas |

---

## 1. HyperFrames (heygen-com/hyperframes)

**O que é:** motor que transforma HTML, CSS e animações GSAP em MP4. Grava a página quadro a quadro num Chrome sem janela e junta tudo com o FFmpeg. A mesma entrada gera sempre o mesmo vídeo.

**Custo:** licença Apache 2.0, sem custo por vídeo e sem limite comercial. Opcionais pagos ou com conta: render na nuvem da HeyGen (preço não informado no README), render na própria conta da AWS, compartilhamento por link (5 projetos grátis) e o app Studio Pro (US$ 25 por mês).

**Requisitos:** Node 22.19 ou mais novo e FFmpeg.

**Skills:** 9 no total. O núcleo é `/hyperframes` (regras e passo a passo), `/hyperframes-cli` (checar, pré-visualizar, renderizar) e `/hyperframes-registry` (cerca de 450 blocos prontos: legendas animadas, texto cinético, gráficos, transições). Outras: `/remotion-to-hyperframes`, `/slideshow`, `/figma`.

**Encaixe:** a `/reels-editar` já grava telas em HTML quadro a quadro (`telas.py`, `gravar_motion`, `window.cena`, `data-fala`), e o `/video-efeitos` usa a mesma receita (GSAP, Chrome sem janela, FFmpeg). A HyperFrames é a versão pronta e mantida disso. A biblioteca de blocos poupa tempo no "efeito inédito" que o `/peca` manda provar antes da gravação do anúncio.

**Riscos:**
- A descrição da `/hyperframes` pede para ser carregada em qualquer pedido de vídeo. Instalada no projeto, pode tomar a frente da `/reels-editar` e do `/peca`.
- Está em inglês e não segue as regras do Severino (uma pergunta por vez, sem mostrar código, Light Copy, gate 🛡️).
- Não trata o bruto: áudio D, cor C, corte em pausa e legenda continuam na `/reels-editar`.
- Dependência externa que muda rápido.

**Como instalar (no usuário, fora do projeto):**

```
claude plugin marketplace add heygen-com/hyperframes
claude plugin install hyperframes@hyperframes
```

Chamar sempre pelo nome `/hyperframes:hyperframes` durante o teste.

---

## 2. Taste Skill (Leonxlnx/taste-skill, versão 2.5.1)

**O que é:** constrói sites institucionais no padrão de empresa grande. Sorteia paleta, fontes e um de 11 layouts de abertura, monta uma seção por tela com fotos de bancos livres e confere a página em 5 larguras de tela num Chrome sem janela antes de entregar.

**Custo:** licença MIT, sem chave de API. Requer Node 22 ou mais novo e Chrome ou Edge; FFmpeg é opcional.

**Conflitos com o Severino:**
- Fere o Checklist 2 do CLAUDE.md ("Proibido criar CSS ou componentes que não estejam nos arquivos de referência"): traz design system próprio.
- "Uma seção por tela" e texto enxuto não servem para a página 8D de 11 seções. O revisor de texto dela (`copy-lint`) segue outra régua, em inglês.
- Liga um gancho que segura a entrega até a página passar no conferidor.

**Onde pode servir:** num site institucional (mentoria, marca pessoal), ou só o conferidor (`scripts/consistency.mjs`) para auditar páginas que o Severino já gera, como complemento do `/pagina-performance`.

**Instalação, se testar:** `/plugin marketplace add Leonxlnx/taste-skill` e `/plugin install taste-skill@taste-skill` (nome fica `taste-skill:...`).

O Reel do @falandonerd que a citou chama a skill de "o acabamento final", o que bate com usar só o conferidor.

---

## 3. Remotion

**Licença:** grátis, inclusive comercial, para pessoa física, empresa com até 3 funcionários, organização sem fins lucrativos ou em avaliação. Empresa maior precisa da licença de empresa (preço em remotion.dev). É proibido revender o Remotion modificado.

**Skills oficiais:** remotion-dev/skills (`/remotion-best-practices`, `/remotion-create`, `/remotion-markup` e outras). Resolvem a parte técnica, não os problemas do comando do Severino. Licença do repositório das skills não confirmada.

**Problemas do `.claude/commands/video-remotion.md`:**

| Problema | Onde |
|---|---|
| Copia a estrutura de `~/cple-videos/`, que não existe no computador do aluno | Passo 5 |
| Fundo bordô `#8B1A3E`, fonte Inter e logo fixos de outra marca | Passo 5 |
| Não lê o produto ativo nem o `resumo-produto.md`; pergunta produto e público de novo | Passo 1 |
| Faz 5 perguntas numa mensagem | Passo 1 |
| Roteiro não passa pela revisora nem pelo Light Copy | Passos 2 e 6 |
| Usa só os 4 objetivos, sem os 18 tipos da Mandala | Passo 2 |
| Mostra código ao aluno e fala em "codificar" | Passos 4 e 7 |
| Narração pela OpenAI (`tts-1-hd`, voz `nova`), modelo antigo que costuma soar com sotaque estrangeiro em português | Passo 7 |
| Faixas numéricas quebradas por uma troca antiga do travessão: "60. 90 segundos", "2. 3 frases", "(0. 5s)" (6 ocorrências) | Vários |
| Sem anúncio de próximo passo e sem linha no `tempo-estimado.md` | Todo o comando |

Hoje só o agente `video-maker` e o `/trafego-criativos` apontam para ele; o fluxo real (`/peca` com `/reels-editar`) não usa.

**Decisão:** escolher entre aposentar o comando ou reescrevê-lo sobre a HyperFrames **depois** do teste dela. Se for mantê-lo até lá, a correção mínima é: arrumar as faixas, tirar `cple-videos` e a marca fixa, ler o produto ativo e passar o roteiro pela revisora.

---

## 4. Whisper dentro do FFmpeg 8

Lido no código `libavfilter/af_whisper.c` (versões 8.0, 8.1 e de desenvolvimento).

**O que é:** filtro `whisper` que transcreve durante o comando do FFmpeg, usando o whisper.cpp e um modelo baixado à parte. Saída em texto, SRT ou JSON. Pode usar a placa de vídeo.

**Comparação com a `/reels-editar`** (`.claude/skills/reels-editar/scripts/transcrever.py`, faster-whisper `large-v3-turbo`):

| A `/reels-editar` usa hoje | Filtro do FFmpeg |
|---|---|
| Tempo de cada palavra (legenda e `data-fala`) | Na 8.0, só por frase. A 8.1 criou `max_len`, que quebra por palavra |
| Confiança de cada palavra (passo 3 da conferência) | Não entrega; o JSON traz só início, fim, texto e idioma |
| Roteiro como guia de grafia (`initial_prompt`) | Não tem a opção |
| Ouve o áudio inteiro | Blocos de 3 s por padrão, pode cortar palavra na emenda |

**Disponibilidade:** só existe em FFmpeg compilado com `--enable-whisper`. Há relatos de versões para Windows com o filtro (BtbN); não confirmado para a do `winget install ffmpeg`.

**Veredito:**
- `/reels-editar`: manter o faster-whisper.
- `.claude/commands/video-editar.md` (hoje baixa o whisper.cpp à parte, 480 MB, modelo `ggml-small`): melhoria opcional. Se o FFmpeg tiver o filtro, usá-lo; senão, seguir como está. Aproveitar para trocar o `small` por um modelo maior.

---

## 5. Mapa "The Ultimate Claude Video Editor Map" (@shwetacreates)

34 repositórios em 10 colunas (gravar, transcrever, cortar, áudio, legenda, motion, efeitos, reaproveitar, editores completos, publicar).

**Já existe no Severino:** transcrição com faster-whisper, corte pelo texto com a melhor tentativa, áudio a -14 LUFS com limpeza de ruído, legenda palavra por palavra, motion em HTML, vertical e horizontal no mesmo vídeo, capa no quadro 0, prévia para o celular, prévia antes do render, um visual por série e correções registradas na `SKILL.md`.

**O que agrega, em ordem de valor:**

1. **Cortes de vídeo longo para vários Reels.** Única capacidade nova. Transcrever uma live, aula ou podcast, o Claude escolhe de 3 a 5 trechos pela régua, e cada trecho passa pela `/reels-editar`. Não precisa das ferramentas do mapa. Vídeo de sessão com cliente da mentoria só com autorização da pessoa.
2. **Etapa de 48 horas no `/peca`.** Buscar o desempenho do Reel (salvamentos e retenção, as métricas que o `/peca` manda olhar), registrar no catálogo e alimentar o próximo brief. Falta verificar se o Planner ou o Apify dão acesso a essas métricas.
3. **Teste do WhisperX.** Alinhamento fino do tempo de cada palavra; a `/reels-editar` documenta que o Whisper adianta o começo da palavra e estica por cima da respiração. Instalação pesada no Windows.
4. **Demucs**, só se um vídeo gravado no salão vier com música de fundo alta (separa voz de música; o ClearerVoice trata ruído).

**Ignorar:** editores completos (OpenCut, Shotcut, Kdenlive), aumento de resolução, recorte de fundo, LivePortrait, vozes sintéticas (Kokoro, Piper), auto-editor e Remotion (o próprio mapa marca a licença de empresa).

---

## Próximos passos na conversa local

1. **Checagens no PC, sem instalar nada:**
   - versão do Node (precisa de 22.19 ou mais novo);
   - versão do FFmpeg e se `ffmpeg -hide_banner -filters` lista `whisper`.
2. **Com o ok do Rodrigo, instalar a HyperFrames como plugin no usuário** e testar: montar com um bloco da biblioteca um efeito de motion do próximo anúncio A## (ou um efeito já feito antes) sobre um bruto antigo. Comparar tempo e resultado com o `_teste_motion_A##.mp4` de sempre (ver `.claude/skills/peca/SKILL.md`, trilha do anúncio, e `.claude/skills/reels-editar/SKILL.md`, motion).
3. **Pelo resultado, decidir** o destino do `/video-remotion` e do `/video-efeitos`.
4. **Perguntar de onde viria o vídeo longo** do fluxo de cortes (lives, aulas da mentoria, podcast ou outra fonte) e só então desenhar o fluxo.
5. Etapa das 48 horas e teste do WhisperX ficam para quando o Rodrigo pedir.

Qualquer skill ou command alterado em `.claude/` exige rodar `scripts/exportar-para-codex.py` antes de salvar no git.

---

## Fontes

- [README da HyperFrames](https://raw.githubusercontent.com/heygen-com/hyperframes/ef42bef9c303af3bdca108c6c4f4ed01b23626ca/README.md)
- [README da Taste Skill](https://raw.githubusercontent.com/Leonxlnx/taste-skill/HEAD/README.md)
- [Licença do Remotion](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)
- [Skills oficiais da Remotion](https://raw.githubusercontent.com/remotion-dev/skills/main/README.md)
- [Código do filtro whisper do FFmpeg](https://raw.githubusercontent.com/FFmpeg/FFmpeg/master/libavfilter/af_whisper.c)
- [The Register: FFmpeg 8 e o Whisper](https://www.theregister.com/2025/08/28/ffmpeg_8_huffman/)
