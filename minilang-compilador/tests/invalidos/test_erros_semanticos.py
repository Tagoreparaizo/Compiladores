"""Catálogo de erros semânticos, incluindo erros em laços (letra f).

Resultado esperado: cada programa é sintaticamente válido (o parser o aceita),
mas run(...) lança a subclasse de SemanticError indicada e nenhuma saída é
devolvida.
"""

import pytest

from src.interpreter import (
    DivisionByZeroError,
    TypeMismatchError,
    UndefinedVariableError,
    run,
)
from src.parser import Parser


@pytest.mark.parametrize(
    "source, error, message",
    [
        ("print(z);", UndefinedVariableError, "variável 'z' não definida"),
        ("x = 5 / 0;", DivisionByZeroError, "divisão por zero"),
        ("x = 1 + true;", TypeMismatchError, "esperado int, encontrado bool"),
        ("print(1 == true);", TypeMismatchError, "int == bool"),
        ("x = true; y = -x;", TypeMismatchError, "operador unário '-'"),
        ("if (5) { print(1); }", TypeMismatchError, "condição do if deve ser bool"),
        ("while (1) { }", TypeMismatchError, "condição do while deve ser bool"),
        (
            "for (i = 0; k < 3; i = i + 1) { }",
            UndefinedVariableError,
            "variável 'k' não definida",
        ),
    ],
)
def test_erro_semantico(source, error, message):
    Parser(source).parse()  # sintaticamente válido
    with pytest.raises(error, match=message):
        run(source)


def test_erro_no_meio_do_laco_descarta_a_saida_parcial():
    # Imprime 2, 1, 0 e então divide 4 por 0: nenhuma saída é devolvida.
    with pytest.raises(DivisionByZeroError):
        run("x = 2; while (x >= 0) { print(x); y = 4 / x; x = x - 1; }")
