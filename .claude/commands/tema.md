---
name: workshop-marketing:tema
description: Abre e fecha um tema da Linha Editorial num HTML de aprovação (Aprovado, Comentários ou Descartado em cada peça), com o placar contra a cota do tema e o que falta. Só as aprovadas ganham código; a produção segue pela /peca. Ex.: /tema, /tema T01, /tema de quinta.
categoria: Conteúdo e Criativos
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Skill, SendUserFile
---

# /tema

Acionar a skill `tema` e seguir do Passo 0 (qual tema) até a página de aprovação.

O argumento diz o tema (código T##, código do Reel que abre o tema, data ou nome). Sem argumento, a skill olha o calendário de dois temas por semana e pergunta qual abrir.

Se o Rodrigo colar um texto que começa com "Decisões do tema T##", ir direto ao Passo 5 (aplicar as decisões): código só nas aprovadas, numeração na Fábrica Matriarca, calendário e passagem para a /peca.
