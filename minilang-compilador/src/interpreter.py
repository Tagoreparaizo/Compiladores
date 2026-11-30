"""Interpretador da MiniLang sobre a AST, com tabela de símbolos.

O interpretador percorre a AST (tree-walking interpreter). Cada nó de
comando altera o estado (a tabela de símbolos) e/ou a saída; cada nó de
expressão é avaliado para um valor do domínio

    Valor = Int ∪ Bool

As verificações semânticas são feitas durante a avaliação:

* variável não definida (leitura antes de qualquer atribuição);
* tipo incompatível (ex.: ``1 + true``, ``if (5)``, ``while (x)`` com x inteiro);
* divisão por zero;
* limite de iterações de laço (proteção contra laço infinito).

Qualquer violação lança ``SemanticError`` e a execução é abortada. A saída de
``print`` é acumulada e só é devolvida se o programa terminar sem erro, de
modo que um programa inválido é rejeitado como um todo.
"""

from __future__ import annotations

from dataclasses import dataclass

from src.ast_nodes import (
    Assignment,
    Binary,
    Block,
    Expression,
    For,
    If,
    Literal,
    Print,
    Program,
    Statement,
    Unary,
    Variable,
    While,
)


DEFAULT_MAX_ITERATIONS = 100_000


class SemanticError(Exception):
    """Erro semântico detectado durante a interpretação."""


class UndefinedVariableError(SemanticError):
    pass


class TypeMismatchError(SemanticError):
    pass


class DivisionByZeroError(SemanticError):
    pass


class IterationLimitError(SemanticError):
    """O laço ultrapassou o número máximo de iterações permitido."""


# ---------------------------------------------------------------------------
# Tabela de símbolos
# ---------------------------------------------------------------------------


def type_name(value: object) -> str:
    # bool precisa ser testado antes de int, pois em Python bool é subclasse de int.
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int):
        return "int"
    raise TypeError(f"Valor fora do domínio da MiniLang: {value!r}")


@dataclass
class Symbol:
    name: str
    value: int | bool

    @property
    def type(self) -> str:
        return type_name(self.value)


class SymbolTable:
    """Tabela de símbolos de escopo único (global).

    Estrutura: dicionário (tabela hash) ``nome -> Symbol(nome, valor)``. O tipo
    é derivado do valor armazenado.

    Como a MiniLang não tem funções nem escopo aninhado, um único nível é
    suficiente: toda variável vive do ponto em que é atribuída pela primeira
    vez até o fim do programa. Blocos e laços NÃO criam escopo; a variável de
    controle de um for continua visível após o laço.

    Operações (custo médio O(1)):
      * ``insert(nome, valor)`` – define ou atualiza a variável (atribuição);
      * ``lookup(nome)`` – busca; lança ``UndefinedVariableError`` se ausente;
      * ``contains(nome)`` – teste de pertinência sem lançar erro.
    """

    def __init__(self) -> None:
        self._symbols: dict[str, Symbol] = {}

    def insert(self, name: str, value: int | bool) -> None:
        # Tipagem dinâmica: a atribuição pode trocar o tipo da variável
        # (x = 1; x = true;). As verificações de tipo ocorrem no uso.
        symbol = self._symbols.get(name)
        if symbol is None:
            self._symbols[name] = Symbol(name, value)
        else:
            symbol.value = value

    def lookup(self, name: str) -> Symbol:
        symbol = self._symbols.get(name)
        if symbol is None:
            raise UndefinedVariableError(
                f"Erro semântico: variável '{name}' não definida"
            )
        return symbol

    def contains(self, name: str) -> bool:
        return name in self._symbols

    def snapshot(self) -> dict[str, int | bool]:
        """Cópia do estado atual (nome -> valor), útil para testes e depuração."""
        return {name: symbol.value for name, symbol in self._symbols.items()}

    def __len__(self) -> int:
        return len(self._symbols)


# ---------------------------------------------------------------------------
# Interpretador
# ---------------------------------------------------------------------------


ARITHMETIC = {"+", "-", "*", "/"}
ORDERING = {"<", ">", "<=", ">="}
EQUALITY = {"==", "!="}


def format_value(value: int | bool) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


