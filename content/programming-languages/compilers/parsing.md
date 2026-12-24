---
id: programming-languages/compilers/parsing
title: Parsing
summary: Recovering the structure of a program from its tokens, top-down with recursive descent and bottom-up with shift and reduce moves.
prerequisites: [programming-languages/compilers/lexical-analysis, theory-of-computation/automata-and-languages/context-free-grammars]
tags: [compilers, grammars, parsing]
aliases: [analisi sintattica, parser, syntax analysis]
references:
  - title: "LR parser"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/LR_parser
    license: CC-BY-SA-4.0
    note: Checked shift and reduce moves, items and states, the action and goto tables, conflicts, linear time and the comparison with top-down parsers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [scanner](lexical-analysis.md) delivers a flat row of tokens, such as `8 - 2 * 3`. The meaning is not flat: the product belongs together, and the difference is taken afterwards. A parser finds this hidden shape and hands it on as a tree. If there is none, it reports a syntax error.

A [context-free grammar](../../theory-of-computation/automata-and-languages/context-free-grammars.md) says which shapes are allowed, but it is written for generating strings. Parsing runs it in the other direction: the string is given, the tree is wanted. There are two natural ways to build a tree. **Top-down**, one starts from the root, "I am looking for an expression", and predicts which rule comes next. **Bottom-up**, one starts from the leaves and joins neighbouring pieces when they form the right-hand side of a rule. Both kinds of parser below read the tokens once from left to right, and never go back.

## The grammar and the tree

The example grammar has numbers $n$, differences and products:

$$
E \to E - T \mid T, \qquad T \to T * n \mid n .
$$

It is unambiguous. A product is formed inside a $T$, so `*` binds more tightly. The left recursion $E \to E - T$ groups $8 - 5 - 1$ as $(8 - 5) - 1 = 2$. Grouping to the right would give $8 - (5 - 1) = 4$, which is wrong.

The **parse tree** contains a node for every rule used. Later stages want less: chains such as $E \to T \to n$ say nothing new. Parsers therefore usually produce an **abstract syntax tree**, which keeps the operators and their operands. For $8 - 2 * 3$ it is `('-', 8, ('*', 2, 3))`.

## Top-down: recursive descent

Write one function for each variable of the grammar. The function for $A$ must read, from the current position, a string derived from $A$, and return its tree. Its body follows the rules: for a variable call the corresponding function, for a terminal check that the next token is the expected one. When several rules are available, choose by looking at the next token.

The grammar above cannot be used directly. The function for $E$, trying $E \to E - T$, would first call itself without having read anything, and so on for ever. This is the problem of **left recursion**. The cure is to describe the same strings differently. Unfolding $E \to E - T \mid T$ shows that an $E$ is one $T$ followed by any number of pieces $-\,T$, and that is a loop:

```python
def parse(tokens):
    pos = 0
    tokens = tokens + ["$"]                      # end marker

    def advance():
        nonlocal pos
        pos += 1
        return tokens[pos - 1]

    def expression():
        tree = term()
        while tokens[pos] == "-":
            advance()
            tree = ("-", tree, term())           # old tree goes to the left
        return tree

    def term():
        tree = factor()
        while tokens[pos] == "*":
            advance()
            tree = ("*", tree, factor())
        return tree

    def factor():
        if tokens[pos] == "(":
            advance()
            tree = expression()
            if advance() != ")":
                raise SyntaxError(f"expected ) at token {pos}")
            return tree
        if not tokens[pos].isdigit():
            raise SyntaxError(f"expected a number at token {pos + 1}")
        return int(advance())

    tree = expression()
    if tokens[pos] != "$":
        raise SyntaxError(f"unexpected {tokens[pos]} at token {pos + 1}")
    return tree

for text in ["8 - 2 * 3", "8 - 5 - 1", "( 8 - 2 ) * 3", "8 - * 3"]:
    try:
        print(parse(text.split()))
    except SyntaxError as e:
        print("error:", e)
```

```output
('-', 8, ('*', 2, 3))
('-', ('-', 8, 5), 1)
('*', ('-', 8, 2), 3)
error: expected a number at token 3
```

Brackets were added at no cost: `factor` calls `expression`, and the call stack of Python remembers the pending work, as the stack of a [pushdown automaton](../../theory-of-computation/automata-and-languages/pushdown-automata.md) would. The grouping to the left comes from the line that places the old tree on the left.

**When is one token enough?** For a string $\alpha$ of grammar symbols let $\text{FIRST}(\alpha)$ be the set of tokens that can begin a string derived from $\alpha$. If a variable has the rules $A \to \alpha \mid \beta$, neither of which can give the empty string, the next token decides between them exactly when $\text{FIRST}(\alpha)$ and $\text{FIRST}(\beta)$ are disjoint. If $\alpha$ can give the empty string, then the tokens that may *follow* an $A$ must also be kept out of $\text{FIRST}(\beta)$, since seeing one of them may mean that $A$ is empty. At most one alternative may be able to vanish. Grammars that meet these conditions are called LL(1). In them the prediction is forced at every step, so the parser finds the tree if there is one.

The parser also takes linear time. Charge each call that reads something to the first token it reads. The calls charged to one token are nested inside each other, and without left recursion no function occurs twice among them, so their number is bounded by the number of variables. A call that reads nothing contains only a bounded number of further calls, for the same reason.

## Bottom-up: shift and reduce

A bottom-up parser keeps a stack of trees that are already complete. It has two moves. **Shift** takes the next token and pushes it as a tree with one node. **Reduce** by a rule $A \to \beta$ is possible when the roots at the top of the stack spell $\beta$: those trees are removed and become the children of a new root $A$. The input is accepted when it has been read entirely and one tree with root $E$ is left.

