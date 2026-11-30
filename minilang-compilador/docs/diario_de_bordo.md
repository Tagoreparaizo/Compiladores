# Diário de bordo

## Letra (a) — Definição formal da linguagem

- **Responsável pelo desenvolvimento:** Tágore Campos Paraizo.
- **Atividades realizadas:** definição do alfabeto, dos tokens, da gramática EBNF, da precedência e da associatividade. Criação dos cinco programas de exemplo e dos arquivos de programas válidos e inválidos.
- **Uso de IA:** o GitHub Copilot auxiliou na organização inicial da documentação e na revisão da estrutura formal dos exemplos.
- **Revisão humana:** Tágore Campos Paraizo verificou as produções da gramática, a separação entre erros léxicos, sintáticos e semânticos e as justificativas dos exemplos.
- **Decisões:** foram adotadas letras e dígitos ASCII, palavras reservadas fixas e operadores compostos com leitura maximal.
- **Evidência:** `docs/gramatica.md`, `exemplos/programa_valido.ml` e `exemplos/programa_invalido.ml`.

## Letra (b) — Análise léxica

- **Responsável pelo desenvolvimento:** Tágore Campos Paraizo.
- **Atividades realizadas:** implementação do lexer em `src/lexer.py`, incluindo palavras reservadas, identificadores, inteiros, operadores e comentários de linha.
- **Uso de IA:** o GitHub Copilot sugeriu a estrutura inicial do lexer, a tabela de tokens e exemplos de testes válidos e inválidos.
- **Revisão humana:** Tágore Campos Paraizo corrigiu o reconhecimento de números mal formados como `1x`, operadores compostos e caracteres fora do alfabeto. Os casos foram comparados com as expressões regulares e com a tabela de transições.
- **Testes realizados:** testes válidos e inválidos em `tests/validos/test_lexer_valido.py` e `tests/invalidos/test_lexer_invalido.py`.
- **Decisão de qualidade:** erros léxicos devem ser identificados antes da análise sintática e informar linha e coluna.
- **Evidência:** implementação do lexer, testes léxicos e justificativa formal na seção de análise léxica do relatório.

## Letra (c) — Análise sintática

- **Responsável pelo desenvolvimento:** Tágore Campos Paraizo.
- **Atividades realizadas:** implementação do parser descendente recursivo em `src/parser.py` e dos nós estruturais utilizados pelo parser em `src/ast_nodes.py`.
- **Uso de IA:** o GitHub Copilot sugeriu a separação das funções por níveis de precedência, estruturas iniciais da AST e casos de testes.
- **Revisão humana:** Tágore Campos Paraizo revisou associatividade, precedência, parênteses, fechamento de blocos e exigência das três cláusulas do `for`. A implementação foi comparada com as produções da EBNF.
- **Testes realizados:** testes válidos e inválidos em `tests/validos/test_parser_valido.py` e `tests/invalidos/test_parser_invalido.py`, incluindo precedência, associatividade, `while`, `for` e laços mal formados.
- **Decisão de qualidade:** a análise sintática informa erro com linha e coluna e rejeita entradas antes da execução.
- **Evidência:** parser, nós da AST, testes do parser e documentação da técnica descendente recursiva no relatório.

## Letra (d) — Árvore Sintática Abstrata

- **Responsável pelo desenvolvimento:** Rafael Passos Sampaio.
- **Atividades realizadas:** definição formal dos nós da AST em `src/ast_nodes.py` (expressões e comandos, incluindo `While` e `For` com campos nomeados), função `format_ast` para gerar o diagrama textual e testes em `tests/validos/test_ast.py`.
- **Uso de IA:** o Claude (Anthropic, modelo Claude Opus 5.5) sugeriu a organização dos nós, a função de impressão da árvore, os testes e o rascunho da justificativa árvore concreta × AST.
- **Revisão humana:** verificar que cada nó corresponde a uma produção da EBNF e que `initialization` e `update` do `for` não aceitam `None`. Problema encontrado: com a igualdade padrão da `dataclass`, `Literal(1) == Literal(True)` era verdadeiro, porque `1 == True` em Python. A igualdade de `Literal` foi redefinida para comparar também o tipo.
- **Testes realizados:** AST de `1 + 2 * 3`, `(1 + 2) * 3`, associatividade, parênteses redundantes, `while`, `if`/`else` e `for` com as três cláusulas.
- **Evidência:** `src/ast_nodes.py`, `tests/validos/test_ast.py` e a seção (d) do relatório.

## Letra (e) — Interpretador e tabela de símbolos

- **Responsável pelo desenvolvimento:** Rafael Passos Sampaio.
- **Atividades realizadas:** implementação do interpretador sobre a AST e da tabela de símbolos (`SymbolTable`: `insert`, `lookup`, `contains`) em `src/interpreter.py`, semântica operacional no relatório, limite de iterações para laços e correção do `src/__main__.py`, que definia `main()` mas não a chamava.
- **Uso de IA:** o Claude (Anthropic, modelo Claude Opus 5.5) gerou a primeira versão do interpretador, as regras de semântica operacional e os testes válidos e inválidos.
- **Revisão humana:** pontos verificados: (1) `bool` é subclasse de `int` em Python, então `isinstance(True, int)` é verdadeiro e `1 + true` seria aceito se o teste de tipo não verificasse `bool` primeiro; (2) `//` do Python arredonda para baixo (`-7 // 2 == -4`), enquanto a MiniLang adota truncamento em direção a zero; (3) a condição de `if`/`while`/`for` precisa ser `bool`, e não "truthy"; (4) a ordem do `for`: inicialização uma vez, teste, corpo, atualização.
- **Testes realizados:** `tests/validos/test_interpreter_valido.py` e `tests/invalidos/test_interpreter_invalido.py`, incluindo laço que não executa, que executa uma vez e N vezes, condição não booleana, variável de controle não definida, divisão por zero e laço infinito com limite.
- **Evidência:** `src/interpreter.py`, testes do interpretador e a seção (e) do relatório.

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
- **Revisão humana:** os quatro exemplos do relatório vêm de correções registradas neste diário (igualdade de `Literal`, `bool` como subclasse de `int`, divisão `//` e catálogo de erros).
  Durante a revisão da letra (g), analisei os exemplos apresentados no relatório para compreender algumas limitações encontradas na implementação inicial do compilador.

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

- **Letras (a), (b) e (c):** desenvolvidas por Tágore Campos Paraizo, com apoio do GitHub Copilot.
- **Letras (d) e (e):** desenvolvidas por Rafael Passos Sampaio, com apoio do Claude Opus 5.5.
- **Letras (f) e (g):** desenvolvidas por Gabriel Moura Feitosa de Melo, com apoio do Claude Sonnet 5.5.
- As ferramentas de IA apoiaram sugestões, formatação, código, testes e documentação; a revisão e as decisões técnicas foram realizadas pelos responsáveis descritos em cada etapa.
- **Letra (h):** ainda pendente; registrar a preparação e realização da apresentação quando concluída.
