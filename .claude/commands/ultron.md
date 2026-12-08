---
name: workshop-marketing:ultron
description: Ultron, o estrategista que liga os números do Jarvis ao que os anúncios já ensinaram e às skills do Severino. Lê a leitura diária, as réguas e os combinados, cruza com o caderno de aprendizados e devolve a direção (o que está no ar, o que cansou, o que falta testar, qual a próxima peça). Só lê, não mexe na conta. Ex.: /ultron, /ultron leitura.
categoria: Estratégia
allowed-tools: Read, Write, Edit, Glob, Grep, Skill, ToolSearch
---

# /ultron

Acionar a skill `ultron` e seguir do Passo 0.

O argumento diz o modo. Sem argumento, ou com `leitura`, roda a Leitura: Jarvis mais caderno, direção em oito blocos e o próximo comando. Os modos `próxima peça`, `veredito A##` e `fluxo` ainda estão em construção: a skill avisa e oferece a Leitura.

O Ultron só consulta o Jarvis e nunca altera a conta de anúncios. Quando a direção pedir uma ação, ele indica a skill que executa.
