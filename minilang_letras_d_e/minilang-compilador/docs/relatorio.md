# Relatório final da Questão 01

## Pergunta orientadora

A IA foi mais útil na geração inicial de esqueletos, tabelas e casos repetitivos. Introduziu ou sugeriu erros em detalhes de precedência, classificação de tipos, validação de cláusulas do for e limites de execução. A correção humana foi essencial para fundamentar e testar cada decisão.

## Letra (a) — Definição formal da linguagem

### Alfabeto, gramática e exemplos

A linguagem MiniLang foi definida por meio de um alfabeto léxico, uma tabela de tokens, uma gramática EBNF, uma tabela de precedência e associatividade e cinco programas de exemplo. A gramática define atribuições, impressão, condicionais, blocos, `while` e `for`, além das regras para expressões aritméticas e relacionais.

A precedência foi organizada do menor para o maior nível: comparação, adição/subtração, multiplicação/divisão e operadores unários. Os parênteses da produção primária permitem alterar explicitamente essa ordem. A associatividade esquerda é obtida pelas repetições da EBNF, enquanto o operador unário é associativo à direita por sua chamada recursiva.

Os exemplos documentam pelo menos um programa válido e uma entrada inválida em cada categoria exigida: léxico, sintático e semântico. O laço mal formado também foi incluído para demonstrar que `for` requer obrigatoriamente inicialização, condição e atualização.

## Letra (b) — Análise léxica

### Justificativa formal

A análise léxica foi definida pelas expressões regulares dos tokens da MiniLang: `[0-9]+` para inteiros, `[A-Za-z_][A-Za-z0-9_]*` para identificadores e `//[^\n]*` para comentários de linha. Palavras reservadas são reconhecidas por correspondência exata entre uma cadeia já formada e o conjunto `{true, false, print, if, else, while, for}`. Operadores compostos são tratados antes dos operadores simples para que sequências como `<=`, `>=`, `==` e `!=` não sejam divididas em dois tokens incorretos.

Essas expressões regulares podem ser implementadas por um autômato finito determinístico com estados inicial, inteiro, identificador, comentário e operador. Os estados de inteiro e identificador são estados de aceitação; a leitura é maximal, isto é, o autômato permanece no estado enquanto o próximo caractere pertence à classe do token. Ao encontrar um caractere que não pertence à classe, o token é emitido sem perder esse caractere no processamento seguinte.

Se o token inteiro contém apenas dígitos, é emitido `INT`. Se o identificador é uma palavra reservada, é emitido o token correspondente; caso contrário, é emitido `IDENT`. A implementação em `src/lexer.py` representa essa construção de maneira procedural: o estado inicial examina o caractere atual, os laços consomem dígitos ou caracteres válidos de identificadores, os espaços são descartados e `//` inicia o estado de comentário até o fim da linha.

Essa justificativa usa a equivalência entre expressões regulares e autômatos finitos. Todo padrão utilizado possui uma representação regular, e a execução do analisador corresponde à aceitação desses padrões. Assim, o lexer não necessita de contexto sintático para classificar os tokens. Erros léxicos são detectados antes da análise sintática e incluem linha e coluna para diagnóstico. Foram testadas entradas válidas e inválidas, como `@`, `1x` e comentário não fechado ou não permitido.

## Letra (c) — Análise sintática

### Técnica adotada: descendente recursivo

O parser foi implementado em `src/parser.py` com a técnica descendente recursiva. Cada produção não terminal da gramática EBNF corresponde a um método: `parse_expression`, `parse_comparison`, `parse_additive`, `parse_multiplicative`, `parse_unary` e `parse_primary`. Os métodos correspondentes aos comandos verificam os tokens `PRINT`, `IF`, `WHILE`, `FOR`, `IDENT` e `LBRACE`, enquanto blocos são reconhecidos por `parse_body` e `parse_block_from_opening`.

Essa técnica é compatível com a gramática construída no item (a), pois ela não possui recursão à esquerda. Em particular, as produções repetitivas das operações são implementadas por laços `while`, enquanto os operadores unários usam recursão à direita em `parse_unary`. O token atual é analisado por inspeção direta e, após o reconhecimento de um símbolo terminal, o método `advance` avança a posição da entrada.

### Árvore sintática de `1 + 2 * 3`

A expressão é analisada com a árvore abaixo:

```text
+
├── 1
└── *
    ├── 2
    └── 3
```

### Árvore sintática de `(1 + 2) * 3`

Os parênteses fazem a adição tornar-se o operando esquerdo da multiplicação:

