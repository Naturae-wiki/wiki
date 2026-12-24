---
id: theory-of-computation/computability/turing-machines
title: Turing machines
summary: A finite control with an unbounded tape, the standard mathematical model of what can be computed.
prerequisites: [theory-of-computation/automata-and-languages/finite-automata]
tags: [computability, automata, models-of-computation]
aliases: [macchina di Turing, macchine di Turing]
references:
  - title: "Open Logic Text: Turing machine computations"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/turing-machines/machines-computations/turing-machines.tex
    license: CC-BY-4.0
    note: Checked the definition as a tuple with a finite set of states, an alphabet and a partial transition function.
  - title: "Open Logic Text: Variants of Turing machines"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/turing-machines/machines-computations/variants.tex
    license: CC-BY-4.0
    note: Checked that extra tapes, two-way tapes and halting conventions do not change what is computable.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A [finite automaton](../automata-and-languages/finite-automata.md) reads its input once and remembers a bounded amount about it. A person working with pencil and paper can do more: go back, cross things out, write notes and take another sheet when the first is full. A Turing machine is a small change to the automaton that allows all this. It still has a fixed, finite set of states, but it works on a tape divided into cells, it can write as well as read, it can move in both directions, and the tape never runs out.

At each step the machine looks at one cell and at its own state, and nothing else. A table tells it which symbol to write there, whether to move one cell left or right, and which state to enter. That is the whole model.

## Definition

A deterministic Turing machine consists of

- a finite set $Q$ of states, among them a start state $q_0$, an accepting state $q_\text{acc}$ and a different rejecting state $q_\text{rej}$;
- a finite input alphabet $\Sigma$ and a finite tape alphabet $\Gamma \supseteq \Sigma$, which also contains a blank symbol $\sqcup \notin \Sigma$;
- a transition function $\delta$ that maps a state other than $q_\text{acc}$ and $q_\text{rej}$, together with a tape symbol, to a triple in $Q \times \Gamma \times \{L, R\}$.

The equation $\delta(q, s) = (q', s', R)$ is read as follows: in state $q$ on a cell containing $s$, write $s'$, move one cell to the right and go to state $q'$. On this page the tape extends without limit in both directions. At the start it holds the input word on consecutive cells, all other cells are blank, the head is on the first symbol of the input (on a blank if the input is empty) and the state is $q_0$. The machine halts when it enters $q_\text{acc}$ or $q_\text{rej}$. To keep tables short, a missing entry of $\delta$ means "go to $q_\text{rej}$".

A **configuration** is a complete snapshot: the state, the position of the head and the contents of the tape. After any finite number of steps only finitely many cells are not blank, because each step writes one cell, so a configuration is a finite object that can be written down. The present configuration determines the next one, and a computation is a sequence of configurations.

## A machine that matches zeros with ones

The language $\{0^n1^n : n \ge 0\}$ is not regular: no finite automaton can keep count of an unbounded number of zeros. A Turing machine does not need to count. It erases the first symbol if it is a $0$, runs to the right end, erases the last symbol if it is a $1$, returns, and repeats. Four working states are enough.

| state | reads $0$ | reads $1$ | reads blank |
|---|---|---|---|
| a: erase a leading 0 | blank, R, b | reject | blank, R, accept |
| b: run right | 0, R, b | 1, R, b | blank, L, c |
| c: erase a final 1 | reject | blank, L, d | reject |
| d: run left | 0, L, d | 1, L, d | blank, R, a |

![Left: all sixteen configurations of the machine on the input 0011; the thick cell is under the head and its shade shows the state. Right: the state diagram of the same table, where every missing arrow leads to rejection. Each round trip removes one 0 from the left end and one 1 from the right end.](../../../figures/theory-of-computation/computability/turing-machine-run.svg)

**Why it is correct.** Call the block of non-blank cells the remaining word. Whenever the machine is in state a, the head is on the first symbol of the remaining word, or on a blank if that word is empty. An empty word is accepted. A word that starts with $1$ is rejected in state a. A word that starts with $0$ but does not end in a different cell with a $1$ is rejected in state c: either the last symbol is $0$, or the word was the single symbol $0$ and state c finds a blank. In the remaining case the word is $0u1$, and the machine comes back to state a with the remaining word $u$. Now $0u1$ has the form $0^n1^n$ with $n \ge 1$ exactly when $u = 0^{n-1}1^{n-1}$. By induction on the length, the machine accepts exactly the words $0^n1^n$. It halts on every input, since each return to state a shortens the word by two symbols.

