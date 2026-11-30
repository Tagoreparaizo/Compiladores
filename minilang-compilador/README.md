# MiniLang — Questão 01, letras (a) a (g)

Este projeto contém:

- a definição formal da linguagem MiniLang, incluindo alfabeto, tokens, gramática EBNF, precedência e associatividade;
- cinco programas de exemplo com justificativas;
- um programa válido e um programa inválido contendo um laço mal formado;
- a implementação do lexer em `src/lexer.py`;
- testes válidos e inválidos da análise léxica;
- a implementação do parser descendente recursivo em `src/parser.py`;
- testes válidos e inválidos da análise sintática;
- a definição formal dos nós da AST em `src/ast_nodes.py`, com `format_ast` para imprimir a árvore;
- o interpretador e a tabela de símbolos em `src/interpreter.py`;
- testes da AST e testes válidos e inválidos do interpretador;
- o catálogo de erros léxicos, sintáticos e semânticos, com um arquivo de teste por categoria (`tests/invalidos/test_erros_*.py`);
- os testes de laços `while` e `for` e de laço infinito com limite de iterações (`tests/validos/test_lacos.py` e `tests/invalidos/test_laco_infinito.py`);
- o relatório com a resposta à pergunta de pesquisa e a fundamentação teórica (`docs/relatorio.md`);
- o diário de bordo (`docs/diario_de_bordo.md`) e a declaração de uso de IA (`declaração_IA.md`).

## Executar um programa

```powershell
python -m src exemplos/programa_valido.ml
python -m src exemplos/programa_invalido.ml
```

Erros léxicos, sintáticos e semânticos são exibidos como `Erro: ...` e o processo termina com código 1.

## Executar os testes

```powershell
python -m pytest
```

Para executar somente os testes do lexer:

```powershell
python -m pytest tests/validos/test_lexer_valido.py tests/invalidos/test_lexer_invalido.py -v
```

Para executar somente os testes da AST e do interpretador:

```powershell
python -m pytest tests/validos/test_ast.py tests/validos/test_interpreter_valido.py tests/invalidos/test_interpreter_invalido.py -v
```

Para executar somente os testes do catálogo de erros e dos laços:

```powershell
python -m pytest tests/invalidos/test_erros_lexicos.py tests/invalidos/test_erros_sintaticos.py tests/invalidos/test_erros_semanticos.py tests/validos/test_lacos.py tests/invalidos/test_laco_infinito.py -v
```

Para executar somente os testes do parser:

```powershell
python -m pytest tests/validos/test_parser_valido.py tests/invalidos/test_parser_invalido.py -v
```

Consulte `docs/gramatica.md` para a gramática, a tabela de tokens e a tabela de transições do autômata. Consulte `docs/relatorio.md` para as justificativas das letras (a) a (g). Os arquivos de exemplo estão em `exemplos/`.

## Integrantes

- Tágore Campos Paraizo
- Rafael Passos Sampaio
- Gabriel Moura Feitosa de Melo

## Ferramentas de IA utilizadas

GitHub Copilot e Claude (Anthropic). Os modelos, as etapas e as finalidades estão detalhados em `declaração_IA.md`.

## Índices por etapa

- [Letras (d) e (e)](minilang_letras_d_e/README.md)
- [Letras (f) e (g)](minilang_letras_f_g/README.md)
