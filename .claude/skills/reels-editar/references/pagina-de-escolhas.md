# Página de escolhas (padrão de toda validação de vídeo)

Pedido do Rodrigo em 19/12/2026, no R057: "Ficou bem melhor. Vamos manter isso como novo padrão. Inclua nas skills para todos os vídeos me entregar assim para validar." Antes, as folhas e as perguntas iam no chat e ficava muito texto.

**Vale para:** Reel (R###), anúncio (A##) e remarketing (RM###), nas duas validações: a **rodada 1** (antes da render) e a **rodada 2** (vídeo pronto). Vale também para teste de motion, Reel de IA e comparação de áudio: são perguntas próprias na mesma página.

## Regra do chat

A mensagem leva só o link, uma frase com o que tem de diferente naquele vídeo e "Quando enviar, escreva pronto aqui". Nada de lista de opções, tabela de cortes ou pergunta com números: tudo isso está na página. Dizer "criei a página", nunca "publiquei". Se ele responder pelo chat em vez de clicar, vale a resposta do chat.

## Passo a passo

1. Gerar o material de sempre: plano do `editar_reel.py`, `audio_opcoes.py`, `folhas.py cores` (o mesmo quadro nas oito cores), `folhas.py legendas` (a mesma cena nas doze letras) e, depois dela, `legendas_video.py` (5 s de cada letra em movimento, com a fala), as cinco capas e, quando houver motion, o vídeo de teste de cada um.
2. Escrever `Edicao/_escolhas_R0XX.json` (modelo abaixo) e rodar `{PY} {SKILL}/scripts/pagina_escolhas.py "{pasta}"`. Sai `Edicao/aprovacao/` (rodada 1) ou `Edicao/aprovacao2/` (rodada 2), com `index.html`, as mídias leves e `_publicar.json`. São até dois vídeos por vez: não rodar junto com uma render.
3. Conferir as mídias geradas (abrir as imagens e um quadro de cada vídeo) e ler os textos: frase curta, em linguagem de dono, sem termo técnico.
4. Criar a página com `publish_files` (`files` = o conteúdo de `_publicar.json`; título "R0XX Escolhas da edição") e, na primeira vez, ligar o banco com `declare_capabilities` (`{"db":{}}`). Rodada 2 e correção usam **o mesmo link**: `slug`, `base_version` e `mode` `replace`. Guardar `slug`, `url` e a coleção no estado da peça (`edicao_rodada1.pagina_de_escolhas`).
5. Abrir a página no navegador do app e conferir que tudo carregou. Cliques em claude.ai não funcionam por ali: só rolar e fotografar.
6. Quando ele escrever "pronto", ler com `db_list` a coleção `respostas` (rodada 1) ou `rodada2`. `envio.pronto` precisa ser `true`. O que ficou em branco vem em `envio.em_branco`: vale a sugestão da página; sem sugestão, perguntar. Cada pergunta é um documento com `escolha` (`ajustar` = ler a nota); o ajuste escrito fica em `nota-{pergunta}.texto`; pergunta com `itens` grava um documento por cartão (`desenhos-queda`: `fica`, `tirar` ou `ajustar`, com o texto em `nota-desenhos-queda.texto`). Ler também as notas antes de aplicar: elas mandam mais que a escolha.
7. Aplicar sem perguntar de novo e gravar as escolhas no estado. Só voltar a ele se uma nota pedir algo impossível ou ambíguo.

Sem as ferramentas de página (Codex, por exemplo): mandar o `index.html` pelo chat. As escolhas ficam salvas no aparelho e a página mostra um resumo para ele copiar e colar.

## Modelo da rodada 1

```json
{
 "rodada": 1,
 "perguntas": [
  {"id": "numero", "titulo": "O número que você falou", "sub": "O roteiro dizia 30% e você falou 32%.", "sugestao": "30",
   "opcoes": [
    {"k": "30", "nome": "Corrigir para 30%", "desc": "A fala foi emendada", "video": {"de": 42.4, "ate": 47.0, "audio": "R057_audio_dji_trinta.wav"}},
    {"k": "32", "nome": "Manter 32%", "desc": "Como você falou", "video": {"de": 42.4, "ate": 47.0, "audio": "R057_audio_opcao1.wav"}}]},
  {"auto": "audio", "de": 34.2, "ate": 42.2, "sugestao": "1"},
  {"auto": "cor", "sugestao": "2"},
  {"auto": "legenda", "sugestao": "6"},
  {"auto": "capa", "sugestao": "1", "nomes": [["Subir tudo de uma vez perde o cliente", "Frase inteira"]]},
  {"auto": "cortes"},
  {"auto": "poses"},
  {"id": "desenhos", "titulo": "Os desenhos animados", "sub": "Cada um entra na palavra que você fala.", "itens": true, "largura": 260,
   "opcoes": [{"k": "queda", "nome": "A queda", "desc": "O CMV cai de uma vez", "video": {"arquivo": "_teste_queda.mp4"}}]}
 ]
}
```

- **Perguntas prontas (`auto`):** `audio` (`de` e `ate` em segundos do bruto, uma frase com pausa, cerca de 8 s), `cor`, `legenda` (da folha `legendas`; sem ela, recorta o mockup), `capa` (`arquivos` e `nomes` quando as capas são próprias, um PNG por capa), `cortes` (o vídeo inteiro cortado, a partir do plano), `final` e `capa_final`.
- **Legenda sempre em vídeo de 5 s** (pedido do Rodrigo em 23/12/2026, no R061: "só pelo print fica difícil de eu analisar"). `{PY} {SKILL}/scripts/legendas_video.py "{pasta}" --de 58.0 --ate 63.2 --audio R0XX_audio_opcao1.wav`: 5 s do bruto com uma frase inteira e uma das `palavras_chave`. Precisa do plano e da folha `legendas` antes. Leva de 3 a 5 minutos por causa dos seis estilos animados: rodar em segundo plano. A pergunta `legenda` usa os vídeos sozinha.
- **Cardápio de motions (`{"auto": "motions", "usar": {"placa": "Neste vídeo: vira para FECHADO em ..."}}`), em toda rodada 1** (mesmo pedido: "tá tudo muito igual"). São os 16 efeitos do `cardapio_motions.py`, já gravados em `meus-produtos/_cardapio-motions/`. Em `usar` vão os dois ou três que eu usaria naquele vídeo, com o momento em que entram. Ele responde "Usar neste", "Guardar", "Tirar" ou "Ajustar". Depois do "pronto": gravar `decisao` (`fica` ou `tirar`) e `usado_em` no `cardapio.json`; o que ele tirou não volta à página. Os escolhidos são gravados pela função `camada()` e entram por cima do vídeo.
- **Poses para o banco (`{"auto": "poses"}`), sempre que o take termina com poses** (cobrado pelo Rodrigo em 23/12/2026, no R059, porque a página saiu sem isso). Antes, tirar o quadro mais nítido de cada pose em 4K, sem filtro, para `meus-produtos/linha-editorial/banco-de-poses/`, com o catálogo `_poses_R0XX.json` e a folha `_FOLHA_POSES_R0XX.jpg` (nomes no LEIA-ME de lá). No catálogo, cada pose leva a minha opinião: `sugestao` (`fica` ou `tirar`) e `motivo` em uma frase (R061: "eu quero também sua sugestão entre fica ou tira"). Ele responde "Fica", "Tirar" ou "Ajustar" (`poses-P01`). Depois do "pronto": gravar `status` no catálogo, mandar as recusadas para a lixeira do Windows e registrar a gravação no LEIA-ME.
- **Pergunta própria:** `opcoes` com `k`, `nome`, `desc` e uma mídia: `video` (`arquivo` pronto, `de`/`ate` do bruto ou `trechos`, com `audio` opcional e `poster` em segundos), `som` (`arquivo`, `de`, `ate`) ou `imagem`. Com `itens: true`, cada cartão recebe "Fica", "Tirar" e "Ajustar", com campo próprio para o ajuste, e `sug` na opção mostra a minha sugestão.
- **Resposta em branco nunca trava o envio** (R061, 23/12/2026: "como teve coisa que eu não respondi, ele travou"). O modelo já faz isso: o botão de enviar fica sempre ligado e avisa o que ficou em branco.
- **Só entra o que é decisão dele.** Sem dúvida na fala, não há a pergunta do número; sem motion, não há a dos desenhos. A pose da capa tem pergunta própria (cobrado no R060 e no R061), logo depois da capa, e as poses do banco têm a delas.
- **Uma coisa muda por vez:** na cor, o mesmo quadro; na legenda, a mesma cena; no áudio, a mesma frase.
- **Sempre com sugestão.** Ela aparece primeiro, marcada como "Minha sugestão", e o botão "Aceitar as sugestões" resolve a página em dois toques.
- Trecho que sai por erro de fala vai no `sub` de `cortes`, com a frase dita ("Tirei 'e a primeira coisa', que você repetiu"). Corte que muda o sentido vira pergunta própria com as duas versões.

## Modelo da rodada 2 (vídeo pronto)

```json
{"rodada": 2, "perguntas": [{"auto": "final"}, {"auto": "capa_final"}]}
```

Roda depois do `conferir.py` aprovado. Ele assiste, toca em "Aprovar" ou em "Quero ajustar" e escreve o ajuste. A versão da página é leve; o arquivo final vai junto no chat, com o caminho completo. Aprovar o vídeo não autoriza programar: a publicação continua com a confirmação própria.