```text
*
├── +
│   ├── 1
│   └── 2
└── 3
```

As duas árvores são diferentes porque o primeiro caso aplica a precedência natural, na qual `*` liga os operandos `2` e `3` antes da soma com `1`. No segundo caso, `parse_primary` reconhece `(expressão)` e força a soma a ser calculada antes da multiplicação. Portanto, a posição dos parênteses altera diretamente a forma da árvore.

### Precedência e associatividade

A precedência é implementada pela separação das chamadas: `parse_comparison` chama `parse_additive`, que chama `parse_multiplicative`, que chama `parse_unary`, e esta chama `parse_primary`. Assim, multiplicação e divisão são processadas antes da adição e subtração, e estas são processadas antes da comparação.

Os operadores binários aditivos, multiplicativos e comparativos são associativos à esquerda. Por exemplo, `1 - 2 - 3` forma `(- (- 1 2) 3)`, pois cada repetição constrói um novo nó binário tendo o resultado anterior como operando esquerdo. Os operadores unários `+` e `-` são associativos à direita, pois `parse_unary` chama novamente `parse_unary` após consumir o operador.

### Reconhecimento de `while` e `for`

O comando `while` reconhece exatamente `WHILE`, `LPAREN`, uma expressão inteira, `RPAREN` e um corpo. O corpo pode ser um bloco ou um único comando. Seu nó da AST contém a condição e o corpo.

O comando `for` exige todas as cláusulas: `for (`, atribuição de inicialização, `;`, expressão de condição, `;`, atribuição de atualização e `)`. A árvore representa separadamente:

```text
For
├── inicialização: i = 0
├── condição: i < 5
├── atualização: i = i + 1
└── corpo
    └── Print(i)
```

As três partes são obrigatórias. Assim, uma entrada como `for (i = 0; i < 10) { ... }` é rejeitada ao faltar o segundo separador `;` e a cláusula de atualização. Laços com atualização vazia, condição vazia ou inicialização vazia também são rejeitados pela implementação atual.

### Rejeição das entradas inválidas

O parser lança `ParserError` com linha e coluna quando encontra uma construção incompatível com a gramática. Exemplos cobertos pelos testes são expressão incompleta como `x = (1 + ;`, parênteses não fechados, atribuição sem `;`, `for` sem cláusula de atualização, `for` sem `)` e bloco não fechado. A entrada `x = (1 + ;` é rejeitada em `parse_primary`, pois após o operador `+` o token encontrado é `SEMI`, que não inicia uma expressão primária.

### Comparação com uma técnica alternativa

Uma técnica alternativa seria o analisador LR, que constrói tabelas de análise a partir de gramáticas com mais expressividade e pode lidar com uma família maior de gramáticas. Sua vantagem é detectar diferentes conflitos e processar gramáticas maiores de forma eficiente. Porém, exige uma infraestrutura de estados e tabelas, muitas vezes gerada por ferramentas, o que torna a implementação menos transparente para um projeto didático inicial.

Os métodos descendentes recursivos foram escolhidos porque a gramática da MiniLang é pequena, estruturada e não possui recursão à esquerda. Essa decisão permite relacionar diretamente cada produção da EBNF a uma função e facilita a compreensão, demonstração e depuração dos resultados.


## Letra (d) — Árvore Sintática Abstrata (AST)

### Definição formal dos nós

A AST está definida em `src/ast_nodes.py` como classes `dataclass` imutáveis (`frozen=True`). Formalmente, ela é uma álgebra de termos com duas categorias sintáticas, expressões (*E*) e comandos (*S*):

```text
E ::= Literal(v)                    v ∈ ℤ ∪ {true, false}
    | Variable(nome)
    | Unary(op, E)                  op ∈ {+, -}
    | Binary(E, op, E)              op ∈ {+, -, *, /, <, >, <=, >=, ==, !=}

S ::= Assignment(nome, E)
    | Print(E)
    | Block([S, ..., S])
    | If(E, S, S | ⊥)
    | While(E, S)
    | For(Assignment, E, Assignment, S)

P ::= Program([S, ..., S])
```

