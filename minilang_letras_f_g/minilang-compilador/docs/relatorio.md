# Relatório final da Questão 01

## Letra (f) — Catálogo de erros

### Catálogo

Os erros foram classificados pela fase em que a entrada deixa de pertencer à linguagem: léxico (a sequência de caracteres não forma tokens da linguagem regular), sintático (os tokens não formam uma sentença da gramática livre de contexto) e semântico (a sentença é válida, mas viola restrições que dependem de contexto, como tipos e variáveis definidas). As mensagens abaixo foram obtidas executando o compilador (`python -m src arquivo.ml`) e incluem linha e coluna nos erros léxicos e sintáticos.

**Erros léxicos** (`LexerError`, em `src/lexer.py`)

| Cód. | Mensagem | Causa | Exemplo |
|---|---|---|---|
| L1 | `Caractere inesperado '@' na linha 1, coluna 7` | símbolo fora do alfabeto: não há transição a partir do estado inicial | `x = 5 @ 2;` |
| L2 | `Número mal formado '1x' na linha 1, coluna 5` | dígitos seguidos de letra ou `_`: o autômato do inteiro vai ao estado de erro | `y = 1x;` |
| L3 | `Comentário de bloco não fechado ou não permitido na linha 1, coluna 1` | `/*` não pertence à linguagem; só existe comentário de linha `//` | `/* aberto` |
| L4 | `Caractere inesperado 'ç' na linha 1, coluna 1` | letras não ASCII não pertencem ao alfabeto | `ç = 1;` |

**Erros sintáticos** (`ParserError`, em `src/parser.py`)

| Cód. | Mensagem | Causa | Exemplo |
|---|---|---|---|
| S1 | `esperado INT, true, false, IDENT ou '(' expressão ')', encontrado ';'` | operando ausente: `;` não pertence a FIRST(primária) | `x = (1 + ;` |
| S2 | `esperado '; após atribuição, encontrado fim da entrada` | falta o terminador do comando | `x = 10` |
| S3 | `esperado '}', encontrado fim da entrada` | bloco aberto e nunca fechado | `while (true) { print(1);` |
| S4 | `esperado '(', encontrado '1'` | `print` sem parênteses | `print 1;` |
| S5 | `esperado '; entre condição e atualização do for', encontrado ')'` | **`for` com apenas duas cláusulas** | `for (i = 0; i < 10) { print(i); }` |
| S6 | `esperado ')' após as três cláusulas do for, encontrado '{'` | `for` sem o `)` de fechamento | `for (i = 0; i < 10; i = i + 1 { }` |
| S7 | `esperado IDENT na atribuição, encontrado ')'` | atualização vazia, proibida nesta versão | `for (i = 0; i < 10;) { }` |

**Erros semânticos** (`SemanticError` e subclasses, em `src/interpreter.py`)

| Cód. | Mensagem | Causa | Exemplo |
|---|---|---|---|
| M1 | `variável 'z' não definida` | leitura antes de qualquer atribuição (busca sem sucesso na tabela de símbolos) | `print(z);` |
| M2 | `divisão por zero` | divisor avaliado como `0` | `x = 5 / 0;` |
| M3 | `tipo incompatível no operador '+' (operando direito): esperado int, encontrado bool` | operador aritmético com booleano | `x = 1 + true;` |
| M4 | `tipo incompatível em '==': int == bool` | igualdade entre tipos diferentes | `print(1 == true);` |
| M5 | `condição do while deve ser bool, mas a expressão resultou em int (1)` | **laço com condição não booleana** | `while (1) { }` |
| M6 | `variável 'k' não definida` | **variável de controle do `for` não definida** | `for (i = 0; k < 3; i = i + 1) { }` |
| M7 | `laço while excedeu o limite de N iterações (possível laço infinito)` | execução de laço não termina dentro do limite | `while (true) { x = 1; }` |

### Demonstração com execução

Execução de `exemplos/programa_invalido.ml` (laço `for` sem a cláusula de atualização):

```text
$ python -m src exemplos/programa_invalido.ml
Erro: Erro sintático esperado '; entre condição e atualização do for', encontrado ')' na linha 1, coluna 19
```

