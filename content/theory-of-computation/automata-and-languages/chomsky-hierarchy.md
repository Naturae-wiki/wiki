---
id: theory-of-computation/automata-and-languages/chomsky-hierarchy
title: Chomsky hierarchy
summary: Four nested classes of grammars and the machines that match them, from regular to recursively enumerable.
prerequisites: [theory-of-computation/automata-and-languages/pushdown-automata, theory-of-computation/computability/turing-machines]
tags: [formal-languages, grammars, automata, theory-of-computation]
aliases: [gerarchia di Chomsky, grammatiche di tipo 0 1 2 3]
references:
  - title: "Chomsky hierarchy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Chomsky_hierarchy
    license: CC-BY-SA-4.0
    note: Checked the four types with their machines, the convention for the empty string, the strict inclusions and the place of decidable languages.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A grammar generates strings by rewriting, and a machine recognises them by reading. The two descriptions look unrelated, yet they keep meeting: restrict the form of the rules in a natural way, and the languages obtained are those of a natural kind of machine. The Chomsky hierarchy records four such meetings. At the bottom are rules so rigid that a machine with finite memory can follow them. At the top there is no restriction at all, and the grammars are as powerful as Turing machines. Each level can describe strictly more languages than the one below, and pays for it by being harder to analyse.

## The four types

A **grammar** has a finite set of variables, among them a start variable $S$, a finite alphabet of terminals, and a finite set of rules $\alpha \to \beta$. Both sides are strings of variables and terminals, and $\alpha$ contains at least one variable. A rule may be applied wherever $\alpha$ occurs in the current string, replacing it by $\beta$. The language of the grammar is the set of terminal strings that can be reached from $S$. In a [context-free grammar](context-free-grammars.md) the left side is a single variable; here it may be longer.

| type | form of the rules | languages | machine |
|---|---|---|---|
| 0 | any | recognisable (recursively enumerable) | Turing machine |
| 1 | $\lvert\alpha\rvert \le \lvert\beta\rvert$ | context-sensitive | linear bounded automaton |
| 2 | $A \to \beta$ | context-free | pushdown automaton |
| 3 | $A \to cB$, $A \to c$, $A \to \varepsilon$ | regular | finite automaton |

Here $A$ and $B$ are variables, $c$ is a terminal and $\varepsilon$ the empty string. A **linear bounded automaton** is a nondeterministic Turing machine whose head never leaves the cells of the input, except to look at a marker on each side.

Rules of type 1 are called *non-contracting*, since a string never gets shorter. An older definition asks for rules $\varphi A \psi \to \varphi\gamma\psi$ with $\gamma \ne \varepsilon$: the variable $A$ may become $\gamma$ in the context $\varphi, \psi$, hence the name. The two definitions give the same languages. Neither can produce $\varepsilon$, so by convention the rule $S \to \varepsilon$ is also allowed if $S$ occurs on no right-hand side.

![Panel (a): the classes drawn one inside the other, each with its machine and an example that does not belong to the next smaller class. The dashed box, the decidable languages, corresponds to no type of rule. Panel (b): a derivation of aabbcc in the grammar for equal blocks of a, b and c; the shaded cells are rewritten in the next step by the rule on the right.](../../../figures/theory-of-computation/automata-and-languages/chomsky-classes.svg)

## Why the machines match

**Type 3.** Read the variables as states. The rule $A \to cB$ is a transition from $A$ to $B$ on the letter $c$; $A \to \varepsilon$ says that $A$ is accepting; $A \to c$ is a transition on $c$ to one extra accepting state with no way out. A derivation $S \Rightarrow c_1A_1 \Rightarrow c_1c_2A_2 \Rightarrow \cdots$ is then exactly an accepting run of a nondeterministic [finite automaton](finite-automata.md), and the translation can be read backwards.

**Type 2.** The page on [pushdown automata](pushdown-automata.md) proves this equivalence.

**Type 0.** Given a grammar, a Turing machine lists all derivations of one step, then of two steps, and so on, and accepts its input $w$ if $w$ appears. If $w$ is not generated, it may run for ever. Conversely, given a machine $M$, build a grammar that works in three phases. First it writes any word $w$ in two copies, letter above letter, surrounded by any number of blank cells. Then it runs $M$ on the lower copy: a configuration is a string with the state written beside the scanned cell, and one step changes only a few neighbouring symbols, so finitely many rules suffice. When the accepting state appears, rules spread along the string and erase everything except the upper copy, leaving $w$. If $M$ does not accept, the variables never disappear.

**Type 1.** The last phase is where rules shrink the string. If $M$ never leaves the cells of the input, no extra blanks are needed. By storing the state inside the symbol of the scanned cell, one can write every rule without contraction. In the other direction, a linear bounded automaton receives $w$ and applies rules *backwards*, guessing which: since rules never contract, the strings met on the way back to $S$ are no longer than $w$ and fit in the space available.

## Worked example: three equal blocks

The language $\{a^nb^nc^n : n \ge 1\}$ is not context-free, but it is generated by these rules of type 1:

$$
S \to aSBC \mid aBC, \qquad CB \to BC, \qquad aB \to ab, \quad bB \to bb, \quad bC \to bc, \quad cC \to cc .
$$