| Nó | Campos | Origem na EBNF |
|---|---|---|
| `Literal` | `value: int \| bool` | `primaria → INT \| 'true' \| 'false'` |
| `Variable` | `name: str` | `primaria → IDENT` |
| `Unary` | `operator`, `operand` | `unaria → ('+' \| '-') unaria` |
| `Binary` | `left`, `operator`, `right` | `comparacao`, `aditiva`, `multiplicativa` |
| `Assignment` | `name`, `expression` | `atribuicao → IDENT '=' expressao` |
| `Print` | `expression` | `'print' '(' expressao ')' ';'` |
| `Block` | `statements` | `bloco → '{' comando* '}'` |
| `If` | `condition`, `then_branch`, `else_branch` (opcional) | `'if' '(' expressao ')' ... ['else' ...]` |
| `While` | `condition`, `body` | `'while' '(' expressao ')' (bloco \| comando)` |
| `For` | `initialization`, `condition`, `update`, `body` | `'for' '(' atribuicao ';' expressao ';' atribuicao ')' ...` |
| `Program` | `statements` | `programa → comando*` |

Os campos `initialization` e `update` do `For` são tipados como `Assignment` e nenhum deles admite `None`, o que reflete na própria estrutura de dados a regra de que o `for` da MiniLang não tem cláusulas vazias. O `else_branch` do `If` é o único campo opcional, porque o `else` é opcional na gramática.

O nó `Literal` redefine a igualdade: em Python `1 == True`, então `Literal(1) == Literal(True)` seria verdadeiro com a igualdade padrão da `dataclass`. Como inteiro e booleano são tipos distintos na MiniLang, a comparação passou a considerar também o tipo do valor.

O módulo também fornece `format_ast(nó)`, que gera a representação indentada da árvore usada neste relatório e nos testes.

### Diagrama da AST de um programa com laço

Programa:

```text
soma = 0;
for (i = 0; i < 3; i = i + 1) {
    soma = soma + i;
}
while (soma > 0) {
    print(soma);
    soma = soma - 2;
}
```

AST gerada por `format_ast(Parser(fonte).parse())`:

```text
Program
├── Assignment(soma)
│   └── Literal(0)
├── For
│   ├── inicialização: Assignment(i)
│   │   └── Literal(0)
│   ├── condição: Binary(<)
│   │   ├── Variable(i)
│   │   └── Literal(3)
│   ├── atualização: Assignment(i)
│   │   └── Binary(+)
│   │       ├── Variable(i)
│   │       └── Literal(1)
│   └── corpo: Block
│       └── Assignment(soma)
│           └── Binary(+)
│               ├── Variable(soma)
│               └── Variable(i)
└── While
    ├── condição: Binary(>)
    │   ├── Variable(soma)
    │   └── Literal(0)
    └── corpo: Block
        ├── Print
        │   └── Variable(soma)
        └── Assignment(soma)
            └── Binary(-)
                ├── Variable(soma)
                └── Literal(2)
```

Saída da execução: `3` e `1`.

### Árvore concreta × árvore abstrata

A árvore sintática concreta (árvore de derivação) tem um nó para cada não terminal usado na derivação e uma folha para cada token, inclusive os puramente sintáticos. Para a atribuição `x = (1 + 2) * 3;`, ela é:

```text
comando
├── atribuicao
│   ├── IDENT(x)
│   ├── '='
│   └── expressao
│       └── comparacao
│           └── aditiva
│               └── multiplicativa
│                   ├── unaria
│                   │   └── primaria
│                   │       ├── '('
│                   │       ├── expressao
│                   │       │   └── comparacao
│                   │       │       └── aditiva
│                   │       │           ├── multiplicativa → unaria → primaria → INT(1)
│                   │       │           ├── '+'
│                   │       │           └── multiplicativa → unaria → primaria → INT(2)
│                   │       └── ')'
│                   ├── '*'
│                   └── unaria → primaria → INT(3)
└── ';'
```

A AST correspondente é:

```text
Assignment(x)
└── Binary(*)
    ├── Binary(+)
    │   ├── Literal(1)
    │   └── Literal(2)
    └── Literal(3)
```

O que a AST elimina:

1. **Cadeias de produções unitárias** (`expressao → comparacao → aditiva → multiplicativa → unaria → primaria`). Esses não terminais existem na gramática apenas para codificar a precedência. Depois do parsing, a precedência já está representada pela relação pai/filho entre os nós `Binary`, então os níveis intermediários não carregam informação extra.
2. **Parênteses.** Eles servem para que o parser monte uma forma de árvore diferente. Na AST, `(1 + 2)` vira um `Binary(+)` filho do `Binary(*)`, e o agrupamento fica registrado nessa estrutura. Por isso `((((7))))` gera apenas `Literal(7)`.
3. **Delimitadores e palavras-chave** (`;`, `{`, `}`, `(`, `)`, `if`, `while`, `for`, `print`, `=`). A palavra-chave é representada pela classe do nó (`While`, `For`...). Os delimitadores só marcam fronteiras que a AST já representa como filhos distintos. No caso do `for`, os dois `;` são substituídos por campos nomeados (`initialization`, `condition`, `update`).
4. **Representação textual dos tokens.** `INT("42")` vira `Literal(42)` e `true` vira `Literal(True)`, já no domínio de valores do interpretador.

