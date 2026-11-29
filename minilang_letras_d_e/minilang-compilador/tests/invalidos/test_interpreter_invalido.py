"""Rejeição de programas semanticamente inválidos (letra e).

Resultado esperado: todos os programas abaixo são sintaticamente corretos
(o parser os aceita), mas o interpretador lança SemanticError (ou uma
subclasse) e nenhuma saída é devolvida.
"""

import pytest

from src.interpreter import (
    DivisionByZeroError,
    IterationLimitError,
    SemanticError,
    SymbolTable,
    TypeMismatchError,
    UndefinedVariableError,
    run,
)
from src.parser import Parser


def test_parser_aceita_mas_interpretador_rejeita():
    Parser("while (1) { }").parse()  # sintaticamente válido
    with pytest.raises(SemanticError):
        run("while (1) { }")


# -- tabela de símbolos -------------------------------------------------------


def test_busca_de_simbolo_inexistente():
    with pytest.raises(UndefinedVariableError, match="'z' não definida"):
        SymbolTable().lookup("z")


# -- variável não definida ----------------------------------------------------


def test_variavel_nao_definida_em_expressao():
    with pytest.raises(UndefinedVariableError, match="'y' não definida"):
        run("x = y + 1;")


def test_variavel_nao_definida_no_print():
    with pytest.raises(UndefinedVariableError):
        run("print(z);")


def test_while_com_variavel_de_controle_nao_definida():
    with pytest.raises(UndefinedVariableError, match="'k' não definida"):
        run("while (k < 10) { k = k + 1; }")


def test_for_condicao_usa_variavel_nao_definida():
    with pytest.raises(UndefinedVariableError, match="'j' não definida"):
        run("for (i = 0; j < 10; i = i + 1) { print(i); }")


def test_for_inicializacao_usa_variavel_nao_definida():
    with pytest.raises(UndefinedVariableError, match="'n' não definida"):
        run("for (i = n; i < 10; i = i + 1) { }")


def test_for_atualizacao_usa_variavel_nao_definida():
    with pytest.raises(UndefinedVariableError, match="'passo' não definida"):
        run("for (i = 0; i < 10; i = i + passo) { }")


# -- condição não booleana em laço / if ------------------------------------


def test_while_condicao_inteira():
    with pytest.raises(TypeMismatchError, match="condição do while deve ser bool"):
        run("x = 5; while (x) { x = x - 1; }")


def test_for_condicao_inteira():
    with pytest.raises(TypeMismatchError, match="condição do for deve ser bool"):
        run("for (i = 0; i + 1; i = i + 1) { }")


def test_if_condicao_inteira():
    with pytest.raises(TypeMismatchError, match="condição do if deve ser bool"):
        run("if (1) { print(1); }")


# -- tipo incompatível em operadores ----------------------------------------


@pytest.mark.parametrize(
    "source",
    [
        "x = 1 + true;",
        "x = false * 2;",
        "x = true < false;",
        "x = -true;",
        "x = 1 == true;",
        "b = true; x = b - 1;",
    ],
)
def test_tipo_incompativel(source):
    with pytest.raises(TypeMismatchError, match="tipo incompatível"):
        run(source)


# -- divisão por zero ---------------------------------------------------------


def test_divisao_por_zero_literal():
    with pytest.raises(DivisionByZeroError, match="divisão por zero"):
        run("x = 10 / 0;")


def test_divisao_por_zero_calculada():
    with pytest.raises(DivisionByZeroError):
        run("a = 3; b = a - 3; print(a / b);")


# -- programa inválido é rejeitado por inteiro -------------------------------


def test_erro_apos_prints_rejeita_programa_inteiro():
    # Mesmo havendo print antes do erro, run não devolve saída parcial.
    with pytest.raises(UndefinedVariableError):
        run("print(1); print(2); print(nao_existe);")


# -- laço infinito com limite de iterações ----------------------------------


def test_while_infinito_interrompido_pelo_limite():
    with pytest.raises(IterationLimitError, match="limite de 1000 iterações"):
        run("x = 0; while (true) { x = x + 1; }", max_iterations=1000)


def test_for_infinito_interrompido_pelo_limite():
    with pytest.raises(IterationLimitError):
        run("for (i = 0; i >= 0; i = i + 1) { }", max_iterations=500)