Cada linha do catálogo é exercitada por um teste: `tests/invalidos/test_erros_lexicos.py` (L1 a L4), `tests/invalidos/test_erros_sintaticos.py` (S1 a S7) e `tests/invalidos/test_erros_semanticos.py` (M1 a M6; M7 em `tests/invalidos/test_laco_infinito.py`). O resultado esperado de cada arquivo está documentado no comentário do topo.

### Estratégia de diagnóstico

O compilador adota a estratégia de **parar no primeiro erro** (*fail-fast*), sem recuperação. A escolha se justifica por quatro razões:

1. **Fases em pipeline.** Um erro léxico impede a geração dos tokens, um erro sintático impede a construção da AST e o interpretador só recebe ASTs válidas. Cada categoria de erro corresponde, portanto, à classe de linguagem que a fase reconhece: regular (lexer), livre de contexto (parser) e restrições sensíveis ao contexto (interpretador).
2. **Posição precisa.** No parser descendente recursivo preditivo, o erro é detectado no primeiro token que não pertence ao conjunto esperado pela produção em análise. Essa posição é a mais precisa possível, e a mensagem diz o que era esperado e o que foi encontrado.
3. **Cascata de erros.** Depois do primeiro erro o parser perde a sincronia com a gramática. Uma recuperação em modo pânico (descartar tokens até `;` ou `}`) produziria mensagens espúrias, o que prejudica justamente o aluno iniciante a quem a plataforma se destina.
4. **Atomicidade da execução.** A saída de `print` só é devolvida se o programa termina sem erro. Um programa inválido é rejeitado por inteiro, sem saída parcial.

A limitação aceita é que um programa com vários erros exige várias execuções. A alternativa estudada, o modo pânico, foi descartada por aumentar a complexidade do parser sem benefício didático nesta versão.

## Letra (g) — Suíte de testes e análise do uso de IA

### Suíte de testes

| Arquivo | Conteúdo |
|---|---|
| `tests/validos/test_lexer_valido.py` | tokens, palavras reservadas, operadores compostos, comentários de linha |
| `tests/validos/test_parser_valido.py` | precedência, associatividade, `while`, `for`, `if`/`else` |
| `tests/validos/test_ast.py` | AST de `1 + 2 * 3`, `(1 + 2) * 3` e `for` com as três cláusulas |
| `tests/validos/test_interpreter_valido.py` | tabela de símbolos, expressões, comandos, programa do enunciado |
| `tests/validos/test_lacos.py` | laço que não executa, que executa 1 vez e N vezes, atualização que altera a variável de controle, laços aninhados, programa vazio |
| `tests/invalidos/test_lexer_invalido.py`, `test_parser_invalido.py`, `test_interpreter_invalido.py` | rejeições por fase |
| `tests/invalidos/test_erros_lexicos.py`, `test_erros_sintaticos.py`, `test_erros_semanticos.py` | catálogo de erros da letra (f) |
| `tests/invalidos/test_laco_infinito.py` | `while` e `for` infinitos interrompidos por `max_iterations` |

Os casos de laço exigidos são: condição falsa na entrada (`while` e `for` não executam), execução uma vez, execução N vezes, `for` cuja atualização (`i = i + 2`, `i = i - 1`) ou cujo corpo altera a variável de controle e laço infinito com limite de iterações, que evita o travamento da suíte.

### Resposta à pergunta de pesquisa

*Em que etapas da construção de um compilador a IA generativa foi mais útil e onde ela introduziu erros que exigiram correção humana?*

A IA foi mais útil em tarefas estruturais e repetitivas: o esqueleto do lexer, uma função de parser por nível de precedência, as classes da AST, os rascunhos de testes e a formatação dos documentos. Ela errou principalmente onde a semântica de Python difere da semântica da MiniLang (tipos, igualdade, divisão) e onde a documentação e a implementação precisavam concordar com o enunciado. Em todos os casos, o erro foi descoberto por teste ou por comparação com a gramática, e não pela própria IA.

### Exemplos concretos de acertos e falhas

**Exemplo 1 (acerto): parser por níveis de precedência.** A IA sugeriu uma função por nível (`parse_comparison`, `parse_additive`, `parse_multiplicative`, `parse_unary`, `parse_primary`), cada uma com um laço sobre seus operadores. A sugestão foi aceita depois de comparada com a EBNF: a repetição `{ operador operando }` produz árvores associativas à esquerda (`10 - 4 - 3` vale `3`) e a chamada recursiva de `parse_unary` produz associatividade à direita. **Conceito:** precedência e associatividade são codificadas pela estrutura da gramática, e uma gramática sem recursão à esquerda permite análise descendente preditiva.

