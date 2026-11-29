# MiniLang — Questão 01, letras (a) a (e)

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
- testes da AST e testes válidos e inválidos do interpretador.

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

Para executar somente os testes do parser:

```powershell
python -m pytest tests/validos/test_parser_valido.py tests/invalidos/test_parser_invalido.py -v
```

Consulte `docs/gramatica.md` para a gramática, a tabela de tokens e a tabela de transições do autômata. Consulte `docs/relatorio.md` para as justificativas das letras (a) a (e). Os arquivos de exemplo estão em `exemplos/`.
