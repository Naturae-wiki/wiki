---
id: theory-of-computation/automata-and-languages/context-free-grammars
title: Context-free grammars
summary: Rewriting rules that generate nested structure, with parse trees and ambiguity.
prerequisites: [theory-of-computation/automata-and-languages/formal-languages, discrete-mathematics/graph-theory/trees]
tags: [formal-languages, grammars, theory-of-computation]
aliases: [grammatiche libere dal contesto, grammatiche context-free, alberi sintattici]
references:
  - title: "Context-free grammar"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Context-free_grammar
    license: CC-BY-SA-4.0
    note: Checked the definition as a 4-tuple, derivations, parse trees, ambiguity, closure properties and which questions about grammars are undecidable.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An arithmetic expression can contain a smaller expression in brackets, which can contain a smaller one still, to any depth. A sentence can contain another sentence, and a block of a program can contain other blocks. A context-free grammar describes such structures by saying what a thing may be made of, where the parts may be things of the same kind. "An expression is a number, or two expressions with a plus sign between them." Read as a definition this is recursive; read as an instruction it generates strings, by replacing the word "expression" again and again until only symbols are left. The replacement also leaves a record, a tree, which says how the string is put together.

## Definition

A **context-free grammar** is a quadruple $G = (V, \Sigma, R, S)$ where

- $V$ is a finite set of **variables** (or nonterminals), such as $S$ or $E$;
- $\Sigma$ is an [alphabet](formal-languages.md) disjoint from $V$, whose symbols are called **terminals**;
- $R$ is a finite set of **rules** $A \to \beta$ with $A \in V$ and $\beta \in (V \cup \Sigma)^*$;
- $S \in V$ is the start variable.

The right-hand side $\beta$ may be the empty string $\varepsilon$. Several rules for one variable are abbreviated with a bar: $S \to aSb \mid \varepsilon$ stands for two rules.

If $A \to \beta$ is a rule, then $\alpha A \gamma \Rightarrow \alpha\beta\gamma$ for any strings $\alpha, \gamma$ of variables and terminals. This is one **derivation step**. We write $\Rightarrow^*$ for zero or more steps. The language of the grammar is the set of terminal strings that can be reached from the start:

$$
L(G) = \{w \in \Sigma^* : S \Rightarrow^* w\} .
$$

A language is **context-free** if some context-free grammar generates it. The name refers to the left-hand side of a rule, which is a single variable: $A$ may be replaced by $\beta$ whatever stands around it.

**A first example.** With $S \to aSb \mid \varepsilon$ one derivation is $S \Rightarrow aSb \Rightarrow aaSbb \Rightarrow aabb$. After $k$ uses of the first rule the string is $a^kSb^k$, and the second rule ends the derivation. So the language is exactly $\{a^nb^n : n \ge 0\}$, which no [finite automaton](finite-automata.md) recognises.

## A grammar proved correct: balanced brackets

To show that a grammar generates a given language one needs two inclusions: everything derived is in the language, and everything in the language can be derived. Take $S \to (S)S \mid \varepsilon$. Call a string of brackets *balanced* if it has as many opening as closing brackets and no prefix has more closing than opening ones.