For $n = 2$ the derivation in the figure begins with $S \Rightarrow aSBC \Rightarrow aaBCBC$. The rule $CB \to BC$ sorts the variables, which gives $aaBBCC$, and the other rules turn them into letters from left to right: $aabBCC$, $aabbCC$, $aabbcC$, $aabbcc$.

*Every $a^nb^nc^n$ is generated*, in the same way. *Nothing else is.* The rules for $S$ add one $a$, one $B$ and one $C$ at a time, and the others keep the number of letters of each kind, counting $B$ with $b$ and $C$ with $c$. So the three counts agree at the end. The $a$s are written to the left of $S$, and everything else to its right, so they come first. Finally, a $B$ becomes $b$ only just after an $a$ or a $b$, and a $C$ becomes $c$ only just after a $b$ or a $c$. A terminal never moves, since no rule changes one. In the final word, then, no $b$ directly follows a $c$. If the sorting is done too late, the derivation is stuck: in $aabcBC$ no rule applies to $cB$.

Because strings never shrink, membership can be decided by a finite search. Collect all strings reachable from $S$ that are no longer than $w$, and see whether $w$ is among them.

```python
rules = [("S", "aSBC"), ("S", "aBC"), ("CB", "BC"),
         ("aB", "ab"), ("bB", "bb"), ("bC", "bc"), ("cC", "cc")]

def generates(rules, word):
    seen, todo = {"S"}, ["S"]
    while todo:
        form = todo.pop()
        for left, right in rules:
            i = form.find(left)
            while i >= 0:
                new = form[:i] + right + form[i + len(left):]
                if len(new) <= len(word) and new not in seen:
                    seen.add(new)
                    todo.append(new)
                i = form.find(left, i + 1)
    return word in seen, len(seen)

for w in ["abc", "aabbcc", "aabcbc", "aaabbbccc"]:
    print(w, *generates(rules, w))
```

```output
abc True 4
aabbcc True 13
aabcbc False 13
aaabbbccc True 37
```

The second number counts the strings collected. With $k$ symbols available there are at most $k + k^2 + \dots + k^n$ strings of length at most $n$, so the search always ends, although it may take exponential time.

## The inclusions are strict

A rule of type 3 is also of type 2, and every rule is of type 0. From type 2 to type 1 there is a small obstacle: $A \to \varepsilon$ contracts. Such rules can be removed from a context-free grammar without changing its language, apart from $\varepsilon$ itself, so the inclusion holds for the *languages*, not for every grammar as written.

Each class is larger than the one below. The language $\{a^nb^n\}$ is context-free and, by the [pumping lemma](pumping-lemma.md), not regular. The language of the worked example is context-sensitive and not context-free, which a similar lemma for parse trees shows.

Between types 1 and 0 lie the decidable languages. We have just seen that every context-sensitive language is decidable. The converse fails, by a diagonal argument. List all type 1 grammars over the terminals 0 and 1 as $G_0, G_1, \dots$, which is possible because each is a finite text, and list all binary strings as $w_0, w_1, \dots$ Let

$$
D = \{w_i : G_i \text{ does not generate } w_i\} .
$$

To decide whether $w_i \in D$, construct $G_i$ and run the finite search. But $D$ is not the language of any $G_i$, since the two differ on $w_i$. Finally, the set of pairs (machine, input) for which the machine halts is recognisable and not decidable, so it is of type 0 and not of type 1.

## What each step costs

Whether a string belongs to a fixed regular language is settled in one pass. For a fixed context-free language, time proportional to the cube of the length is enough, a known result that we quote without proof. For context-sensitive languages no polynomial algorithm is known in general, and for type 0 there may be no algorithm at all. Questions about a whole grammar become undecidable sooner. Does it generate any string? This can be decided for types 3 and 2, but not for type 1. The reason is that a complete accepting run of a Turing machine $M$ on a word $w$, written out as a string of configurations, can be checked in the space the string occupies. For given $M$ and $w$ such strings therefore form a type 1 language, which is empty exactly when $M$ does not accept $w$, and that cannot be decided.

## Common mistakes

- **Classifying a language by one of its grammars.** The rules $S \to aSb \mid \varepsilon \mid aS \mid Sb$ are of type 2, but they generate $\{a^ib^j\}$, which is regular. The type of a language is the best that *some* grammar achieves.
- **Mixing left and right.** Rules $A \to cB$ alone, or $A \to Bc$ alone, give regular languages. A grammar that uses both kinds can generate $a^nb^n$.
- **Reading "context-sensitive" as "meaning depends on context".** The term is about the form of rewriting rules.
- **Expecting the four types to be exhaustive.** There are uncountably many languages and countably many grammars, so most languages have no grammar.

## Where this leads

The hierarchy brings together the automata of this section and places Turing machines at the end of the line. Compilers use its lower levels: token patterns are regular, and syntax is mostly context-free. The step from decidable to recognisable is the subject of the [halting problem](../computability/halting-problem.md), and measuring the space used by a linear bounded automaton leads to the [space classes](../computational-complexity/time-and-space-complexity.md) of complexity theory.