### Justificativa: a AST preserva a semântica

O interpretador (letra e) precisa de três informações: (i) qual operação executar, (ii) sobre quais operandos ou subcomandos e (iii) em que ordem. A AST guarda as três:

- **Operação:** a classe do nó (comandos) ou o campo `operator` (expressões).
- **Operandos/subcomandos:** os campos filhos, com nomes que distinguem papéis que na sintaxe concreta só a posição distinguia (condição × corpo, inicialização × atualização).
- **Ordem e agrupamento:** a ordem das listas `statements` mantém a sequência dos comandos. A forma das subárvores `Binary` mantém precedência e associatividade: `1 - 2 - 3` vira `Binary(Binary(1,-,2),-,3)`, e não `Binary(1,-,Binary(2,-,3))`.

Mais formalmente, a função de construção do parser é **injetiva no que diz respeito ao significado**: duas entradas só geram a mesma AST quando diferem apenas em elementos da lista acima (espaços, comentários, parênteses redundantes, escolha entre `{ c }` e `c` como corpo de laço/if). Nenhum desses elementos altera o valor ou o efeito do programa. Por outro lado, quaisquer duas entradas com significados diferentes produzem ASTs diferentes, porque diferem em operador, operando, ordem ou agrupamento, e tudo isso é preservado. Portanto, a avaliação definida sobre a AST coincide com a avaliação que se definiria sobre a árvore concreta.

Os testes em `tests/validos/test_ast.py` verificam isso na prática: a AST de `1 + 2 * 3` e de `(1 + 2) * 3`, a associatividade à esquerda, a eliminação de parênteses redundantes, os campos do `while` e do `for` e o `for` com as três cláusulas completas.

## Letra (e) — Interpretador e tabela de símbolos

### Arquitetura

O interpretador (`src/interpreter.py`) percorre a AST recursivamente (*tree-walking interpreter*). O método `execute_statement` despacha os comandos e `evaluate` despacha as expressões. As verificações semânticas são feitas no momento da avaliação, e qualquer violação gera uma subclasse de `SemanticError`:

| Exceção | Situação |
|---|---|
| `UndefinedVariableError` | leitura de variável que ainda não recebeu atribuição |
| `TypeMismatchError` | operando ou condição com tipo diferente do exigido |
| `DivisionByZeroError` | divisor avaliado como `0` |
| `IterationLimitError` | laço ultrapassou `max_iterations` (padrão 100 000) |

A saída de `print` fica acumulada em uma lista e só é devolvida se o programa terminar sem erro. Assim, um programa inválido é rejeitado por inteiro e não gera saída parcial.

### Tabela de símbolos

**Estrutura.** Classe `SymbolTable`, com um dicionário Python (tabela hash) `nome → Symbol(nome, valor)`. O tipo (`int` ou `bool`) é derivado do valor armazenado pela propriedade `Symbol.type`.

**Escopo.** Único e global. A MiniLang não tem funções nem escopo aninhado (estão fora do escopo do projeto), então blocos e laços não criam níveis novos. Por isso a variável de controle de um `for` continua definida depois do laço (`for (i = 0; i < 4; i = i + 1) {} print(i);` imprime `4`).

**Operações:**

| Operação | Comportamento | Custo médio |
|---|---|---|
| `insert(nome, valor)` | cria a entrada se ela não existe; caso contrário, atualiza o valor | O(1) |
| `lookup(nome)` | devolve o `Symbol`; lança `UndefinedVariableError` se o nome não existe | O(1) |
| `contains(nome)` | teste de pertinência sem lançar erro | O(1) |
| `snapshot()` | cópia `nome → valor` para testes e depuração | O(n) |

**Suficiência.** As verificações semânticas exigidas pelo projeto são: variável não definida, tipo incompatível, condição não booleana, divisão por zero e variável de controle de laço não definida. Todas dependem só de saber, em cada ponto da execução, (a) se um nome já foi definido e (b) qual o valor e o tipo atuais dele. `lookup` responde a (a) e (b) e `insert` mantém essas informações atualizadas a cada atribuição. Como não há escopos, funções nem tipos compostos, não é preciso guardar nível de escopo, assinatura nem endereço. A MiniLang tem tipagem dinâmica: uma variável pode trocar de tipo em nova atribuição (`x = 1; x = true;`), e o tipo é verificado no **uso**, não na declaração.

