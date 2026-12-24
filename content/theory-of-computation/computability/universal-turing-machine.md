---
id: theory-of-computation/computability/universal-turing-machine
title: Universal Turing machine
summary: One machine that simulates any other from its description, the idea behind the stored program computer.
prerequisites: [theory-of-computation/computability/turing-machines]
tags: [computability, models-of-computation, theory-of-computation]
aliases: [macchina di Turing universale, macchina universale]
references:
  - title: "Open Logic Text: Universal Turing Machines"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/turing-machines/undecidability/universal-tm.tex
    license: CC-BY-4.0
    note: Checked the statement of the theorem, including inputs on which the simulated machine does not halt, and the steps of the simulation.
  - title: "Open Logic Text: Enumerating Turing Machines"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/turing-machines/undecidability/enumerating-tms.tex
    license: CC-BY-4.0
    note: Checked that renaming states and symbols as positive integers lets every machine be written as a finite sequence.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Turing machines](turing-machines.md) met so far are like music boxes: each has one tune built in. To solve another problem one builds another machine with another table. But the table is only a finite text, and following it is itself a mechanical activity: look up the state and the symbol, write, move, change state, repeat. A Turing machine can do this too. A universal machine receives on its tape the table of some machine $M$ together with an input $w$, and does to $w$ what $M$ would do. One fixed table then does the work of all tables, and what used to be a machine becomes a piece of data.

## Writing a machine as a string

The universal machine $U$ has a fixed finite alphabet, while the machines it must simulate can have any number of states and symbols. So these have to be coded. The names of states do not affect what a machine does, and we may replace them by numbers: 1 is the start state, 2 the accepting state, 3 the rejecting state, and any others follow. In the same way 1 is the blank, and the other tape symbols are $2, 3, \dots$ in some fixed order. For the directions, $L$ is 1 and $R$ is 2.

A number $k$ is written as $k$ ones. The rule $\delta(q, a) = (r, b, D)$ becomes the five numbers $q, a, r, b, D$ separated by single zeros. Rules are separated by two zeros. The result is the **description** $\langle M \rangle$. The pair $\langle M, w \rangle$ is $\langle M \rangle$, then three zeros, then the symbols of $w$ coded and separated by single zeros. Since numbers are at least 1, two zeros in a row cannot occur inside a rule, nor three inside $\langle M \rangle$, so the string can be taken apart in only one way.

**Example.** Let $M$ add one stroke to a block of strokes: it moves right over the strokes and writes one more on the first blank. With the stroke as symbol 2, its rules are

| rule | five numbers | code |
|---|---|---|
| in state 1 on a stroke: stay in 1, write a stroke, go right | $1, 2, 1, 2, 2$ | `101101011011` |
| in state 1 on a blank: accept, write a stroke, go right | $1, 1, 2, 2, 2$ | `101011011011` |

So $\langle M \rangle$ is `10110101101100101011011011`, a string of 26 symbols.

This format is one choice among many. What matters is that the description can be produced from the table, and read back, by a mechanical procedure.

## The theorem

**Theorem.** There is a Turing machine $U$ such that, for every Turing machine $M$ and every input $w$ of $M$: $U$ accepts $\langle M, w \rangle$ if $M$ accepts $w$; $U$ rejects it if $M$ rejects $w$; and $U$ runs for ever if $M$ runs for ever on $w$.

*Construction.* Use three tapes; a machine with several tapes can be replaced by one with a single tape. $U$ rejects at once if its input does not have the right form. Otherwise it splits the input:

- tape 1 holds $\langle M \rangle$ and is not changed again;
- tape 2 holds the tape of $M$, each symbol coded in ones, in cells of equal width, with the head resting on the cell that $M$ is reading;
- tape 3 holds the number of the current state of $M$, at first a single one.

Then $U$ repeats this cycle.

1. If tape 3 holds 2, accept. If it holds 3, reject.
2. Go along tape 1 rule by rule, comparing the first number of the rule with tape 3 and the second with the current cell of tape 2, until both agree. If no rule agrees, reject, which is what a missing entry means.
3. Copy the third number of the rule to tape 3 and the fourth to the current cell of tape 2.
4. Move the head of tape 2 by one cell of $M$, left or right according to the fifth number. If this reaches fresh tape, write the code of a blank there.

*Why it works.* The claim is that after $t$ cycles tapes 2 and 3 hold the code of the configuration that $M$ reaches after $t$ steps. For $t = 0$ this is how they were filled. If it holds for $t$, step 2 finds the rule that $M$ uses next, the only one since $M$ is deterministic, and steps 3 and 4 make the change that the rule prescribes. By induction it holds for as long as $M$ runs. So $U$ halts exactly when $M$ does, with the same answer.

*Why the table of $U$ is finite and does not depend on $M$.* This is the delicate point. $U$ never keeps the number of a state or a symbol of $M$ in its own state, because these numbers have no upper limit. It compares two blocks of ones by moving along both, one stroke at a time, and seeing whether they end together. The state of $U$ only has to know which part of the cycle is being carried out. $\blacksquare$

## A run in full