**How long it takes.** If the remaining word has $m$ symbols, one full round takes $1$ step in state a, $m$ steps in state b ($m-1$ symbols and one blank), $1$ in state c and $m-1$ in state d ($m-2$ symbols and one blank): $2m + 1$ in all. On $0^n1^n$ the lengths are $2n, 2n-2, \dots, 2$, and one last step accepts:

$$
1 + \sum_{k=1}^{n} (4k + 1) = 2n^2 + 3n + 1
$$

For $n = 2$ this gives $15$, the number of steps in the figure. For $n = 0$ it gives $1$: the machine sees a blank and accepts.

## Running the table

The table is all the information there is, so a simulator only has to look entries up. The tape is a dictionary in which absent cells are blank.

```python
delta = {("a", "0"): ("b", "_", 1), ("a", "_"): ("accept", "_", 1),
         ("b", "0"): ("b", "0", 1), ("b", "1"): ("b", "1", 1),
         ("b", "_"): ("c", "_", -1), ("c", "1"): ("d", "_", -1),
         ("d", "0"): ("d", "0", -1), ("d", "1"): ("d", "1", -1),
         ("d", "_"): ("a", "_", 1)}

def run(word, state="a"):
    tape, head, steps = dict(enumerate(word)), 0, 0
    while state not in ("accept", "reject"):
        symbol = tape.get(head, "_")
        state, tape[head], move = delta.get((state, symbol), ("reject", symbol, 1))
        head += move
        steps += 1
    return state, steps

for w in ["", "01", "0011", "001", "0101", "10"]:
    print(repr(w), *run(w))
```

```output
'' accept 1
'01' accept 6
'0011' accept 15
'001' reject 10
'0101' reject 10
'10' reject 1
```

## Three outcomes, two kinds of language

An automaton always finishes, because it reads one symbol per step. A Turing machine may accept, reject or run for ever. The one-line table "on any symbol, move right and stay in the same state" never halts. This possibility forces a distinction.

A machine **recognises** the language of the words it accepts; on other words it may reject or never stop. It **decides** the language if, in addition, it halts on every input. A language is recognisable or decidable when some machine does the corresponding job. Every decidable language is recognisable; the converse is false, and the halting problem gives the standard counterexample. While a recogniser is still running, an observer cannot in general tell whether it is about to accept or will never stop.

Machines also compute functions: the output is what is left on the tape when the machine halts. If it fails to halt on some inputs, the function is partial, that is, undefined there.

## What the unbounded tape is for

Suppose a machine with $|Q|$ states is confined to $s$ cells. There are at most $|Q| \cdot s \cdot |\Gamma|^s$ configurations: a state, a head position and a symbol for each cell. A deterministic machine that visits the same configuration twice is in a loop, so after more steps than this it will never halt. With a known bound on the space one could therefore always predict the outcome, by waiting long enough. The unbounded tape removes that bound, and undecidability becomes possible.

The tape is unbounded, not infinitely full: a halting computation uses finitely many cells, but no limit on their number is fixed in advance.

## Changing the model changes little

Textbooks differ on details: tapes infinite in one direction, heads that may stay still, several tapes, halting where $\delta$ is undefined. The class of computable functions is the same for all of these. The proof is always a simulation. For two tapes, take one tape whose symbols are quadruples: the contents of the corresponding cells on tapes 1 and 2, and two marks telling whether each head is there. To imitate one step, sweep across the used part, collect the two marked symbols in the state (there are finitely many pairs), then sweep back to write the new symbols and move the marks.

The price is time. After $t$ steps the two heads have visited cells within distance $t$ of the start, so if $t$ is at least the input length each sweep costs a number of steps proportional to $t$ at most, and the whole simulation at most a constant times $t^2$. Such differences matter when time is studied, not when the question is what can be computed at all.

## Common mistakes

- **Thinking that rejection and non-acceptance are the same.** A machine that loops on a word does not accept it, but does not reject it either.
- **Letting the control depend on the input length.** The states and the table are fixed before any input is seen. "One state for each possible count" is not a Turing machine.
- **Reading "infinite tape" as "infinite input".** Inputs are finite words.
- **Taking it as a design for hardware.** The model is chosen to be easy to reason about; real computers access memory by address and are far more convenient to program.

## Where this leads

Turing machines extend finite automata, and add writable memory to them. The claim that they capture every effective procedure is the Church-Turing thesis. A table like the one above is a finite text, so it can be the input of another machine: this is the idea of the universal Turing machine, and it leads to the halting problem. Counting steps and cells instead of asking only whether the machine halts gives the classes of time and space complexity.
