"""Catálogo de erros léxicos (letra f).

Resultado esperado: Lexer(...).tokenize() lança LexerError com a mensagem
indicada, que inclui linha e coluna. Nenhum token é entregue ao parser.
"""

import pytest

from src.lexer import Lexer, LexerError


@pytest.mark.parametrize(
    "source, message",
    [
        ("x = 5 @ 2;", "Caractere inesperado '@' na linha 1, coluna 7"),
        ("y = 1x;", "Número mal formado '1x' na linha 1, coluna 5"),
        ("z = 12abc;", "Número mal formado '12abc'"),
        ("/* aberto", "Comentário de bloco não fechado ou não permitido na linha 1, coluna 1"),
        ("ç = 1;", "Caractere inesperado 'ç'"),
    ],
)
def test_erro_lexico(source, message):
    with pytest.raises(LexerError, match=message):
        Lexer(source).tokenize()
