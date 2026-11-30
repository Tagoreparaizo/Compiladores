"""Laços while e for: casos válidos e de borda (letra g).

Resultado esperado: cada programa executa sem erro e produz exatamente a
saída indicada em cada teste.
"""

from src.interpreter import run


# -- while --------------------------------------------------------------------


def test_while_nao_executa_condicao_falsa_na_entrada():
    assert run("x = 5; while (x < 0) { print(x); }") == []


def test_while_executa_uma_vez():
    assert run("x = 0; while (x < 1) { print(x); x = x + 1; }") == ["0"]


def test_while_executa_n_vezes():
    assert run("x = 3; while (x > 0) { print(x); x = x - 1; }") == ["3", "2", "1"]


# -- for ----------------------------------------------------------------------


def test_for_nao_executa_condicao_falsa_na_entrada():
    assert run("for (i = 5; i < 5; i = i + 1) { print(i); }") == []


def test_for_executa_uma_vez():
    assert run("for (i = 0; i < 1; i = i + 1) { print(i); }") == ["0"]


def test_for_executa_n_vezes():
    assert run("s = 0; for (i = 0; i < 5; i = i + 1) { s = s + i; } print(s);") == ["10"]


def test_for_atualizacao_com_passo_diferente_de_um():
    assert run("for (i = 0; i < 6; i = i + 2) { print(i); }") == ["0", "2", "4"]


def test_for_atualizacao_decrescente():
    assert run("for (i = 3; i > 0; i = i - 1) { print(i); }") == ["3", "2", "1"]


def test_for_corpo_altera_variavel_de_controle():
    # O corpo avança i; a atualização soma mais 1, então i vale 0, 2, 4.
    assert run("for (i = 0; i < 6; i = i + 1) { print(i); i = i + 1; }") == ["0", "2", "4"]


# -- bordas -------------------------------------------------------------------


def test_programa_vazio_e_somente_comentario():
    assert run("") == []
    assert run("// somente um comentário") == []


def test_for_dentro_de_while():
    source = (
        "n = 2; while (n > 0) { "
        "for (i = 0; i < 2; i = i + 1) { print(n * 10 + i); } "
        "n = n - 1; }"
    )
    assert run(source) == ["20", "21", "10", "11"]


def test_while_dentro_de_for():
    source = (
        "for (i = 1; i < 3; i = i + 1) { "
        "j = 0; while (j < i) { print(i); j = j + 1; } }"
    )
    assert run(source) == ["1", "2", "2"]


def test_if_dentro_de_laco():
    assert run("for (i = 0; i < 4; i = i + 1) { if (i == 2) { print(i); } }") == ["2"]
