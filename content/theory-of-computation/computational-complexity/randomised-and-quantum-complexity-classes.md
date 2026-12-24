---
id: theory-of-computation/computational-complexity/randomised-and-quantum-complexity-classes
title: Randomised and quantum complexity classes
summary: "What polynomial time gains from coin tosses and from qubits: the classes BPP and BQP and their known relations to P and NP."
prerequisites: [theory-of-computation/computational-complexity/p-and-np, algorithms-and-data-structures/design-techniques/randomised-algorithms, quantum-mechanics/quantum-information-and-computation/quantum-circuits]
tags: [complexity-theory, complexity-classes, quantum-computing]
aliases: [BPP, BQP, classi di complessità probabilistiche e quantistiche]
references:
  - title: "Primality tests"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/primality_tests.md
    license: CC-BY-SA-4.0
    note: Checked only that a random base exposes a composite number with probability at least 3/4 and that repetition reduces the error.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A machine that follows fixed rules can be extended in two ways that physics allows. It can toss coins, or it can store its data in qubits and let the possible histories of the computation interfere. Neither extension solves an undecidable problem: an ordinary machine can simulate both, given enough time. The question is about speed. If we accept a small probability of error, which problems come within reach of polynomial time? The answers define the classes BPP and BQP. Much is known about where they lie, and the most natural questions, whether coins or qubits really add anything, are open.

## BPP: polynomial time with coins

A probabilistic machine may toss a fair coin at every step. Its answer on an input $x$ is then a random variable. The class $\mathrm{BPP}$ (bounded-error probabilistic polynomial time) contains the languages $L$ for which some such machine always stops within a polynomial number of steps and, for **every** input $x$, gives the wrong answer about $x \in L$ with probability at most $\tfrac13$.

The probability is over the coins, not over the inputs. A program that is always wrong on a few rare inputs does not satisfy the definition. As the coins may be ignored, $\mathrm P \subseteq \mathrm{BPP}$.

## Why one third is enough

An error of one third sounds poor, but repetition repairs it. Run the machine $r$ times with fresh coins, $r$ odd, and take the majority answer. Let $p \le \tfrac13$ be the error of one run. The majority is wrong if at least half the runs are. A particular pattern of right and wrong runs with $i \ge r/2$ wrong ones has probability

$$
p^i (1-p)^{r-i} \le \bigl(p(1-p)\bigr)^{r/2},
$$

because replacing a factor $p$ by a factor $1 - p \ge p$ cannot make the product smaller. For odd $r$ exactly half of the $2^r$ patterns have a wrong majority, so

$$
P(\text{majority wrong}) \le 2^{r-1} \bigl(p(1-p)\bigr)^{r/2} = \tfrac12 \bigl(4p(1-p)\bigr)^{r/2} \le \tfrac12 \left(\tfrac89\right)^{r/2} .
$$

The last step uses that $p(1-p)$ increases up to $p = \tfrac12$. The error falls exponentially with the number of runs. The exact values are smaller still:

| runs $r$ | exact error for $p = \tfrac13$ | bound |
|---|---|---|
| 1 | 0.333 | 0.471 |
| 11 | 0.122 | 0.262 |
| 101 | $2.7 \times 10^{-4}$ | $1.3 \times 10^{-3}$ |
| 301 | $1.3 \times 10^{-9}$ | $1.0 \times 10^{-8}$ |

Any positive constant below $\tfrac12$ in place of $\tfrac13$ therefore defines the same class. (Error zero is a stricter demand: a machine that is never wrong could ignore its coins, which gives $\mathrm P$.) At $p = \tfrac12$ the bound no longer falls: a machine that is right half of the time is a coin. An advantage that shrinks exponentially with the input length is useless as well, since exponentially many runs would be needed to notice it.

## One-sided error and NP

