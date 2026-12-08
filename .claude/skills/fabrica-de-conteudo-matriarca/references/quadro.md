# O quadro da Fábrica: como ele funciona e o que a skill atualiza

Leia este arquivo na criação da Fábrica e sempre que for atualizar o `Quadro.html`.

## Como ele conversa com as pastas

O `Quadro.html` é um arquivo fixo. Na criação, copie `quadro.html` da pasta desta skill para a raiz da Fábrica com o nome `Quadro.html`. Nunca reescreva o HTML dele, porque é ele que faz a ligação com as pastas.

- **No Chrome ou no Edge**, a pessoa clica em "Conectar à minha Fábrica" e escolhe a pasta da Fábrica uma vez. A partir daí o quadro lê as pastas ao vivo: o que a skill gravar aparece quando ela volta para a aba ou clica em Atualizar.
- **Arrastar um card** para outra coluna move a pasta do post no computador, com tudo o que tiver dentro (imagens, vídeos). Soltar em Publicados anota a data no `post.md`. O quadro só tira a pasta do lugar antigo depois de conferir que a cópia chegou inteira.
- **No Safari, no Firefox ou antes de conectar**, o quadro mostra a última foto que a skill gravou dentro dele, sem arrastar.

Como a pessoa pode mover cards pelo quadro, as pastas são sempre a verdade. Antes de qualquer ação, leia as pastas, nunca a memória da conversa.

## O que a skill atualiza

Depois de qualquer mudança (ideia guardada, texto-mãe aprovado, post criado, post movido, resultado anotado), rode o atualizador que vem com a skill, passando o caminho da Fábrica:

```bash
python3 "<pasta desta skill>/scripts/atualizar_quadro.py" "<caminho da Fábrica>"
```

No Windows, se `python3` não existir, use `py -3` no lugar. Ele lê as pastas do mesmo jeito que o quadro conectado e troca **só o conteúdo do bloco** `<script id="dados" type="application/json">...</script>` do `Quadro.html`, que é a foto para quem não está conectado. Se o Python não estiver instalado, troque o bloco à mão seguindo o formato abaixo.

```json
{
  "atualizado": "DD/MM/AAAA",
  "posts": [
    {
      "pasta": "ORG 001 · Medo de começar a investir · Reels · Mito",
      "coluna": "A fazer",
      "numero": "ORG 001",
      "tipo": "org",
      "formato": "Reels",
      "gancho": "Ninguém começa a investir com muito dinheiro.",
      "familia": "Sem texto-mãe",
      "angulo": "Mito",
      "objetivo": "Relacionamento",
      "referencia": "ideia \"Medo de começar a investir\"",
      "secoes": { "Roteiro": "...", "Legenda": "..." }
    }
  ],
  "ideias": ["Quanto preciso para começar"]
}
```

- `pasta` é o nome exato da pasta do post.
- `coluna` é `A fazer`, `Prontos` ou `Publicados`, conforme a pasta onde o post está.
- `tipo` é `org` ou `ads`. No `org`, `secoes` traz Roteiro e Legenda. No `ads`, traz Roteiro, Texto principal, Título e Descrição.
- `gancho` é o título do `post.md` sem o número.
- `familia` é o título do texto-mãe, ou `Sem texto-mãe` para post direto.
- `angulo` é o tipo da Mandala, sem o "(tipo da Mandala)".
- `ideias` são os arquivos de `1. Matéria-prima/` fora de `Usadas/`, sem a extensão.
- O JSON precisa ser válido: escape aspas e quebras de linha. Troque `</` por `<\/` dentro dos textos para não quebrar a página.