class Interpreter:
    def __init__(self, max_iterations: int = DEFAULT_MAX_ITERATIONS) -> None:
        self.symbols = SymbolTable()
        self.max_iterations = max_iterations
        self.output: list[str] = []

    # -- ponto de entrada ---------------------------------------------------

    def execute(self, program: Program) -> list[str]:
        """Executa o programa e devolve as linhas impressas."""
        self.output = []
        for statement in program.statements:
            self.execute_statement(statement)
        return list(self.output)

    # -- comandos -----------------------------------------------------------

    def execute_statement(self, statement: Statement) -> None:
        if isinstance(statement, Assignment):
            self.execute_assignment(statement)
        elif isinstance(statement, Print):
            value = self.evaluate(statement.expression)
            self.output.append(format_value(value))
        elif isinstance(statement, Block):
            for inner in statement.statements:
                self.execute_statement(inner)
        elif isinstance(statement, If):
            if self.evaluate_condition(statement.condition, "if"):
                self.execute_statement(statement.then_branch)
            elif statement.else_branch is not None:
                self.execute_statement(statement.else_branch)
        elif isinstance(statement, While):
            self.execute_while(statement)
        elif isinstance(statement, For):
            self.execute_for(statement)
        else:
            raise TypeError(f"Comando desconhecido na AST: {statement!r}")

    def execute_assignment(self, assignment: Assignment) -> None:
        value = self.evaluate(assignment.expression)
        self.symbols.insert(assignment.name, value)

    def execute_while(self, loop: While) -> None:
        iterations = 0
        while self.evaluate_condition(loop.condition, "while"):
            iterations += 1
            self.check_iteration_limit(iterations, "while")
            self.execute_statement(loop.body)

    def execute_for(self, loop: For) -> None:
        self.execute_assignment(loop.initialization)
        iterations = 0
        while self.evaluate_condition(loop.condition, "for"):
            iterations += 1
            self.check_iteration_limit(iterations, "for")
            self.execute_statement(loop.body)
            self.execute_assignment(loop.update)

    def check_iteration_limit(self, iterations: int, kind: str) -> None:
        if iterations > self.max_iterations:
            raise IterationLimitError(
                f"Erro de execução: laço {kind} excedeu o limite de "
                f"{self.max_iterations} iterações (possível laço infinito)"
            )

    # -- expressões ---------------------------------------------------------

    def evaluate_condition(self, expression: Expression, context: str) -> bool:
        value = self.evaluate(expression)
        if not isinstance(value, bool):
            raise TypeMismatchError(
                f"Erro semântico: condição do {context} deve ser bool, "
                f"mas a expressão resultou em {type_name(value)} ({format_value(value)})"
            )
        return value

    def evaluate(self, expression: Expression) -> int | bool:
        if isinstance(expression, Literal):
            return expression.value
        if isinstance(expression, Variable):
            return self.symbols.lookup(expression.name).value
        if isinstance(expression, Unary):
            return self.evaluate_unary(expression)
        if isinstance(expression, Binary):
            return self.evaluate_binary(expression)
        raise TypeError(f"Expressão desconhecida na AST: {expression!r}")

    def evaluate_unary(self, expression: Unary) -> int:
        operand = self.evaluate(expression.operand)
        self.require_int(operand, f"operador unário '{expression.operator}'")
        return -operand if expression.operator == "-" else operand

    def evaluate_binary(self, expression: Binary) -> int | bool:
        operator = expression.operator
        # Avaliação estrita, da esquerda para a direita.
        left = self.evaluate(expression.left)
        right = self.evaluate(expression.right)

        if operator in ARITHMETIC:
            self.require_int(left, f"operador '{operator}' (operando esquerdo)")
            self.require_int(right, f"operador '{operator}' (operando direito)")
            if operator == "+":
                return left + right
            if operator == "-":
                return left - right
            if operator == "*":
                return left * right
            if right == 0:
                raise DivisionByZeroError("Erro semântico: divisão por zero")
            return int_division(left, right)

        if operator in ORDERING:
            self.require_int(left, f"operador '{operator}' (operando esquerdo)")
            self.require_int(right, f"operador '{operator}' (operando direito)")
            if operator == "<":
                return left < right
            if operator == ">":
                return left > right
            if operator == "<=":
                return left <= right
            return left >= right

        if operator in EQUALITY:
            if type_name(left) != type_name(right):
                raise TypeMismatchError(
                    f"Erro semântico: tipo incompatível em '{operator}': "
                    f"{type_name(left)} {operator} {type_name(right)}"
                )
            return (left == right) if operator == "==" else (left != right)

        raise TypeError(f"Operador desconhecido na AST: {operator!r}")

    @staticmethod
    def require_int(value: int | bool, context: str) -> None:
        if type_name(value) != "int":
            raise TypeMismatchError(
                f"Erro semântico: tipo incompatível no {context}: "
                f"esperado int, encontrado {type_name(value)}"
            )


def int_division(left: int, right: int) -> int:
    """Divisão inteira truncada em direção a zero (como em C/Java).

    O operador ``//`` do Python arredonda para baixo (-7 // 2 == -4); aqui
    queremos -7 / 2 == -3.
    """
    quotient = abs(left) // abs(right)
    return quotient if (left >= 0) == (right >= 0) else -quotient


def run(source: str, max_iterations: int = DEFAULT_MAX_ITERATIONS) -> list[str]:
    """Atalho: lexer + parser + interpretador. Devolve as linhas impressas."""
    from src.parser import Parser

    program = Parser(source).parse()
    return Interpreter(max_iterations=max_iterations).execute(program)