Many [randomised algorithms](../../algorithms-and-data-structures/design-techniques/randomised-algorithms.md) err in one direction only. The class $\mathrm{RP}$ contains the languages for which a polynomial-time machine accepts every member with probability at least $\tfrac12$ and never accepts a non-member. Two runs, accepting if either does, bring the error to $\tfrac14$, so $\mathrm{RP} \subseteq \mathrm{BPP}$. A sequence of coin tosses that leads to acceptance is a certificate, checked by rerunning the machine with those tosses, so also $\mathrm{RP} \subseteq \mathrm{NP}$. With two-sided error this argument fails, because a non-member has accepting sequences too. Whether $\mathrm{BPP} \subseteq \mathrm{NP}$ is not known.

**Example.** Are two polynomial expressions different? Expanding products of many sums can produce exponentially many terms. Instead, evaluate both at a random point. If they differ as polynomials, their difference $D$ is a nonzero polynomial, and by the Schwartz-Zippel lemma a nonzero polynomial of total degree $d$ vanishes with probability at most $d/|S|$ when each variable is drawn independently and uniformly from a set $S$ of numbers.

Compare $(x+y)^3$ with $x^3 + y^3$, drawing from $S = \{0, 1, \dots, 11\}$. The difference is $3xy(x+y)$, of degree 3, so the probability of missing it is at most $\tfrac{3}{12} = \tfrac14$. Count directly: the difference is zero when $x = 0$ or $y = 0$, which is $12 + 12 - 1 = 23$ of the 144 pairs, a probability of $0.16$. At the point $(2, 5)$ the values are 343 and 133: a proof that the expressions differ. For large expressions one computes modulo a random prime, to keep the numbers short. No deterministic polynomial-time algorithm is known for this problem in general, and it is one of the few natural problems in $\mathrm{BPP}$ of which this can be said. Testing numbers used to be the famous example: the Miller-Rabin test exposes a composite number with probability at least $\tfrac34$ for each random base and never accuses a prime, so compositeness is in $\mathrm{RP}$. In 2002 Agrawal, Kayal and Saxena showed that it is in $\mathrm P$.

## BQP: polynomial time with qubits

A quantum computation on $n$ input bits is a quantum circuit with polynomially many gates from a fixed finite universal set whose matrix entries can be computed efficiently, applied to the input and to extra qubits in state $|0\rangle$, followed by the measurement of one qubit. The circuits must be **uniform**: an ordinary polynomial-time machine writes down the circuit for length $n$, so that no uncomputable help is hidden in the design. The class $\mathrm{BQP}$ (bounded-error quantum polynomial time) contains the languages decided in this way with error at most $\tfrac13$ on every input. Majority voting works as before, by running the circuit several times.

**BPP is contained in BQP.** An ordinary computation of polynomial length can be rewritten with reversible gates, at the cost of polynomially many extra bits, and reversible gates are quantum gates. A coin toss is a Hadamard gate on a fresh $|0\rangle$ followed by a measurement. That measurement can be left out: reversible gates only permute the basis states, so the final one gives the same probabilities.

What is new is the arithmetic. A probabilistic computation adds the *probabilities* of all histories that lead to the same result, and these are never negative. A quantum computation adds *amplitudes*, which can cancel. The smallest example has two steps. Toss a coin, then toss it again regardless of the first result: 0 and 1 are equally likely. Apply the Hadamard gate twice to $|0\rangle$: the two histories that end in 0 have amplitude $\tfrac12 + \tfrac12 = 1$, those that end in 1 have $\tfrac12 - \tfrac12 = 0$, and the result is 0 with certainty.

![Left: two tosses of a coin, where the probabilities of the two ways to each result add up to one half. Right: two Hadamard gates, where each step has an amplitude 0.71 or, dashed, −0.71; the two ways to 1 cancel and the two ways to 0 reinforce each other.](../../../figures/theory-of-computation/computational-complexity/interference-paths.svg)

A quantum algorithm is designed so that wrong answers are reached by histories that cancel. It does not "try all answers at once" in a useful sense: a measurement returns a single result.

## BQP is inside PSPACE