The figure follows $U$ on the example, with input two strokes, coded `11011`. $M$ makes three steps. In the first two the current state and symbol, `1` and `11`, match the first rule. In the third the symbol is a blank, code `1`, and the second rule applies. The state becomes `11`, which means accept, and tape 2 holds three strokes.

![The three tapes of the universal machine at the start of each cycle, for the machine that adds a stroke and the input of two strokes. The first tape is only read; the thick box on it is the rule that matches the state on the third tape and the symbol under the head on the second.](../../../figures/theory-of-computation/computability/universal-machine-run.svg)

The same cycle as a program, which works on strings throughout. The second machine is the one that recognises $0^n1^n$ on the page about [Turing machines](turing-machines.md); its four working states a, b, c, d are numbered 1, 4, 5, 6 and the symbols 0 and 1 are numbered 2 and 3.

```python
def universal(text):
    program, word = text.split("000", 1)
    program = "00" + program + "00"
    tape = dict(enumerate(word.split("0"))) if word else {}
    state, head, steps = "1", 0, 0
    while state not in ("11", "111"):
        steps += 1
        key = "00" + state + "0" + tape.get(head, "1") + "0"
        at = program.find(key)
        if at < 0:
            state = "111"
        else:
            rest = program[at + len(key):]
            state, tape[head], move = rest.split("0", 3)[:3]
            head += 1 if move == "11" else -1
    return {"11": "accept", "111": "reject"}[state], steps

def code(rules):
    return "00".join("0".join("1" * k for k in rule) for rule in rules)

add_one = code([(1, 2, 1, 2, 2), (1, 1, 2, 2, 2)])
matcher = code([(1, 2, 4, 1, 2), (1, 1, 2, 1, 2), (4, 2, 4, 2, 2),
                (4, 3, 4, 3, 2), (4, 1, 5, 1, 1), (5, 3, 6, 1, 1),
                (6, 2, 6, 2, 1), (6, 3, 6, 3, 1), (6, 1, 1, 1, 2)])
print(add_one, len(matcher))
print(universal(add_one + "000" + "11011"))
print(universal(matcher + "000" + "1101101110111"))
print(universal(matcher + "000" + "11011"))
```

```output
10110101101100101011011011 174
('accept', 3)
('accept', 15)
('reject', 4)
```

The function `universal` was not changed between the calls. The description of the matcher has 174 symbols. It accepts $0011$, coded `1101101110111`, after 15 steps, the number found by running it directly, and it rejects $00$, coded `11011`.

## What the simulation costs

Suppose $M$ makes $T$ steps. In each cycle $U$ goes through tape 1 a bounded number of times and handles one cell of tape 2, so for a fixed $M$ the cost of a cycle is bounded by a constant that depends on $\langle M \rangle$ but not on $w$. With three tapes the simulation therefore takes at most a constant times $T$ steps, after the input has been split. A longer table makes a slower simulation. Putting the three tapes on one costs more, at most about the square of the time.

## Not every model has a universal machine

Universality is not automatic. [Finite automata](../automata-and-languages/finite-automata.md), for example, do not have it. Suppose a deterministic automaton $D$ with $n$ states could simulate every automaton $A$ over the alphabet $\{a\}$: for some string $c_A$, $D$ accepts $c_Aw$ exactly when $A$ accepts $w$. After reading $c_A$, $D$ is in some state, and from there it recognises the language of $A$ using at most $n$ states. Now let $A$ accept the words whose length is a multiple of $n+1$. Among the $n+1$ words $a^0, a^1, \dots, a^n$, two, say $a^i$ and $a^j$ with $i < j$, would bring $D$ to the same state. Adding $a^{n+1-i}$ to both gives lengths $n+1$, a multiple, and $n+1+(j-i)$, which is not one because $0 < j-i < n+1$. But $D$ gives both the same answer, a contradiction.

The difference is the writable, unbounded memory: $U$ stores a description of any size, while $D$ can keep only a bounded amount of information about it.

## The stored program

In a [von Neumann machine](../../computer-architecture/processors/von-neumann-architecture.md) the processor plays the part of $U$, the program in memory is $\langle M \rangle$ and the program's data are tape 2. The circuit is fixed, and changing the task means changing the contents of the memory. An interpreter for a programming language is a universal machine in software. Because programs are data, programs can be copied, translated and checked by other programs, which is what compilers and operating systems do. A real computer has finite memory, so it matches $U$ only as long as the memory suffices.

## Common mistakes

- **Thinking that $U$ must be larger than the machines it simulates.** Its number of states is fixed, while those of $M$ can be a million. The size of $M$ is on the tape.
- **Thinking that $U$ detects loops.** If $M$ runs for ever, so does $U$. It *recognises* the language of the pairs $\langle M, w\rangle$ for which $M$ accepts $w$, but it does not decide it. If a number $t$ is also given, a machine can simulate at most $t$ steps and always halt, but it answers only the question "within $t$ steps?".
- **Confusing $M$ with $\langle M \rangle$.** One is a machine, the other a string. A string can be given to any machine, even to $M$ itself.

## Where this leads

The last remark is the starting point of the [halting problem](halting-problem.md): a machine may be run on its own description, and a diagonal argument then shows that no machine can decide which machines halt. In complexity theory, universal machines with a clock show that more time allows more problems to be solved.
