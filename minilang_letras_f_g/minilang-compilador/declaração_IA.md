# Declaração de uso de inteligência artificial

Foram utilizadas as ferramentas GitHub Copilot e Claude (Anthropic, modelo Claude Opus 5.5) como copilotos de desenvolvimento ao longo da construção do projeto MiniLang.

- **Claude (Claude Opus 5.5):** usado nas letras (d) e (e) para gerar a primeira versão dos nós da AST, do interpretador e da tabela de símbolos, dos testes da AST e do interpretador e do rascunho das seções (d) e (e) do relatório (justificativa da AST, semântica operacional e justificativa formal do interpretador).

- **Claude (Claude Sonnet 5.5):** usado nas letras (f) e (g) para gerar a primeira versão do catálogo de erros e da justificativa da estratégia de diagnóstico, dos testes de erros por categoria, dos testes de laços `while` e `for`, do teste de laço infinito com limite de iterações e do rascunho das seções (f) e (g) do relatório.

- **Etapas em que foi utilizada:** Revisão da gramática formal, verificação e correção do lexer, parser, nós da AST e interpretador, criação e revisão de testes, organização da estrutura do repositório e formatação e organização de artefatos textuais da documentação.
- **Finalidade específica:** auxiliou na formatação dos arquivos de texto e do relatório, na geração de sugestões iniciais de código de testes, na verificação de erros e inconsistências, na correção de implementações e na revisão de mensagens, exemplos e justificativas técnicas.
- **Revisão humana:** todos os artefatos gerados ou sugeridos foram analisados, testados, adaptados e corrigidos pela equipe antes de serem considerados parte do projeto. Trechos de código, decisões de implementação e partes da documentação foram comparados com a gramática formal e com os requisitos da disciplina.
- **Correções realizadas pela equipe:** a equipe verificou a precedência dos operadores, a associação à esquerda e à direita, o reconhecimento dos laços `while` e `for`, a exigência das três cláusulas do `for`, a classificação dos erros e o funcionamento dos testes.

O GitHub Copilot e o Claude atuaram como ferramentas de apoio e não substituíram a autoria intelectual da equipe. Os integrantes participaram da análise das soluções, da compreensão dos conceitos de compiladores, da revisão técnica e da validação dos resultados. Os usos da ferramenta, seus acertos e correções humanas serão registrados no diário de bordo e analisados no relatório final.
