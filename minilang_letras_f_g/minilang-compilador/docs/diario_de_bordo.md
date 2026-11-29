# Diário de bordo

## Letra (f) — Catálogo de erros

- **Responsável pelo desenvolvimento:** [nome do integrante responsável pela letra (f)].
- **Atividades realizadas:** elaboração do catálogo de erros léxicos, sintáticos e semânticos (mensagem, causa e exemplo), demonstração por execução de `exemplos/programa_invalido.ml`, justificativa da estratégia de diagnóstico (parar no primeiro erro) e criação de um arquivo de teste por categoria de erro.
- **Uso de IA:** o Claude (Anthropic, modelo Claude Sonnet 5.5) gerou a primeira versão do catálogo, da justificativa da estratégia e dos testes por categoria.
- **Revisão humana:** a primeira versão do catálogo previa, para `while (x < 3) x = x + 1;`, o erro "esperado '{' após while". Ao executar, o parser aceitou o programa, porque a gramática do grupo define o corpo como `(bloco | comando)`. O catálogo foi refeito apenas com mensagens obtidas por execução real. [O integrante deve acrescentar aqui o que conferiu e alterou por conta própria.]
- **Testes realizados:** `tests/invalidos/test_erros_lexicos.py`, `tests/invalidos/test_erros_sintaticos.py` e `tests/invalidos/test_erros_semanticos.py`, cada um com o resultado esperado no comentário do topo, incluindo `for` sem cláusula de atualização, `while` com condição não booleana e variável de controle não definida.
- **Decisão de qualidade:** o catálogo só contém mensagens que o compilador realmente emite, e cada linha do catálogo tem um teste correspondente.
- **Evidência:** seção (f) do relatório e os três arquivos de teste de erros.

## Letra (g) — Suíte de testes e análise do uso de IA

- **Responsável pelo desenvolvimento:** [nome do integrante responsável pela letra (g)].
- **Atividades realizadas:** testes específicos de laços (`while` e `for` que não executam, executam uma vez e N vezes, `for` com atualização e corpo que alteram a variável de controle, laços aninhados), teste de laço infinito com limite de iterações, relatório com a resposta à pergunta de pesquisa, quatro exemplos concretos e fundamentação teórica.
- **Uso de IA:** o Claude (Anthropic, modelo Claude Sonnet 5.5) gerou a primeira versão dos testes de laços, do teste de laço infinito e do rascunho do relatório da letra (g).
- **Revisão humana:** os quatro exemplos do relatório vêm de correções registradas neste diário (igualdade de `Literal`, `bool` como subclasse de `int`, divisão `//` e catálogo de erros). [O integrante deve conferir cada exemplo, colar o trecho exato gerado pela IA e reescrever a análise com suas palavras.]
- **Testes realizados:** `tests/validos/test_lacos.py` e `tests/invalidos/test_laco_infinito.py`; a suíte completa (`python -m pytest`) foi executada com todos os testes passando.
- **Decisão de qualidade:** o teste de laço infinito usa `max_iterations` pequeno, de modo que a suíte não trava.
- **Evidência:** `tests/validos/test_lacos.py`, `tests/invalidos/test_laco_infinito.py`, seção (g) do relatório e histórico de commits do repositório.

## Registro geral de validação

- As letras (f) e (g) foram desenvolvidas por [nomes], com apoio do Claude (Claude Sonnet 5.5).
- Os artefatos dessas etapas foram revisados e testados pelos responsáveis antes de serem considerados concluídos.
- A letra (h) ainda não foi concluída e deverá ser registrada em nova atualização do diário.
