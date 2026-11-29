"""Testes da AST (letra d).

Verificam que o parser constrói exatamente os nós esperados e que a forma da
árvore codifica precedência, associatividade e as três cláusulas do for.
"""

import dataclasses

import pytest

from src.ast_nodes import (
    Assignment,
    Binary,
    Block,
    For,
    If,
    Literal,
    Print,
    Program,
    Unary,
    Variable,
    While,
    format_ast,
)
from src.parser import Parser


def expr(source: str):
    """Devolve a expressão do comando ``_ = <source>;``."""
    return Parser(f"_ = {source};").parse().statements[0].expression


# -- construção manual dos nós ----------------------------------------------


def test_nos_sao_imutaveis():
    node = Literal(1)
    with pytest.raises(dataclasses.FrozenInstanceError):
        node.value = 2  # type: ignore[misc]


def test_literal_distingue_int_de_bool():
    # Em Python 1 == True; na MiniLang são tipos diferentes.
    assert Literal(1) != Literal(True)
    assert Literal(0) != Literal(False)
    assert Literal(True) == Literal(True)


def test_campos_do_for():
    campos = [f.name for f in dataclasses.fields(For)]
    assert campos == ["initialization", "condition", "update", "body"]


def test_campos_do_while():
    campos = [f.name for f in dataclasses.fields(While)]
    assert campos == ["condition", "body"]


# -- AST de 1 + 2 * 3 e (1 + 2) * 3 -------------------------------------------


def test_ast_1_mais_2_vezes_3():
    assert expr("1 + 2 * 3") == Binary(
        Literal(1), "+", Binary(Literal(2), "*", Literal(3))
    )


def test_ast_parenteses_sem_no_proprio():
    # Os parênteses mudam a forma, mas não geram nó na AST.
    assert expr("(1 + 2) * 3") == Binary(
        Binary(Literal(1), "+", Literal(2)), "*", Literal(3)
    )
    assert expr("((((7))))") == Literal(7)


def test_ast_associatividade_esquerda():
    assert expr("10 - 4 - 3") == Binary(
        Binary(Literal(10), "-", Literal(4)), "-", Literal(3)
    )


def test_ast_unario_aninhado():
    assert expr("- -x") == Unary("-", Unary("-", Variable("x")))


def test_ast_comparacao_tem_menor_precedencia():
    assert expr("a + 1 < b * 2") == Binary(
        Binary(Variable("a"), "+", Literal(1)),
        "<",
        Binary(Variable("b"), "*", Literal(2)),
    )


# -- AST de comandos e laços -------------------------------------------------


def test_ast_for_com_tres_clausulas():
    program = Parser("for (i = 0; i < 10; i = i + 1) { print(i); }").parse()
    assert program == Program(
        [
            For(
                initialization=Assignment("i", Literal(0)),
                condition=Binary(Variable("i"), "<", Literal(10)),
                update=Assignment("i", Binary(Variable("i"), "+", Literal(1))),
                body=Block([Print(Variable("i"))]),
            )
        ]
    )
    loop = program.statements[0]
    assert isinstance(loop.initialization, Assignment)
    assert isinstance(loop.update, Assignment)


def test_ast_while():
    program = Parser("while (x > 0) { x = x - 1; }").parse()
    assert program.statements == [
        While(
            Binary(Variable("x"), ">", Literal(0)),
            Block([Assignment("x", Binary(Variable("x"), "-", Literal(1)))]),
        )
    ]


def test_ast_if_else():
    program = Parser("if (true) { print(1); } else { print(0); }").parse()
    assert program.statements == [
        If(Literal(True), Block([Print(Literal(1))]), Block([Print(Literal(0))]))
    ]


def test_ast_if_sem_else():
    program = Parser("if (false) print(1);").parse()
    assert program.statements == [If(Literal(False), Print(Literal(1)), None)]


# -- representação textual (diagrama) ---------------------------------------


def test_format_ast_expressao():
    assert format_ast(expr("1 + 2 * 3")) == (
        "Binary(+)\n"
        "├── Literal(1)\n"
        "└── Binary(*)\n"
        "    ├── Literal(2)\n"
        "    └── Literal(3)"
    )


def test_format_ast_for_rotula_clausulas():
    text = format_ast(Parser("for (i = 0; i < 3; i = i + 1) { print(i); }").parse())
    assert "├── inicialização: Assignment(i)" in text
    assert "├── condição: Binary(<)" in text
    assert "├── atualização: Assignment(i)" in text
    assert "└── corpo: Block" in text