*Every derived string is balanced.* Use induction on the number of steps. A derivation of length 1 gives $\varepsilon$, which is balanced. A longer one starts with $S \Rightarrow (S)S$ and gives $w = (u)v$, where $u$ and $v$ have shorter derivations and are balanced by hypothesis. The totals in $w$ agree. Every non-empty prefix of $(u$ has at least one more opening than closing bracket, at $(u)$ the numbers are equal, and after that the prefixes of $v$ never go below zero.

*Every balanced string can be derived.* Use induction on the length. For $\varepsilon$ take the second rule. Otherwise $w$ begins with an opening bracket. Let $c_i$ be the number of opening minus closing brackets among the first $i$ symbols. It starts at $c_1 = 1$, ends at 0 and changes by 1 at each step. Cut $w$ where it returns to 0 for the first time: $w = (u)v$. Between those two brackets $c_i \ge 1$, so $u$ is balanced, and since $c_i = 0$ at the cut, $v$ is balanced too. Both are shorter than $w$, so both can be derived from $S$, and $S \Rightarrow (S)S \Rightarrow^* (u)v$. $\blacksquare$

On `(())()` the first return to zero is after four symbols, so $u$ is `()` and $v$ is `()`.

## Parse trees

A derivation contains accidental information: when two variables are present, it does not matter which is replaced first. The **parse tree** keeps only what matters. It is a [rooted tree](../../discrete-mathematics/graph-theory/trees.md) with ordered children. The root is labelled $S$. An inner node labelled $A$ whose children read $X_1, \dots, X_k$ from left to right corresponds to a rule $A \to X_1 \cdots X_k$. Leaves are terminals (or $\varepsilon$), and read from left to right they give the derived string.

A **leftmost derivation** replaces the leftmost variable at every step. Each parse tree corresponds to exactly one leftmost derivation: visit the tree from the root, always expanding the leftmost variable not yet expanded, with the rule that the tree shows at that node. Conversely the derivation fixes the rule at each node. So counting parse trees and counting leftmost derivations is the same thing.

## Ambiguity

A grammar is **ambiguous** if some string has more than one parse tree. The natural grammar for sums and products is

$$
E \to E + E \mid E * E \mid n ,
$$

where $n$ stands for any number. The string $2 + 3 * 4$ has two trees. In the first the last operation performed is the sum, and the value is 14; in the second it is the product, and the value is 20. The string is legal either way, but its meaning depends on the tree.

![The two parse trees of 2+3*4 in the ambiguous grammar, with the value of each subexpression beside its node. In (a) the product is a part of the sum; in (b) the sum is a part of the product. Both trees have the same leaves in the same order.](../../../figures/theory-of-computation/automata-and-languages/two-parse-trees.svg)

The usual repair gives each level of priority its own variable:

$$
E \to E + T \mid T, \qquad T \to T * F \mid F, \qquad F \to (E) \mid n .
$$

An expression is a sum of terms, a term is a product of factors, and a factor is a number or a bracketed expression. Now in $2 + 3 * 4$ the product must be formed inside a $T$. The other reading needs brackets: a sum can appear inside a product only through $F \to (E)$. The left recursion $E \to E + T$ also decides that $8 + 5 + 1$ is grouped as $(8 + 5) + 1$; for subtraction this grouping matters.

The program counts the parse trees of $n + n + \dots + n$ in the two grammars, by trying every way of splitting the string among the symbols of a rule. It assumes that no rule has an empty right-hand side, so each symbol covers at least one letter.

```python
from functools import lru_cache

def count_trees(rules, start, w):
    @lru_cache(None)
    def ways(symbols, i, j):          # ways to derive w[i:j] from the sequence
        if len(symbols) > j - i:
            return 0
        if len(symbols) == 1:
            x = symbols[0]
            if x not in rules:
                return int(w[i:j] == x)
            return sum(ways(tuple(r), i, j) for r in rules[x])
        return sum(ways(symbols[:1], i, k) * ways(symbols[1:], k, j)
                   for k in range(i + 1, j))
    return ways((start,), 0, len(w))

plain = {"E": ["E+E", "E*E", "n"]}
layered = {"E": ["E+T", "T"], "T": ["T*F", "F"], "F": ["(E)", "n"]}
for k in range(1, 7):
    w = "+".join("n" * k)
    print(w, count_trees(plain, "E", w), count_trees(layered, "E", w))
print(count_trees(layered, "E", "(n+n)*n"), count_trees(layered, "E", "n+*n"))
```

```output
n 1 1
n+n 1 1
n+n+n 2 1
n+n+n+n 5 1
n+n+n+n+n 14 1
n+n+n+n+n+n 42 1
1 0
```

These counts agree with a direct argument. If $t_k$ is the number of trees of the first grammar with $k$ numbers, choosing the last operator gives $t_k = t_1t_{k-1} + t_2t_{k-2} + \dots + t_{k-1}t_1$ with $t_1 = 1$. For $k = 4$ this is $1 \cdot 2 + 1 \cdot 1 + 2 \cdot 1 = 5$.

Ambiguity belongs to the grammar, not the language. Without the rule $F \to (E)$ the second grammar generates the same strings as the first, sums and products without brackets, and only the first is ambiguous. There are, however, **inherently ambiguous** languages, for which every grammar is ambiguous. And no algorithm can decide, for every context-free grammar, whether it is ambiguous.

## What grammars can and cannot do

*Every regular language, that is, every language recognised by a finite automaton, is context-free.* Given a deterministic finite automaton, take one variable $A_q$ for each state $q$, the rule $A_q \to cA_{q'}$ for each transition from $q$ to $q'$ on $c$, and $A_q \to \varepsilon$ for each accepting $q$. A derivation from the start state's variable copies a run of the automaton, and it can end only in an accepting state. The converse fails, as $\{a^nb^n\}$ shows.

*Union, concatenation and star stay inside the class.* Rename variables so that the two grammars share none, with start variables $S_1$ and $S_2$. Then add a new start variable with $S \to S_1 \mid S_2$ for the union, $S \to S_1S_2$ for the concatenation, or $S \to S_1S \mid \varepsilon$ for the star of the first language.

*Intersection does not.* The languages $\{a^ib^ic^j\}$ and $\{a^ib^jc^j\}$, with $i, j \ge 0$, are context-free: each is a concatenation of a matching pair and a block of free length. Their intersection is $\{a^nb^nc^n\}$, which is known not to be context-free; the proof uses a version of the [pumping lemma](pumping-lemma.md) for parse trees. Informally, nested pairs can be matched, but a third block cannot be matched with the first two. Since union is allowed and $L \cap M = \overline{\overline{L} \cup \overline{M}}$, complement cannot stay inside the class either.

*Membership can be decided.* The program above does it for the two grammars shown, by asking whether the count is positive. In general one first transforms the grammar to remove rules that have an empty right-hand side or merely rename a variable, treating $\varepsilon$ separately. By contrast, no algorithm decides for every pair of grammars whether they generate the same language.

## Common mistakes

- **Taking two derivations as a proof of ambiguity.** For $S \to AB$, $A \to a$, $B \to b$ the string $ab$ has two derivations, one replacing $A$ first and one $B$ first, but a single tree. Compare trees, or leftmost derivations.
- **Proving one inclusion only.** The rules $S \to (S) \mid \varepsilon$ generate only balanced strings, but not all of them: `()()` is missing.
- **Expecting a variable to be copied.** In $S \to AA$ the two $A$s are replaced independently and may give different strings, so the rule does not generate strings of the form $ww$ in general.
- **Writing a recursion with no way out.** With the single rule $S \to aSb$ no terminal string is ever reached, and the language is empty.

## Where this leads

A grammar generates strings; the machine that recognises them is the [pushdown automaton](pushdown-automata.md), a finite automaton with a stack that holds the variables still to be expanded. In [compilers](../../programming-languages/compilers/compilers-and-interpreters.md), the syntax of a programming language is usually given by a context-free grammar, and the parser rebuilds the tree from the text in time proportional to its length for suitably restricted grammars. Relaxing the condition that a left-hand side is a single variable leads to the larger classes of the Chomsky hierarchy.
