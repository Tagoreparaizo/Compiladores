"""Execução de programas válidos (letra e).

Resultado esperado: cada programa executa sem erro e produz exatamente a
saída indicada em cada teste.
"""

from pathlib import Path

from src.ast_nodes import Assignment, Literal
from src.interpreter import Interpreter, SymbolTable, run
from src.parser import Parser


ROOT = Path(__file__).resolve().parents[2]


# -- tabela de símbolos -------------------------------------------------------


def test_tabela_insercao_e_busca():
    table = SymbolTable()
    table.insert("x", 10)
    assert table.contains("x")
    assert table.lookup("x").value == 10
    assert table.lookup("x").type == "int"


def test_tabela_atualizacao_reaproveita_entrada():
    table = SymbolTable()
    table.insert("x", 1)
    table.insert("x", 2)
    assert len(table) == 1
    assert table.lookup("x").value == 2


def test_tabela_tipo_bool():
    table = SymbolTable()
    table.insert("ok", True)
    assert table.lookup("ok").type == "bool"


# -- expressões ---------------------------------------------------------------


def test_aritmetica_com_precedencia():
    assert run("print(1 + 2 * 3);") == ["7"]
    assert run("print((1 + 2) * 3);") == ["9"]
    assert run("print(10 - 4 - 3);") == ["3"]


def test_divisao_inteira_trunca_para_zero():
    assert run("print(7 / 2);") == ["3"]
    assert run("print(-7 / 2);") == ["-3"]
    assert run("print(7 / -2);") == ["-3"]


def test_unario():
    assert run("x = 5; print(-x); print(- -x); print(+x);") == ["-5", "5", "5"]


def test_comparacoes():
    source = """
    print(1 < 2); print(2 > 3); print(2 <= 2);
    print(3 >= 4); print(5 == 5); print(5 != 5);
    """
    assert run(source) == ["true", "false", "true", "false", "true", "false"]


def test_igualdade_entre_booleanos():
    assert run("print(true == true); print(true != false);") == ["true", "true"]


def test_print_booleano():
    assert run("print(true); print(false);") == ["true", "false"]


# -- comandos -----------------------------------------------------------------


def test_atribuicao_e_estado():
    interpreter = Interpreter()
    interpreter.execute(Parser("x = 10; y = 2 * (x + 5);").parse())
    assert interpreter.symbols.snapshot() == {"x": 10, "y": 30}


def test_if_else():
    assert run("x = 3; if (x > 0) { print(1); } else { print(0); }") == ["1"]
    assert run("x = -3; if (x > 0) { print(1); } else { print(0); }") == ["0"]


def test_if_sem_else_falso_nao_executa():
    assert run("if (false) { print(1); }") == []


def test_bloco_nao_cria_escopo():
    assert run("{ x = 1; } print(x);") == ["1"]


# -- laços --------------------------------------------------------------------


def test_while_executa_n_vezes():
    assert run("x = 3; while (x > 0) { print(x); x = x - 1; }") == ["3", "2", "1"]


def test_while_condicao_falsa_na_entrada():
    assert run("x = 0; while (x > 0) { print(x); } print(99);") == ["99"]


def test_while_executa_uma_vez():
    assert run("x = 1; while (x > 0) { print(x); x = 0; }") == ["1"]


def test_for_ordem_init_cond_corpo_atualizacao():
    assert run("for (i = 0; i < 3; i = i + 1) { print(i); }") == ["0", "1", "2"]


def test_for_nao_executa():
    assert run("for (i = 5; i < 3; i = i + 1) { print(i); } print(i);") == ["5"]


def test_for_variavel_de_controle_visivel_apos_laco():
    assert run("for (i = 0; i < 4; i = i + 1) { } print(i);") == ["4"]


def test_for_atualizacao_altera_controle():
    assert run("for (i = 1; i < 20; i = i * 3) { print(i); }") == ["1", "3", "9"]


def test_for_corpo_altera_controle():
    # O corpo também pode alterar i; a atualização roda depois do corpo.
    assert run("for (i = 0; i < 10; i = i + 1) { print(i); i = i + 3; }") == ["0", "4", "8"]


def test_lacos_aninhados():
    source = """
    total = 0;
    for (i = 0; i < 3; i = i + 1) {
        j = 0;
        while (j < 2) { total = total + 1; j = j + 1; }
    }
    print(total);
    """
    assert run(source) == ["6"]


def test_condicao_booleana_armazenada_em_variavel():
    assert run("ok = true; n = 0; while (ok) { n = n + 1; ok = n < 3; } print(n);") == ["3"]


def test_limite_de_iteracoes_nao_afeta_laco_normal():
    assert run("for (i = 0; i < 50; i = i + 1) { }", max_iterations=50) == []


# -- programa do enunciado e arquivo de exemplo -----------------------------


def test_programa_do_enunciado():
    source = """
    x = 10;
    y = 2 * (x + 5);

    while (x > 0) {
      print(x);
      x = x - 1;
    }

    soma = 0;
    for (i = 0; i < 5; i = i + 1) {
       soma = soma + i;
    }

    if (soma > 20) {
       print(soma);
    } else {
       print(0);
    }
    """
    assert run(source) == ["10", "9", "8", "7", "6", "5", "4", "3", "2", "1", "0"]


def test_exemplo_programa_valido():
    source = (ROOT / "exemplos" / "programa_valido.ml").read_text(encoding="utf-8")
    # total = 3^4 = 81; imprime 81, 78, ..., 12; termina com total = 9.
    expected = [str(n) for n in range(81, 10, -3)] + ["false"]
    assert run(source) == expected


def test_interpretador_aceita_ast_construida_manualmente():
    from src.ast_nodes import Print, Program, Variable

    program = Program([Assignment("a", Literal(41)), Print(Variable("a"))])
    assert Interpreter().execute(program) == ["41"]