The state of $n$ qubits has $2^n$ amplitudes, too many to store. But the acceptance probability can be computed without storing them. The amplitude for getting from basis state $s$ to basis state $e$ through gates $G_1, \dots, G_t$ is a sum over all intermediate basis states,

$$
\sum_{m_1, \dots, m_{t-1}} G_1(s, m_1)\, G_2(m_1, m_2) \cdots G_t(m_{t-1}, e),
$$

where $G_i(a, b)$ is the amplitude with which gate $i$ takes $a$ to $b$. A recursive program goes through the terms one at a time.

```python
from math import sqrt

def H(a, b): return (-1) ** (a * b) / sqrt(2)      # Hadamard
def Z(a, b): return (-1) ** a if a == b else 0     # sign change on 1

def amplitude(gates, s, e):
    if not gates:
        return 1.0 if s == e else 0.0
    return sum(gates[0](s, m) * amplitude(gates[1:], m, e) for m in (0, 1))

for circuit in ([H, H], [H, Z, H]):
    print([round(amplitude(circuit, 0, e), 3) for e in (0, 1)])
```

```output
[1.0, 0.0]
[0.0, 1.0]
```

The recursion is as deep as the circuit is long, and each level stores one basis state and one partial sum, with polynomially many digits. So the memory is polynomial and the time exponential. Adding the squared moduli over all accepting outcomes gives the probability, and

$$
\mathrm P \subseteq \mathrm{BPP} \subseteq \mathrm{BQP} \subseteq \mathrm{PSPACE} .
$$

A consequence is that nobody has *proved* that quantum computers are faster in this sense. A proof that $\mathrm{BQP} \ne \mathrm P$ would also show $\mathrm P \ne \mathrm{PSPACE}$, which is a well-known open problem.

![Known inclusions, from each class up to any class joined above it. NP and BQP are not known to be comparable, and no line of the diagram is known to be a strict inclusion.](../../../figures/theory-of-computation/computational-complexity/bpp-bqp-inclusions.svg)

## What is believed

**Coins probably add nothing.** Most researchers expect $\mathrm P = \mathrm{BPP}$. There are theorems that derive this equality from plausible assumptions about hard problems, by replacing the coins with the output of a deterministic generator that no fast algorithm can tell from chance. Moreover, it is a theorem, quoted here without proof, that if $\mathrm P = \mathrm{NP}$ then $\mathrm P = \mathrm{BPP}$, although $\mathrm{BPP}$ is not known to lie in $\mathrm{NP}$.

**Qubits probably add something.** Shor's algorithm factors integers in polynomial time on a quantum computer, so the decision version of factoring is in $\mathrm{BQP}$. It is not known to be in $\mathrm{BPP}$, and much cryptography relies on its being hard.

**But not everything.** Factoring is not believed to be NP-complete. For a search among $N$ candidates without any usable structure, Grover's algorithm needs about $\sqrt N$ queries, and it is proved that no quantum algorithm needs asymptotically fewer. With $N = 2^n$ this is $2^{n/2}$, still exponential. This does not prove that $\mathrm{NP} \not\subseteq \mathrm{BQP}$, since real problems have structure, but it shows that blind quantum search does not solve NP-complete problems in polynomial time.

## Common mistakes

- **Averaging over inputs.** The error bound must hold on each input separately.
- **Repeating a run with the same coins.** The bound needs independent runs.
- **Placing NP inside BQP because of superposition.** If the verifier accepts one certificate among exponentially many, measuring a uniform superposition finds it with exponentially small probability.
- **Treating practical and asymptotic claims as one.** Membership in $\mathrm{BQP}$ speaks of ideal circuits of growing size. It says nothing about when a machine of useful size will exist.

## Where this leads

The classes extend the picture of [P and NP](p-and-np.md) with new resources, and [polynomial space](polynomial-space.md) contains them all. The quantum circuits themselves, with their gates and measurements, are the subject of the page of that name in quantum mechanics.
