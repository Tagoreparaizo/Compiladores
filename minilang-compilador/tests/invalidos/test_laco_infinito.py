"""Laço infinito com limite de iterações (letra g).

Resultado esperado: o interpretador lança IterationLimitError (subclasse de
SemanticError) ao ultrapassar max_iterations. A suíte não trava e nenhuma
saída é devolvida.
"""

import pytest

from src.interpreter import IterationLimitError, SemanticError, run


def test_while_infinito_interrompido_pelo_limite():
    with pytest.raises(IterationLimitError, match="limite de 1000 iterações"):
        run("while (true) { x = 1; }", max_iterations=1000)


def test_for_infinito_interrompido_pelo_limite():
    with pytest.raises(IterationLimitError, match="limite de 500 iterações"):
        run("for (i = 0; i >= 0; i = i + 1) { }", max_iterations=500)


def test_for_cuja_atualizacao_nao_progride():
    # A atualização reatribui 0: a condição i < 1 nunca se torna falsa.
    with pytest.raises(IterationLimitError):
        run("for (i = 0; i < 1; i = 0) { }", max_iterations=200)


def test_limite_de_iteracoes_pertence_a_hierarquia_semantica():
    with pytest.raises(SemanticError):
        run("while (true) { }", max_iterations=10)


def test_laco_que_termina_exatamente_no_limite_e_aceito():
    # 10 iterações com limite 10: o erro só ocorre ao passar do limite.
    assert run("for (i = 0; i < 10; i = i + 1) { }", max_iterations=10) == []