### Semântica operacional

Usamos semântica operacional de passo grande (*big-step*). O estado σ é uma função parcial `Nome ⇀ Valor`, com `Valor = ℤ ∪ 𝔹`. `⟨e, σ⟩ ⇓ v` significa "a expressão e, no estado σ, avalia para v". `⟨s, σ⟩ ⇓ σ'` significa "o comando s, a partir de σ, termina no estado σ'" (a saída de `print` é tratada como efeito, acrescentado a uma lista). Quando nenhuma regra se aplica, a execução fica presa e isso é reportado como erro semântico.

**Expressões**

```text
(Lit)     ⟨Literal(v), σ⟩ ⇓ v

(Var)     x ∈ dom(σ)
          ─────────────────────
          ⟨Variable(x), σ⟩ ⇓ σ(x)               se x ∉ dom(σ): UndefinedVariableError

(Neg)     ⟨e, σ⟩ ⇓ n    n ∈ ℤ
          ─────────────────────
          ⟨Unary(-, e), σ⟩ ⇓ −n                  (+e ⇓ n; se n ∈ 𝔹: TypeMismatchError)

(Arit)    ⟨e1, σ⟩ ⇓ n1   ⟨e2, σ⟩ ⇓ n2   n1, n2 ∈ ℤ   op ∈ {+, −, *}
          ─────────────────────────────────────────────
          ⟨Binary(e1, op, e2), σ⟩ ⇓ n1 op n2

(Div)     ⟨e1, σ⟩ ⇓ n1   ⟨e2, σ⟩ ⇓ n2   n1, n2 ∈ ℤ   n2 ≠ 0
          ─────────────────────────────────────────────
          ⟨Binary(e1, /, e2), σ⟩ ⇓ trunc(n1 / n2)    se n2 = 0: DivisionByZeroError

(Ord)     ⟨e1, σ⟩ ⇓ n1   ⟨e2, σ⟩ ⇓ n2   n1, n2 ∈ ℤ   op ∈ {<, >, <=, >=}
          ─────────────────────────────────────────────
          ⟨Binary(e1, op, e2), σ⟩ ⇓ (n1 op n2) ∈ 𝔹

(Igual)   ⟨e1, σ⟩ ⇓ v1   ⟨e2, σ⟩ ⇓ v2   tipo(v1) = tipo(v2)   op ∈ {==, !=}
          ─────────────────────────────────────────────
          ⟨Binary(e1, op, e2), σ⟩ ⇓ (v1 op v2) ∈ 𝔹
```

Os operandos são avaliados da esquerda para a direita. Em todas as regras com tipo exigido, um operando de outro tipo gera `TypeMismatchError`. A divisão trunca em direção a zero (`-7 / 2 = -3`), como em C e Java. Isso foi necessário porque o `//` do Python arredonda para baixo (`-7 // 2 = -4`).

**Comandos**

```text
(Atrib)   ⟨e, σ⟩ ⇓ v
          ──────────────────────────────
          ⟨Assignment(x, e), σ⟩ ⇓ σ[x ↦ v]

(Print)   ⟨e, σ⟩ ⇓ v
          ──────────────────────────────
          ⟨Print(e), σ⟩ ⇓ σ               efeito: acrescenta texto(v) à saída
                                           (true/false para 𝔹, decimal para ℤ)

(Bloco)   ⟨s1, σ0⟩ ⇓ σ1  …  ⟨sn, σn−1⟩ ⇓ σn
          ──────────────────────────────
          ⟨Block([s1…sn]), σ0⟩ ⇓ σn        (Block([]) não altera σ; Program é análogo)

(If-V)    ⟨c, σ⟩ ⇓ true    ⟨s1, σ⟩ ⇓ σ'
          ──────────────────────────────
          ⟨If(c, s1, s2), σ⟩ ⇓ σ'

(If-F)    ⟨c, σ⟩ ⇓ false   ⟨s2, σ⟩ ⇓ σ'           (se s2 = ⊥: σ' = σ)
          ──────────────────────────────
          ⟨If(c, s1, s2), σ⟩ ⇓ σ'

(While-F) ⟨c, σ⟩ ⇓ false
          ──────────────────────────────
          ⟨While(c, s), σ⟩ ⇓ σ

(While-V) ⟨c, σ⟩ ⇓ true   ⟨s, σ⟩ ⇓ σ'   ⟨While(c, s), σ'⟩ ⇓ σ''
          ──────────────────────────────
          ⟨While(c, s), σ⟩ ⇓ σ''

(For)     ⟨init, σ⟩ ⇓ σ0    ⟨While(c, Block([s, upd])), σ0⟩ ⇓ σ'
          ──────────────────────────────
          ⟨For(init, c, upd, s), σ⟩ ⇓ σ'
```

