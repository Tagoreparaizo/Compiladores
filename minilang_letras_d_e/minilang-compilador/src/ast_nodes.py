"""Nós da Árvore Sintática Abstrata (AST) da MiniLang.

A AST é dividida em duas categorias sintáticas, espelhando a gramática EBNF:

    Expressão  ::= Literal | Variable | Unary | Binary
    Comando    ::= Assignment | Print | Block | If | While | For
    Programa   ::= Program(Comando*)

Cada classe guarda apenas a informação necessária à execução. Tokens
puramente sintáticos (parênteses, ';', '{', '}', palavras-chave) não aparecem
na AST: eles já cumpriram seu papel durante a análise sintática, ao
determinar a forma da árvore.

Todos os nós são imutáveis (frozen) para que nenhuma fase posterior altere
acidentalmente a estrutura produzida pelo parser.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Union


# ---------------------------------------------------------------------------
# Expressões
# ---------------------------------------------------------------------------


@dataclass(frozen=True, eq=False)
class Literal:
    """Constante inteira ou booleana: 42, true, false.

    A igualdade é redefinida porque, em Python, ``1 == True`` e
    ``0 == False``. Sem isso, ``Literal(1) == Literal(True)`` seria verdadeiro,
    o que confundiria os testes da AST: na MiniLang, inteiro e booleano são
    tipos distintos.
    """

    value: int | bool

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Literal):
            return NotImplemented
        return type(self.value) is type(other.value) and self.value == other.value

    def __hash__(self) -> int:
        return hash((type(self.value), self.value))


@dataclass(frozen=True)
class Variable:
    """Uso (leitura) de uma variável: x."""

    name: str


@dataclass(frozen=True)
class Unary:
    """Operação unária: -x, +x. ``operator`` ∈ {'+', '-'}."""

    operator: str
    operand: Expression


@dataclass(frozen=True)
class Binary:
    """Operação binária. ``operator`` ∈ {+, -, *, /, <, >, <=, >=, ==, !=}.

    A precedência e a associatividade não são campos: estão codificadas na
    própria forma da árvore (quem é filho de quem).
    """

    left: Expression
    operator: str
    right: Expression


Expression = Union[Literal, Variable, Unary, Binary]


# ---------------------------------------------------------------------------
# Comandos
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Assignment:
    """Atribuição: nome = expressão. Também usada nas cláusulas do for."""

    name: str
    expression: Expression


@dataclass(frozen=True)
class Print:
    """Impressão: print(expressão);"""

    expression: Expression


@dataclass(frozen=True)
class Block:
    """Bloco { comandos }. Não cria escopo novo (escopo aninhado está fora
    do escopo da MiniLang); serve apenas para agrupar comandos."""

    statements: list[Statement] = field(default_factory=list)


@dataclass(frozen=True)
class If:
    """Condicional: if (condition) then_branch [else else_branch]."""

    condition: Expression
    then_branch: Statement
    else_branch: Statement | None = None


@dataclass(frozen=True)
class While:
    """Laço while (condition) body."""

    condition: Expression
    body: Statement


@dataclass(frozen=True)
class For:
    """Laço for (initialization; condition; update) body.

    As três cláusulas são obrigatórias (não há ``None`` aqui), refletindo a
    regra da MiniLang de que o for não admite cláusulas vazias.
    """

    initialization: Assignment
    condition: Expression
    update: Assignment
    body: Statement


@dataclass(frozen=True)
class Program:
    """Raiz da AST: sequência de comandos de nível superior."""

    statements: list[Statement] = field(default_factory=list)


Statement = Union[Assignment, Print, Block, If, While, For]
Node = Union[Expression, Statement, Program]


# ---------------------------------------------------------------------------
# Impressão da AST em forma de árvore (usada no relatório e nos testes)
# ---------------------------------------------------------------------------


def _label(node: Node) -> str:
    if isinstance(node, Literal):
        if isinstance(node.value, bool):
            return f"Literal({'true' if node.value else 'false'})"
        return f"Literal({node.value})"
    if isinstance(node, Variable):
        return f"Variable({node.name})"
    if isinstance(node, Unary):
        return f"Unary({node.operator})"
    if isinstance(node, Binary):
        return f"Binary({node.operator})"
    if isinstance(node, Assignment):
        return f"Assignment({node.name})"
    return type(node).__name__


def _children(node: Node) -> list[tuple[str | None, Node]]:
    """Retorna os filhos de um nó, cada um com o nome do campo (rótulo)."""
    if isinstance(node, (Literal, Variable)):
        return []
    if isinstance(node, Unary):
        return [(None, node.operand)]
    if isinstance(node, Binary):
        return [(None, node.left), (None, node.right)]
    if isinstance(node, Assignment):
        return [(None, node.expression)]
    if isinstance(node, Print):
        return [(None, node.expression)]
    if isinstance(node, (Block, Program)):
        return [(None, child) for child in node.statements]
    if isinstance(node, If):
        children: list[tuple[str | None, Node]] = [
            ("condição", node.condition),
            ("então", node.then_branch),
        ]
        if node.else_branch is not None:
            children.append(("senão", node.else_branch))
        return children
    if isinstance(node, While):
        return [("condição", node.condition), ("corpo", node.body)]
    if isinstance(node, For):
        return [
            ("inicialização", node.initialization),
            ("condição", node.condition),
            ("atualização", node.update),
            ("corpo", node.body),
        ]
    raise TypeError(f"Nó de AST desconhecido: {node!r}")


def format_ast(node: Node) -> str:
    """Gera uma representação textual indentada da AST.

    Exemplo para ``1 + 2 * 3``::

        Binary(+)
        ├── Literal(1)
        └── Binary(*)
            ├── Literal(2)
            └── Literal(3)
    """
    lines = [_label(node)]

    def walk(current: Node, prefix: str) -> None:
        children = _children(current)
        for index, (name, child) in enumerate(children):
            last = index == len(children) - 1
            connector = "└── " if last else "├── "
            tag = f"{name}: " if name else ""
            lines.append(f"{prefix}{connector}{tag}{_label(child)}")
            walk(child, prefix + ("    " if last else "│   "))

    walk(node, "")
    return "\n".join(lines)