![The ten moves of the bottom-up parser on 8 - 2 * 3. Each panel shows the stack after the move, as a row of trees with their roots shaded; tokens not yet read have no circle.](../../../figures/programming-languages/compilers/shift-reduce-forest.svg)

Five tokens are shifted, and the five reductions correspond to the five inner nodes of the final tree. Read the roots followed by the unread tokens, going backwards from the last panel to the start, and write $n$ for each number:

$$
E \Rightarrow E - T \Rightarrow E - T * n \Rightarrow E - n * n \Rightarrow T - n * n \Rightarrow n - n * n .
$$

This is a derivation that replaces the *rightmost* variable each time. The parser discovers it in reverse. That gives the name of the method, LR: reading from the left, rightmost derivation.

The difficulty is knowing when to reduce. After move 6 the stack reads $E - T$, which is the right-hand side of a rule. Reducing now would give $E$, followed by `* 3`, and no rule has a $*$ after an $E$. The parser would be stuck. Because the next token is `*`, it must shift instead.

## A table that decides

The parser cannot reread its whole stack at each step. It uses a finite automaton that reads the stack from the bottom, and stores its state next to each tree. A state records which rules may be in progress and how far each has got, written with a dot. For our grammar there are eight states. Here are those reached after the given stack contents:

| State | Stack ends in | In progress | Move |
|---|---|---|---|
| 0 | nothing | $E \to \cdot E - T$, $E \to \cdot T$, $T \to \cdot T * n$, $T \to \cdot n$ | shift $n$ |
| 1 | $E$ | $E \to E \cdot - T$ | shift $-$; at the end, accept |
| 2 | first $T$ | $E \to T \cdot$, $T \to T \cdot * n$ | shift $*$; before $-$ or the end, reduce by $E \to T$ |
| 3 | $n$ | $T \to n \cdot$ | before $-$, $*$ or the end, reduce |
| 4 | $E -$ | $E \to E - \cdot T$, $T \to \cdot T * n$, $T \to \cdot n$ | shift $n$ |
| 5 | $T *$ | $T \to T * \cdot n$ | shift $n$ |
| 6 | $E - T$ | $E \to E - T \cdot$, $T \to T \cdot * n$ | shift $*$; before $-$ or the end, reduce by $E \to E - T$ |
| 7 | $T * n$ | $T \to T * n \cdot$ | before $-$, $*$ or the end, reduce |

A dot at the end means that the rule is complete. In state 6 two continuations are open, and the next token separates them: an $E$ can only be followed by $-$ or by the end of the input, never by $*$. In every other combination, such as $n$ arriving in state 1, there is a syntax error. After a reduction the parser returns to the state below the removed trees and moves from there with the new root. For instance, after $T \to n$ on top of state 4 it goes to state 6.

The number of moves is again linear. Each token is shifted once, and each reduction creates one inner node of the parse tree. For this grammar an input with $k$ numbers and $m$ minus signs has $k$ nodes labelled $T$, one for each number, and $m + 1$ labelled $E$. Since $m \le k - 1$, there are at most $2k$ reductions. In the example $k = 3$ and $m = 1$, which gives the five we counted.

Tables of this kind are produced by programs called parser generators, such as Yacc and Bison. When the generator finds a table cell that asks for two different moves, it reports a **conflict**: shift/reduce, or reduce/reduce between two rules. An ambiguous grammar always produces one, since the table never offers a choice and so cannot account for two trees. The converse is false: some unambiguous grammars also have conflicts, because one token of lookahead does not suffice, or because the generator merges states to keep the table small.

## A classic conflict

Many languages have the rules "statement → if c then statement" and "statement → if c then statement else statement". Consider

```text
if a then if b then s1 else s2
```

The `else` could belong to either `if`. When it arrives, a bottom-up parser could reduce the inner `if` without an `else`, or shift the `else` and attach it to the inner one. This is a shift/reduce conflict caused by real ambiguity. The usual convention chooses the shift, so an `else` belongs to the nearest `if` that is still free.

## Which method to use

With one token of lookahead and full tables, LR parsers accept every LL(1) grammar and many others (a theorem we do not prove), because they postpone the decision: a rule is chosen after its whole right-hand side has been seen, not at its first token. They also handle left recursion directly, as our example shows. In return the table is hard to read, and a conflict message requires an understanding of the states. Recursive descent is easy to write and to debug, and an error message can say what was expected at that point of the program.

## Common mistakes

**Translating a left-recursive rule word for word.** A function that calls itself first, at the same position, never ends. Use a loop.

**Repairing the recursion the wrong way round.** The rule $E \to T - E \mid T$ removes the left recursion and generates the same strings, but it groups $8 - 5 - 1$ as $8 - (5 - 1)$. The set of accepted texts is right and the values are wrong, so a test that only checks acceptance does not notice.

**Reducing as soon as possible.** A right-hand side on top of the stack is not enough, as move 7 showed. The reduction must also leave something that can be continued.

**Expecting the grammar to check everything.** That a variable is declared before use is not expressed by the context-free grammars of ordinary languages. It is checked on the finished tree, together with the [types](../language-concepts/type-systems.md).

## Where this leads

The tree is the input of all that follows. A later stage walks over it and emits simple intermediate instructions, which [code optimisation](code-optimisation.md) improves. The theory behind the two methods is that of pushdown automata: LL(1) and LR parsers are deterministic ones, with trees and states on the stack in place of plain symbols.
