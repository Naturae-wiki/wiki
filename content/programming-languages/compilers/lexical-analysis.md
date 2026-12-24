---
id: programming-languages/compilers/lexical-analysis
title: Lexical analysis
summary: Cutting source text into tokens with regular expressions and finite automata, the longest match rule, and what it costs.
prerequisites: [programming-languages/compilers/compilers-and-interpreters, theory-of-computation/automata-and-languages/regular-expressions]
tags: [compilers, regular-expressions, automata]
aliases: [analisi lessicale, scanner, tokenizzazione]
references:
  - title: "Lexical analysis"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lexical_analysis
    license: CC-BY-SA-4.0
    note: Checked lexemes and tokens, the longest match rule, automata in scanners, indentation tokens and the typedef problem in C.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To a compiler, a source file is at first a long row of characters. A reader sees more: a name here, a number there, an operator made of two signs. Lexical analysis performs this first grouping. It cuts the text into words, says what kind of word each one is, and drops what has no meaning for the later stages, usually spaces and comments. The part of the [compiler](compilers-and-interpreters.md) that does it is called a **scanner** or lexer. Afterwards the parser can reason about "a name, then an operator, then a number" without caring how many letters the name has.

## Tokens and lexemes

A **lexeme** is a piece of the source text that forms one word, such as `width` or `<=`. A **token** is what the scanner reports about it: a *class*, and often a *value*. For `width` the class is ID (identifier) and the value is the name itself. For `42` the class is INT and the value may already be the number 42. For `<=` the class LE says everything.

Each class is described by a [regular expression](../../theory-of-computation/automata-and-languages/regular-expressions.md). This page uses a small set, where *letter* and *digit* abbreviate the obvious unions:

| Class | Expression | Examples |
|---|---|---|
| ID | letter (letter \| digit)* | `x`, `max`, `if8` |
| INT | digit digit* | `0`, `12` |
| DEC | digit digit* . digit digit* | `12.5` |
| DOT | . | `.` |
| LT | < | `<` |
| LE | <= | `<=` |

The point is an ordinary character here, not the "any character" sign of many tools.

## Which cut is the right one?

The expressions alone do not determine the result. The text `12` could be one INT or two, `1` and `2`. The text `<=` begins with a complete LT. Two rules remove the choice.

**Longest match.** Starting at the current position, take the longest prefix of the remaining text that belongs to some class. Cut it off, and start again after it.

**Priority.** If that longest prefix belongs to several classes, take the one listed first.

Priority is what makes reserved words possible. Put the class IF, with the single lexeme `if`, before ID. On `if(` the longest match has length 2 and belongs to both classes, so IF wins. On `if8` the longest match has length 3, and only ID contains it, so length decides before priority is even consulted.

Together the rules make the result unique: at each position there is at most one longest prefix and one first class. If no non-empty prefix belongs to any class, the scanner reports a lexical error at that position. No class may contain the empty string, or the scanner could cut off nothing and never advance.

## One automaton for all classes

Testing the classes one by one would read the same characters many times. Instead, join the automata of all the expressions under a new start state, and apply the subset construction from [finite automata](../../theory-of-computation/automata-and-languages/finite-automata.md). In the resulting deterministic automaton, a state is a set of states of the original automata, and so it records which classes are complete at this moment. Label the state with the first complete class in the priority order. If there is none, the state is not accepting.

For IF and ID, for instance, reading `i` leads to the set {IF half done, ID complete}, labelled ID. Reading `f` next leads to {IF complete, ID complete}, labelled IF, and a third letter leads to {ID complete}. Many scanners avoid these extra states: they recognise every word as an ID and then look it up in a table of reserved words.

To find the longest match, run the automaton until it has no move, and remember the last accepting state and the position where it occurred. The remembered position is the end of the token. The characters read after it are given back and will be read again. This is correct because after reading a prefix the automaton is in an accepting state exactly when that prefix belongs to some class. The last such moment is therefore the longest match, and once there is no move, no longer prefix can match either.

## Worked example

Scan the text `if8<=12.max` with the six classes of the table, without reserved words.

![Panel (a): the automaton of the six classes, with double rings on accepting states; state P has read digits and a point and still needs a digit. Panel (b): its run on the text, one row for each token, showing the state after each character. The heavy green cell is the last accepting state, where the token ends, and "stop" marks the character that allows no move.](../../../figures/programming-languages/compilers/scanner-longest-match.svg)

The third token shows why the scanner must remember. After `12` it is in the accepting state INT. The point leads to state P, because a decimal number might follow. The next character is `m`, for which P has no move. The last accepting position was after `12`, so the token is INT with value 12, and the point is given back. It then becomes a token of its own. With `12.5` the run would have continued from P to DEC, and four characters would have been one token.