**Exemplo 2 (falha): `Literal(1) == Literal(True)`.** Na AST gerada, a igualdade padrão de `dataclass` comparava só os campos e, como `1 == True` em Python, os dois literais eram considerados iguais. Na MiniLang, inteiro e booleano são tipos distintos, e um teste da AST poderia passar com a árvore errada. *Reescrita:* `Literal` passou a definir `__eq__` e `__hash__` comparando também `type(value)`. **Conceito:** a AST representa os tipos da linguagem definida, e não herda a semântica da linguagem hospedeira.

**Exemplo 3 (falha): `bool` como subclasse de `int` e divisão `//`.** A primeira versão do interpretador usava `isinstance(valor, int)`, que é verdadeiro para `True`: `1 + true` seria aceito como `2` e `while (1)` poderia virar uma condição "verdadeira". Além disso, `-7 // 2` vale `-4` em Python, e a MiniLang adota truncamento em direção a zero (`-3`). *Reescrita:* `type_name` testa `bool` antes de `int`, as condições exigem `bool` exato e a função `int_division` trunca em direção a zero. **Conceito:** verificação de tipos na análise semântica e semântica operacional definida pela linguagem, e não herdada do hospedeiro.

**Exemplo 4 (falha): catálogo de erros que não correspondia ao parser.** Na primeira versão do catálogo (letra f), a IA previu a mensagem "esperado '{' após while(...)" para `while (x < 3) x = x + 1;`. Ao executar o programa, o parser o aceitou, porque a gramática do grupo define o corpo como `(bloco | comando)`. O erro estava em supor uma regra que a gramática do grupo não tem. *Reescrita:* o catálogo passou a conter apenas mensagens obtidas por execução real. Isso expôs uma divergência entre a gramática do grupo e o enunciado, que define o corpo do laço com chaves, e ela foi levada à decisão do grupo. **Conceito:** a linguagem aceita é exatamente a gerada pela gramática, de modo que qualquer afirmação sobre erros deve ser derivada dela e confirmada por execução.

### Fundamentação teórica

- **Expressões regulares, autômatos finitos e lexer.** Os tokens formam uma linguagem regular, reconhecida por um autômato finito determinístico que o lexer implementa de forma procedural (estados: inicial, identificador, inteiro, comentário, operador). Foi aplicada a leitura maximal (`<=` antes de `<`) e um estado de erro para `1x`. Foi descartada a geração automática do autômato por ferramenta, para manter a correspondência direta com a tabela de transições do relatório.
- **Gramática livre de contexto e análise descendente recursiva.** A EBNF não tem recursão à esquerda, e a precedência vem da divisão em níveis, o que permite análise preditiva com um token de lookahead e uma função por produção. Foi descartada a análise LR, que exigiria tabelas e uma ferramenta geradora, menos transparente num projeto didático.
- **Árvore sintática concreta e abstrata.** Parênteses, `;`, chaves e palavras-chave guiam o parser, mas não são necessários à execução. A precedência fica codificada na forma da árvore, e a AST preserva toda a informação de que o interpretador precisa.
- **Análise semântica e tabela de símbolos.** Foi adotada uma tabela de escopo único, implementada como dicionário (inserção e busca em O(1) médio), suficiente porque a MiniLang não tem funções nem escopo aninhado. Foi descartada a pilha de escopos, pois ela só se justificaria se esses recursos existissem.
- **Semântica operacional.** O `for` foi definido como inicialização, seguida de repetir (teste, corpo, atualização), e o `while` como repetir (teste, corpo). Como a terminação é indecidível em geral (problema da parada), a proteção contra laços infinitos é um limite prático de iterações, e não uma regra da linguagem.

### Conclusão

A IA acelerou o esqueleto do compilador e os rascunhos de teste, mas não substituiu a leitura da especificação. Seus erros eram plausíveis e passaram em testes que a própria IA gerou, até que casos de borda pensados a partir da definição formal (`1 == true`, `-7 / 2`, `while` sem chaves) os expuseram. A lição do grupo é escrever o teste a partir da gramática e da semântica definidas, e não a partir do código gerado.
