# Relatório final da Questão 01

## Pergunta de pesquisa

**Em que etapas da construção de um compilador a IA generativa foi mais útil e onde introduziu erros que exigiram correção humana?**

A IA acelerou tarefas estruturais e repetitivas, como esboços do lexer, funções do parser por precedência, classes da AST, testes e formatação. Foi menos confiável em detalhes que dependem da semântica exata da MiniLang e da correspondência entre gramática, implementação e diagnóstico. A validação humana e os testes derivados da especificação foram decisivos.

## Decisões de implementação

**Definição e análise léxica (a–b).** A MiniLang usa inteiros, booleanos, identificadores ASCII, palavras reservadas, operadores aritméticos e relacionais, comandos e comentários `//`. Inteiros seguem `[0-9]+`; identificadores, `[A-Za-z_][A-Za-z0-9_]*`. Essas linguagens regulares são reconhecidas por estados finitos implementados proceduralmente pelo lexer. A leitura maximal forma identificadores e números completos, verifica palavras reservadas e reconhece operadores de dois caracteres (`<=`, `>=`, `==`, `!=`) antes dos simples. Entradas como `@`, `1x` e `/*` são rejeitadas na análise léxica.

**Análise sintática (c).** Foi adotado parser descendente recursivo, sem recursão à esquerda, com uma função por nível: comparação, adição, multiplicação, unários e primários. A hierarquia das chamadas estabelece a precedência; laços de repetição encadeiam operadores binários à esquerda e a recursão de unários associa à direita. Assim, `1 + 2 * 3` forma `+(1, *(2, 3))`, enquanto `(1 + 2) * 3` forma `*(+(1, 2), 3)`. Os parênteses mudam o agrupamento. A técnica LR foi considerada, mas descartada por exigir tabelas e infraestrutura desnecessárias para esta gramática pequena.

O parser reconhece `while (condição) corpo` e exige no `for` as três cláusulas: `for (inicialização; condição; atualização) corpo`. Uma atualização ausente, como em `for (i = 0; i < 10) { ... }`, produz erro sintático com posição. A AST guarda a estrutura relevante do laço:

```text
For
├── inicialização: Assignment(i = 0)
├── condição: Binary(<)
├── atualização: Assignment(i = i + 1)
└── corpo: Block
```

**AST e interpretação (d–e).** A AST contém nós imutáveis para literais, variáveis, operações, atribuições, impressão, blocos, condicionais, `While`, `For` e programa. Ela elimina delimitadores e produções intermediárias, mas preserva operação, operandos, ordem, agrupamento e os campos distintos do `for`; por isso mantém a semântica necessária à execução.

O interpretador percorre a AST. A tabela de símbolos é um dicionário de escopo único, com `insert` para criar/atualizar valores e `lookup` para buscar ou reportar variável indefinida. Isso é suficiente porque a MiniLang não tem funções nem escopos aninhados. Aritmética e relações de ordem exigem inteiros; condições exigem booleanos; igualdade requer operandos do mesmo tipo; divisão por zero gera erro. O `while` testa e executa o corpo repetidamente. O `for` executa inicialização uma vez e repete teste, corpo e atualização. Um limite de iterações interrompe laços que não terminam.

## Diagnóstico e testes (f–g)

O compilador para no primeiro erro: o lexer valida tokens, o parser valida a estrutura e o interpretador verifica regras dependentes de valores e tipos. As mensagens léxicas e sintáticas indicam posição; erros semânticos identificam a regra violada. A escolha evita diagnósticos em cascata e impede interpretar uma AST inválida.

| Categoria | Exemplos cobertos | Causa |
|---|---|---|
| Léxico | `@`; `1x`; `/* aberto` | símbolo fora do alfabeto; número mal formado; comentário de bloco não permitido |
| Sintaxe | `x = (1 + ;`; `for (i = 0; i < 10) {}`; bloco sem `}` | expressão incompleta; cláusula obrigatória ausente; delimitador não fechado |
| Semântica | `print(z);`; `x = 5 / 0;`; `while (1) {}` | variável indefinida; divisor zero; condição não booleana |

A suíte também verifica laços que não executam, executam uma vez e executam N vezes; atualização crescente/decrescente e alteração do controle pelo corpo; laços aninhados; e `while`/`for` infinitos interrompidos pelo limite. O resultado de validação desta versão foi **132 testes aprovados**. O teste limitado evita travar a suíte e confirma que um laço que termina exatamente no limite ainda é aceito.

## Uso crítico da IA

1. **Sugestão aproveitada: precedência do parser.** A separação em `parse_comparison`, `parse_additive`, `parse_multiplicative`, `parse_unary` e `parse_primary` foi mantida após comparação com a EBNF. Ela gera a árvore esperada para `1 + 2 * 3` e associatividade à esquerda para `10 - 4 - 3`. O conceito aplicado foi codificar precedência e associatividade na gramática.
2. **Falha corrigida: igualdade da AST.** A igualdade padrão de `dataclass` tratava `Literal(1)` e `Literal(True)` como iguais porque Python considera `1 == True`. A classe foi ajustada para comparar também o tipo. Assim, a representação respeita os tipos distintos da MiniLang, não as conveniências da linguagem hospedeira.
3. **Falha corrigida: tipos e divisão.** `bool` é subclasse de `int` em Python, e `-7 // 2` resulta em `-4`; na MiniLang, booleanos não podem ser operandos aritméticos e a divisão trunca em direção a zero (`-3`). O interpretador passou a distinguir os tipos e usar divisão própria. A correção aplicou verificação semântica e definiu explicitamente a semântica operacional.
4. **Falha corrigida: diagnóstico incompatível com a gramática.** Uma sugestão classificava `while (x < 3) x = x + 1;` como inválido por não ter chaves. O parser aceitava essa forma porque a EBNF também permite um comando simples como corpo. O catálogo foi ajustado para refletir o comportamento observado. O caso mostrou que mensagens de erro precisam ser derivadas da gramática implementada e confirmadas por execução.

A equipe usou GitHub Copilot e Claude (Opus 5.5 para d–e; Sonnet 5.5 para f–g) como apoio a código, testes e documentação. As sugestões foram confrontadas com a EBNF e com os testes; a IA não substituiu a autoria intelectual, as decisões nem a revisão dos responsáveis. A principal conclusão é que a IA ajuda a produzir um primeiro esqueleto, mas não garante correção conceitual: testes de borda e conceitos de linguagens formais foram necessários para detectar e explicar as falhas.
