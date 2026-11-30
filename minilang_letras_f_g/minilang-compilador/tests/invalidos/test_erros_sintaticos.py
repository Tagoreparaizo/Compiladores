"""Catálogo de erros sintáticos, incluindo laços mal formados (letra f).

Resultado esperado: Parser(...).parse() lança ParserError com a mensagem
"Erro sintático esperado X, encontrado Y na linha L, coluna C". O programa
nunca chega ao interpretador.
"""

import pytest

from src.parser import Parser, ParserError


@pytest.mark.parametrize(
    "source, message",
    [
        ("x = (1 + ;", "encontrado ';' na linha 1, coluna 10"),
        ("x = 10", "'; após atribuição, encontrado fim da entrada"),
        ("print 1;", "esperado '\\(', encontrado '1'"),
        ("while (true) { print(1);", "esperado '}', encontrado fim da entrada"),
        ("while true { }", "esperado '\\(', encontrado 'true'"),
    ],
)
def test_erro_sintatico_geral(source, message):
    with pytest.raises(ParserError, match=message):
        Parser(source).parse()


@pytest.mark.parametrize(
    "source, message",
    [
        (
            "for (i = 0; i < 10) { print(i); }",
            "'; entre condição e atualização do for', encontrado '\\)'",
        ),
        (
            "for (i = 0; i < 10; i = i + 1 { }",
            "'\\)' após as três cláusulas do for, encontrado '\\{'",
        ),
        ("for (i = 0; i < 10;) { }", "esperado IDENT na atribuição, encontrado '\\)'"),
    ],
)
def test_erro_sintatico_em_laco_for(source, message):
    with pytest.raises(ParserError, match=message):
        Parser(source).parse()
