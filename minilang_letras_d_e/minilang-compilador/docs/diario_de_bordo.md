# Diário de bordo

## Letra (a) — Definição formal da linguagem

- **Responsável pelo desenvolvimento:** Tágore Campos Paraizo.
- **Atividades realizadas:** definição do alfabeto, dos tokens, da gramática EBNF, da precedência e da associatividade. Criação dos cinco programas de exemplo e dos arquivos de programas válidos e inválidos.
- **Uso de IA:** o GitHub Copilot auxiliou na organização inicial da documentação e na revisão da estrutura formal dos exemplos.
- **Revisão humana:** Tágore Campos Paraizo verificou as produções da gramática, a separação entre erros léxicos, sintáticos e semânticos e as justificativas dos exemplos.
- **Decisões:** foram adotadas letras e dígitos ASCII, palavras reservadas fixas e operadores compostos com leitura maximal.
- **Evidência:** `docs/gramatica.md`, `exemplos/programa_valido.ml` e `exemplos/programa_invalido.ml`.

## Letra (b) — Análise léxica

- **Responsável pelo desenvolvimento:** Tágore Campos Paraizo.
- **Atividades realizadas:** implementação do lexer em `src/lexer.py`, incluindo palavras reservadas, identificadores, inteiros, operadores e comentários de linha.
- **Uso de IA:** o GitHub Copilot sugeriu a estrutura inicial do lexer, a tabela de tokens e exemplos de testes válidos e inválidos.
- **Revisão humana:** Tágore Campos Paraizo corrigiu o reconhecimento de números mal formados como `1x`, operadores compostos e caracteres fora do alfabeto. Os casos foram comparados com as expressões regulares e com a tabela de transições.
- **Testes realizados:** testes válidos e inválidos em `tests/validos/test_lexer_valido.py` e `tests/invalidos/test_lexer_invalido.py`.
- **Decisão de qualidade:** erros léxicos devem ser identificados antes da análise sintática e informar linha e coluna.
- **Evidência:** implementação do lexer, testes léxicos e justificativa formal na seção de análise léxica do relatório.

## Letra (c) — Análise sintática

- **Responsável pelo desenvolvimento:** Tágore Campos Paraizo.
- **Atividades realizadas:** implementação do parser descendente recursivo em `src/parser.py` e dos nós estruturais utilizados pelo parser em `src/ast_nodes.py`.
- **Uso de IA:** o GitHub Copilot sugeriu a separação das funções por níveis de precedência, estruturas iniciais da AST e casos de testes.
- **Revisão humana:** Tágore Campos Paraizo revisou associatividade, precedência, parênteses, fechamento de blocos e exigência das três cláusulas do `for`. A implementação foi comparada com as produções da EBNF.
- **Testes realizados:** testes válidos e inválidos em `tests/validos/test_parser_valido.py` e `tests/invalidos/test_parser_invalido.py`, incluindo precedência, associatividade, `while`, `for` e laços mal formados.
- **Decisão de qualidade:** a análise sintática informa erro com linha e coluna e rejeita entradas antes da execução.
- **Evidência:** parser, nós da AST, testes do parser e documentação da técnica descendente recursiva no relatório.

## Letra (d) — Árvore Sintática Abstrata

- **Responsável pelo desenvolvimento:** Rafael Passos Sampaio.
- **Atividades realizadas:** definição formal dos nós da AST em `src/ast_nodes.py` (expressões e comandos, incluindo `While` e `For` com campos nomeados), função `format_ast` para gerar o diagrama textual e testes em `tests/validos/test_ast.py`.
- **Uso de IA:** o Claude (Anthropic, modelo Claude Opus 5.5) sugeriu a organização dos nós, a função de impressão da árvore, os testes e o rascunho da justificativa árvore concreta × AST.
- **Revisão humana:** verificar que cada nó corresponde a uma produção da EBNF e que `initialization` e `update` do `for` não aceitam `None`. Problema encontrado: com a igualdade padrão da `dataclass`, `Literal(1) == Literal(True)` era verdadeiro, porque `1 == True` em Python. A igualdade de `Literal` foi redefinida para comparar também o tipo.
- **Testes realizados:** AST de `1 + 2 * 3`, `(1 + 2) * 3`, associatividade, parênteses redundantes, `while`, `if`/`else` e `for` com as três cláusulas.
- **Evidência:** `src/ast_nodes.py`, `tests/validos/test_ast.py` e a seção (d) do relatório.

## Letra (e) — Interpretador e tabela de símbolos

- **Responsável pelo desenvolvimento:** Rafael Passos Sampaio.
- **Atividades realizadas:** implementação do interpretador sobre a AST e da tabela de símbolos (`SymbolTable`: `insert`, `lookup`, `contains`) em `src/interpreter.py`, semântica operacional no relatório, limite de iterações para laços e correção do `src/__main__.py`, que definia `main()` mas não a chamava.
- **Uso de IA:** o Claude (Anthropic, modelo Claude Opus 5.5) gerou a primeira versão do interpretador, as regras de semântica operacional e os testes válidos e inválidos.
- **Revisão humana:** pontos verificados: (1) `bool` é subclasse de `int` em Python, então `isinstance(True, int)` é verdadeiro e `1 + true` seria aceito se o teste de tipo não verificasse `bool` primeiro; (2) `//` do Python arredonda para baixo (`-7 // 2 == -4`), enquanto a MiniLang adota truncamento em direção a zero; (3) a condição de `if`/`while`/`for` precisa ser `bool`, e não "truthy"; (4) a ordem do `for`: inicialização uma vez, teste, corpo, atualização.
- **Testes realizados:** `tests/validos/test_interpreter_valido.py` e `tests/invalidos/test_interpreter_invalido.py`, incluindo laço que não executa, que executa uma vez e N vezes, condição não booleana, variável de controle não definida, divisão por zero e laço infinito com limite.
- **Evidência:** `src/interpreter.py`, testes do interpretador e a seção (e) do relatório.

## Registro geral de validação

- As letras (a), (b) e (c) foram desenvolvidas por Tágore Campos Paraizo.
- Os artefatos dessas etapas foram revisados e testados por Tágore Campos Paraizo antes de serem considerados concluídos.
- O GitHub Copilot foi usado como ferramenta de apoio à formatação, organização, verificação e correção de código e documentação.
- O uso da IA não substituiu a autoria intelectual do responsável nem a participação técnica dos demais integrantes nas etapas futuras.
- As letras (d) e (e) foram desenvolvidas por Rafael Passos Sampaio, com apoio do Claude (Claude Opus 5.5).
- As letras (f) a (h) ainda não foram concluídas e deverão ser registradas em novas atualizações do diário.