The program follows the same table, plus a class for blanks that it recognises and drops.

```python
STEP = {("start", "letter"): "ID", ("ID", "letter"): "ID", ("ID", "digit"): "ID",
        ("start", "digit"): "INT", ("INT", "digit"): "INT", ("INT", "."): "P",
        ("P", "digit"): "DEC", ("DEC", "digit"): "DEC", ("start", "."): "DOT",
        ("start", "<"): "LT", ("LT", "="): "LE",
        ("start", " "): "BLANK", ("BLANK", " "): "BLANK"}

def kind(c):
    return "letter" if c.isalpha() else "digit" if c.isdigit() else c

def scan(text):
    tokens, i = [], 0
    while i < len(text):
        state, j, end = "start", i, i
        while j < len(text) and (state, kind(text[j])) in STEP:
            state = STEP[state, kind(text[j])]
            j += 1
            if state != "P":                 # every other state reached accepts
                end, label = j, state
        if end == i:
            raise SyntaxError(f"unexpected {text[i]!r} at position {i}")
        if label != "BLANK":
            tokens.append((label, text[i:end]))
        i = end
    return tokens

print(scan("if8<=12.max"))
print(scan("x < 12.5"))
```

```output
[('ID', 'if8'), ('LE', '<='), ('INT', '12'), ('DOT', '.'), ('ID', 'max')]
[('ID', 'x'), ('LT', '<'), ('DEC', '12.5')]
```

A useful check for any scanner is that the lexemes, joined again with the dropped blanks and comments, give back the source text exactly. Here the first line joins to `if8<=12.max`.

## What it costs

In the example the scanner gives back only a few characters for each token. If the number given back is bounded by a constant $c$, every attempt reads at most $c$ characters more than its token has, and the total for a text of length $n$ is at most $n + cn$, that is, $O(n)$.

The bound can fail. Take two classes with expressions $a$ and $a^*b$, and the text $aa\cdots a$ of length $n$. From every position the scanner must read to the end, since a $b$ might still come, and then it gives back everything except one $a$. It reads

$$
n + (n-1) + \cdots + 1 = \frac{n(n+1)}{2}
$$

characters, which is $500\,500$ for $n = 1000$. There is a remedy that keeps the time linear. Whenever an attempt ends, mark the pairs (state, position) that it visited after its last accepting moment. They are known to lead nowhere, and a later attempt that arrives at a marked pair can stop at once. With $q$ states there are at most $q(n+1)$ such pairs, so for a fixed automaton the work is $O(n)$. The price is memory for the marks, and since the classes of ordinary languages rarely cause trouble, most scanners do without.

## Where finite automata are not enough

Some languages allow a comment inside a comment, to any depth. Matching the opening and closing signs is like matching brackets, which is not a regular language, so such scanners add a counter to the automaton.

Python uses indentation to mark blocks. Its scanner keeps a stack of indentation widths. When a line begins further to the right, the scanner emits a token INDENT, and when it returns to the left, one DEDENT for each level that is closed. The grammar can then treat them like opening and closing braces.

In C, `(a) * b` is a product if `a` is a variable, but if `a` is the name of a type it converts to that type the value that `b` points to. The characters are identical. C compilers commonly solve this by letting the scanner, or the parser, consult the table of declared type names, so information flows backwards from a later stage.

## Common mistakes

**Trusting a library's alternation to be longest.** In Python's `re`, as in other backtracking matchers, `A|B` prefers the *first* alternative that leads to a match, not the longer one.

```python
import re
print(re.findall(r"<|<=|\w+", "a<=b"), re.findall(r"<=|<|\w+", "a<=b"))
```

```output
['a', '<', 'b'] ['a', '<=', 'b']
```

In the first list the sign `=` was skipped without a warning. Longer operators must be listed first, and unmatched characters must be reported.

**Expecting the scanner to look for a sensible reading.** In C, `a---b` is cut as `a`, `--`, `-`, `b`, whatever the programmer meant. The rule looks at characters only and does not know which cut the grammar would like.

**Looking for grammatical errors here.** The text `12 < < x` consists of four correct tokens. That they do not form an expression is found by the parser.

## Where this leads

Tools such as Lex and Flex take the list of expressions and produce the scanner, by the constructions described above; many compilers instead use one written by hand, with the same longest match rule. The tokens go to [parsing](parsing.md), where a [context-free grammar](../../theory-of-computation/automata-and-languages/context-free-grammars.md) describes how they combine. In that grammar the token classes play the part of the alphabet.
