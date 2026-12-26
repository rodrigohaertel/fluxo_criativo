# Formato do tema.json

Mora em `meus-produtos/linha-editorial/entregas/temas/T## - TituloCurto/tema.json`. O `tema.py` lê este arquivo para montar a página e grava nele as decisões.

```json
{
  "codigo": "T01",
  "nome": "45 anos (jornada do Rodrigo)",
  "subtitulo": "Lançado em 07/12/2026 com o R047. Texto-mãe: Rodrigo Haertel, 20 anos empreendendo.",
  "lancamento": "2026-12-07",
  "texto_mae": "Rodrigo Haertel, 20 anos empreendendo.md",
  "cota": {"reel": {"minimo": 2}, "longo": {"minimo": 1}, "carrossel": {"minimo": 4}},
  "notas_secao": {"reel_ia": "Por que falta e onde ele entraria"},
  "pendencias": ["Ler o R047 no 3º dia (10/12) e no 7º dia (14/12)."],
  "pecas": [
    {
      "id": "R047",
      "formato": "reel",
      "situacao": "publicado",
      "codigo": "R047",
      "titulo": "Hoje faço 45 anos",
      "mandala": "História",
      "objetivo": "Descoberta",
      "data": "2026-12-07",
      "hora": "15:00",
      "fabrica": "ORG 014",
      "imagens": ["meus-produtos/.../CAPA_R047_Faco45Anos.png"],
      "story": "caminho da imagem do story",
      "story_codigo": "ST004",
      "legenda": "parágrafos separados por linha em branco",
      "hipotese": "Até R$ 0,77 por seguidor"
    },
    {
      "id": "op1",
      "formato": "anuncio",
      "situacao": "opcao",
      "titulo": "Levei 18 meses porque aprendi sozinho",
      "ideia": "Resumo da ideia em duas ou três linhas",
      "esqueleto": [["Cena", "..."], ["Virada", "..."], ["Número", "..."], ["Decisão", "..."], ["Pedido do fim", "..."]],
      "fonte": "Texto-mãe, ângulo 12",
      "hipotese": "...",
      "decisao": "",
      "comentario": ""
    }
  ]
}
```

- `formato`: `reel`, `longo` (vídeo longo de quarta, desde 24/12/2026), `reel_ia`, `carrossel`, `estatico` ou `anuncio`. O story vai dentro do post (`story` e `story_codigo`), porque ele nunca é escolhido à parte.
- `situacao`: `publicado`, `programado` ou `aprovado` (já decididas, só aceitam comentário), `opcao` (aberta, com os três botões) ou `banco` (ângulo guardado, aparece no fim).
- `id`: o código, nas peças que já têm; `op1`, `op2`... nas opções. O id da opção nunca muda, mesmo depois que ela ganha código, porque é ele que liga a decisão colada à peça.
- `decisao`: vazio, `aprovado`, `comentarios` ou `descartado`. Quem grava é o `tema.py aplicar`. Opção aprovada recebe também `codigo` (e `situacao` muda para `aprovado` quando a pasta e o estado da /peca forem criados).
- Caminhos de imagem podem ser relativos à raiz do projeto ou absolutos. O script faz miniaturas JPG em `img/` dentro da pasta do tema.
- `cota`: tema com `lancamento` a partir de 11/01/2027 já nasce com 2 Reels, 1 vídeo longo e 4 carrosséis. Nos temas anteriores, `cota` só precisa dos formatos que fogem do padrão (2 Reels, sendo 1 gravado e 1 de IA, entre 4 roteiros; 2 carrosséis entre 4; 3 estáticos entre 5; 4 anúncios para gravar 2).


## Campos das opções em vídeo (08/12/2026)

- `locucao`: lista de pares `["papel do trecho", "texto falado"]`. A página mostra a locução aberta, com a contagem de palavras e a duração estimada (2,2 palavras por segundo no ritmo do Rodrigo, 3,2 na voz de IA).
- `cenas` (Reel curto de IA): lista de objetos `{"imagem": caminho ou null, "descricao": "o que a imagem mostra ou o que gerar", "tela": "texto grande da cena", "voz": "o que a voz fala na cena"}`. Sem imagem, o quadro sai tracejado com "Imagem a gerar" e a descrição.
- `codigo_antigo`: código anterior do tema, quando ele foi renumerado (T01 era T047). A página lê as marcas guardadas com o código antigo.
