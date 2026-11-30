# Diário de bordo

## Letra (f) — Catálogo de erros

- **Responsável pelo desenvolvimento:** Gabriel Moura Feitosa de Melo.
- **Atividades realizadas:** elaboração do catálogo de erros léxicos, sintáticos e semânticos (mensagem, causa e exemplo), demonstração por execução de `exemplos/programa_invalido.ml`, justificativa da estratégia de diagnóstico (parar no primeiro erro) e criação de um arquivo de teste por categoria de erro.
- **Uso de IA:** o Claude (Anthropic, modelo Claude Sonnet 5.5) gerou a primeira versão do catálogo, da justificativa da estratégia e dos testes por categoria.
- **Revisão humana:** a primeira versão do catálogo previa, para `while (x < 3) x = x + 1;`, o erro "esperado '{' após while". Ao executar, o parser aceitou o programa, porque a gramática do grupo define o corpo como `(bloco | comando)`. O catálogo foi refeito apenas com mensagens obtidas por execução real. Durante a revisão do catálogo, procurei compreender a diferença entre os erros léxicos, sintáticos e semânticos, observando os exemplos apresentados e a relação de cada erro com a etapa correspondente do compilador. Também analisei as mensagens de erro descritas no relatório, verificando se elas eram coerentes com os exemplos apresentados. Percebi que essa separação é importante porque cada etapa do compilador possui uma responsabilidade diferente: identificar tokens, verificar a estrutura das instruções e analisar as regras semânticas da linguagem. Minha revisão foi baseada na leitura dos arquivos e na compreensão dos exemplos, não tendo realizado uma execução independente dos testes.
- **Testes realizados:** `tests/invalidos/test_erros_lexicos.py`, `tests/invalidos/test_erros_sintaticos.py` e `tests/invalidos/test_erros_semanticos.py`, cada um com o resultado esperado no comentário do topo, incluindo `for` sem cláusula de atualização, `while` com condição não booleana e variável de controle não definida.
- **Decisão de qualidade:** o catálogo só contém mensagens que o compilador realmente emite, e cada linha do catálogo tem um teste correspondente.
- **Evidência:** seção (f) do relatório e os três arquivos de teste de erros.

## Letra (g) — Suíte de testes e análise do uso de IA

- **Responsável pelo desenvolvimento:** Gabriel Moura Feitosa de Melo.
- **Atividades realizadas:** testes específicos de laços (`while` e `for` que não executam, executam uma vez e N vezes, `for` com atualização e corpo que alteram a variável de controle, laços aninhados), teste de laço infinito com limite de iterações, relatório com a resposta à pergunta de pesquisa, quatro exemplos concretos e fundamentação teórica.
- **Uso de IA:** o Claude (Anthropic, modelo Claude Sonnet 5.5) gerou a primeira versão dos testes de laços, do teste de laço infinito e do rascunho do relatório da letra (g).
- **Revisão humana:** os quatro exemplos do relatório vêm de correções registradas neste diário (igualdade de `Literal`, `bool` como subclasse de `int`, divisão `//` e catálogo de erros). [Durante a revisão da letra (g), analisei os exemplos apresentados no relatório para compreender algumas limitações encontradas na implementação inicial do compilador.

**Exemplo 1 — Comparação de literais na AST**

O relatório apresenta o caso `Literal(1) == Literal(True)`. O problema ocorre porque, em Python, os valores 1 e True são considerados iguais em uma comparação convencional. Entretanto, na MiniLang, os tipos inteiro e booleano devem ser tratados como diferentes. A solução descrita foi implementar uma comparação que também verifica o tipo dos valores.

**Exemplo 2 — Verificação de tipos e divisão inteira**

O relatório explica que Python considera bool uma subclasse de int. Isso pode provocar resultados incorretos quando o interpretador utiliza verificações convencionais de tipo. Também apresenta a diferença entre a divisão inteira de Python e a regra adotada pela MiniLang: a divisão de -7 por 2 deve resultar em -3, utilizando truncamento em direção a zero, e não -4.

**Exemplo 3 — Catálogo de erros**

Foi apresentado o caso de um comando while sem chaves envolvendo seu corpo. O parser aceitou essa estrutura porque a gramática utilizada pelo grupo permite que o corpo seja um bloco ou um comando individual. Esse exemplo demonstra a importância de conferir se os erros descritos no relatório realmente correspondem às regras gramaticais implementadas.

**Exemplo 4 — Testes de laços**

Também analisei os testes destinados aos comandos while e for, observando situações em que os laços não executam, executam uma vez, executam várias vezes ou possuem condições que podem provocar execução infinita. A utilização de um limite de iterações é importante para evitar que um programa com laço infinito mantenha o interpretador executando indefinidamente.

Com essa revisão, compreendi melhor a importância de não utilizar diretamente os comportamentos de Python como referência para a MiniLang, pois cada linguagem possui suas próprias regras de tipos, operações e execução.
- **Testes realizados:** `tests/validos/test_lacos.py` e `tests/invalidos/test_laco_infinito.py`; a suíte completa (`python -m pytest`) foi executada com todos os testes passando.
- **Decisão de qualidade:** o teste de laço infinito usa `max_iterations` pequeno, de modo que a suíte não trava.
- **Evidência:** `tests/validos/test_lacos.py`, `tests/invalidos/test_laco_infinito.py`, seção (g) do relatório e histórico de commits do repositório.

## Registro geral de validação

- As letras (f) e (g) foram desenvolvidas por Gabriel Moura, com apoio do Claude (Claude Sonnet 5.5).
- Os artefatos dessas etapas foram revisados e testados pelos responsáveis antes de serem considerados concluídos.
- A letra (h) ainda não foi concluída e deverá ser registrada em nova atualização do diário.