Em `If`, `While` e `For`, se a condição avalia para um inteiro, nenhuma das regras se aplica e o resultado é `TypeMismatchError` ("condição do while deve ser bool").

A regra (For) define o `for` pela sua tradução em `while`: **executa a inicialização uma única vez, testa a condição, executa o corpo, executa a atualização e repete a partir do teste.** Se a condição já é falsa na entrada, o corpo e a atualização não executam nenhuma vez, mas a inicialização sim (`for (i = 5; i < 3; ...) {} print(i);` imprime `5`). Na implementação (`execute_for`), essa equivalência é seguida diretamente, sem criar o nó `While` intermediário.

**Limite de iterações.** As regras (While-V) e (For) podem não ter derivação finita (laço infinito). Como a terminação é indecidível em geral (problema da parada), o interpretador conta as iterações de cada laço e lança `IterationLimitError` quando a contagem passa de `max_iterations`. Isso é uma proteção de execução, não uma regra da linguagem, e permite testar laços infinitos sem travar a suíte.

### Justificativa: executa exatamente os válidos e rejeita os inválidos

Chamamos de **válido** um programa que (1) é aceito pelo lexer e pelo parser (letras b e c) e (2) cuja execução a partir do estado vazio σ = ∅ tem uma derivação finita pelas regras acima. Ou seja, ele nunca lê variável indefinida, nunca aplica operador a tipo errado, nunca divide por zero e todo laço termina.

1. **Correspondência entre regras e código.** Cada regra corresponde a um ramo de `execute_statement` / `evaluate`, e cada premissa de tipo corresponde a uma verificação explícita (`require_int`, `evaluate_condition`, comparação de `type_name` em `==`/`!=`, `right == 0`, `lookup`). O interpretador não tem nenhum ramo de "recuperação" que continue a execução depois de uma premissa falhar.
2. **Válido ⇒ executa.** Por indução estrutural na AST: se existe uma derivação para o nó, as premissas valem, então nenhuma verificação lança exceção e o código calcula o mesmo valor/estado que a conclusão da regra. Para `While` e `For`, a indução é sobre o número de iterações, que é finito por hipótese (e menor que o limite configurado).
3. **Inválido ⇒ rejeita.** Se um programa não tem derivação, existe uma primeira premissa que falha na ordem de avaliação (esquerda para a direita, comando a comando). Essa premissa é uma das verificações acima, que lança `SemanticError` exatamente nesse ponto. Programas léxica ou sintaticamente inválidos nem chegam ao interpretador, porque o `Parser` lança `LexerError`/`ParserError` antes.
4. **Tipos do domínio.** Como `bool` é subclasse de `int` em Python, a função `type_name` testa `bool` antes de `int`. Sem isso, `1 + true` seria aceito e calculado como `2`, o que violaria a regra (Arit).

Casos de laço exigidos pelo enunciado:

| Programa | Resultado |
|---|---|
| `x = 5; while (x) { x = x - 1; }` | `TypeMismatchError`: condição do while deve ser bool, mas resultou em int |
| `for (i = 0; i + 1; i = i + 1) { }` | `TypeMismatchError`: condição do for deve ser bool |
| `while (k < 10) { k = k + 1; }` | `UndefinedVariableError`: variável 'k' não definida |
| `for (i = 0; j < 10; i = i + 1) { }` | `UndefinedVariableError`: variável 'j' não definida |
| `for (i = 0; i < 10; i = i + passo) { }` | `UndefinedVariableError`: variável 'passo' não definida |
| `while (true) { }` com `max_iterations=1000` | `IterationLimitError` |

Os testes ficam em `tests/validos/test_interpreter_valido.py` (programas válidos, incluindo o programa do enunciado, `exemplos/programa_valido.ml`, laços que executam 0, 1 e N vezes, e `for` cuja atualização ou corpo altera a variável de controle) e em `tests/invalidos/test_interpreter_invalido.py` (cada erro semântico acima).
