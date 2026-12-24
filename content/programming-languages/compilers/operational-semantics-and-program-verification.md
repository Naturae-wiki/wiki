---
id: programming-languages/compilers/operational-semantics-and-program-verification
title: Operational semantics and Hoare logic
summary: Defining exactly what a program does with inference rules, and proving properties of it with preconditions, postconditions and invariants.
prerequisites: [algorithms-and-data-structures/foundations/loop-invariants-and-correctness, discrete-mathematics/logic-and-proof/predicate-logic, programming-languages/language-concepts/programming-paradigms]
tags: [semantics, program-verification, logic]
aliases: [semantica operazionale, logica di Hoare, verifica dei programmi]
references:
  - title: "Hoare logic"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hoare_logic
    license: CC-BY-SA-4.0
    note: Checked the meaning of a triple, the rules for assignment, sequence, conditional, consequence and while, the variant for total correctness, aliasing and the 1969 origin.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

What does a program mean? One answer is "whatever happens when I run it", but this ties the meaning to one compiler, one machine and one input. To say that a compiler is correct, or that a program works for *every* input, we need a definition of behaviour that can appear in a proof. Operational semantics supplies it as a small set of inference rules, like those of a logic, whose theorems have the form "this command, started in this state, ends in that state". Hoare logic is built on top. Its theorems speak about all states with a certain property at once, so a proof covers infinitely many runs.

## A small language

A **state** $s$ assigns an integer to each variable. We write $s[x \mapsto n]$ for the state that agrees with $s$ except that $x$ has the value $n$. Expressions $E$ and conditions $B$ have no side effects and always have a value; $E(s)$ and $B(s)$ denote their values in the state $s$. Integers are unbounded here. Commands are given by the grammar

```text
C ::= skip  |  x := E  |  C1 ; C2  |  if B then C1 else C2  |  while B do C
```

## The rules of execution

The statement $\langle C, s\rangle \Downarrow s'$ reads "command $C$, started in state $s$, terminates in state $s'$". It holds exactly when it can be derived by finitely many uses of these rules, in which the premises stand above the line and the conclusion below:

$$
\frac{}{\langle \texttt{skip}, s\rangle \Downarrow s}
\qquad
\frac{}{\langle x := E,\, s\rangle \Downarrow s[x \mapsto E(s)]}
\qquad
\frac{\langle C_1, s\rangle \Downarrow s' \quad \langle C_2, s'\rangle \Downarrow s''}{\langle C_1; C_2,\, s\rangle \Downarrow s''}
$$

$$
\frac{B(s)\ \text{true} \quad \langle C_1, s\rangle \Downarrow s'}{\langle \texttt{if } B \texttt{ then } C_1 \texttt{ else } C_2,\, s\rangle \Downarrow s'}
\qquad
\frac{B(s)\ \text{false} \quad \langle C_2, s\rangle \Downarrow s'}{\langle \texttt{if } B \texttt{ then } C_1 \texttt{ else } C_2,\, s\rangle \Downarrow s'}
$$

$$
\frac{B(s)\ \text{false}}{\langle \texttt{while } B \texttt{ do } C,\, s\rangle \Downarrow s}
\qquad
\frac{B(s)\ \text{true} \quad \langle C, s\rangle \Downarrow s' \quad \langle \texttt{while } B \texttt{ do } C,\, s'\rangle \Downarrow s''}{\langle \texttt{while } B \texttt{ do } C,\, s\rangle \Downarrow s''}
$$

This style, which relates a start directly to an end, is called **big-step** semantics. A **small-step** semantics describes single moves $\langle C, s\rangle \to \langle C', s'\rangle$ and obtains a run by chaining them. It can also describe runs that never end and programs whose parts take turns.

## A run is a derivation

The following program divides $a$ by $b$ through repeated subtraction. Call its loop $W$:

```text
q := 0;  r := a;
while r >= b do ( r := r - b;  q := q + 1 )
```

Take $a = 7$, $b = 3$ and write only the pair $(q, r)$. After the assignments the state is $(0, 7)$. Since $7 \ge 3$, the second rule for `while` applies: the body gives $(1, 4)$, and what remains is to run $W$ from there. Since $4 \ge 3$, the body gives $(2, 1)$. Now $1 \ge 3$ is false and the first rule closes the derivation. The quotient is $2$ and the remainder $1$.

![The derivation showing that the loop W takes the state (q, r) = (0, 7) to (2, 1) when b = 3. Each bar has its premises above and its conclusion below. The derivation of each while statement sits inside that of the previous one, until the condition is false. The short derivations of the body, two assignments in sequence, are left out.](../../../figures/programming-languages/compilers/while-derivation.svg)

If $b = 0$ and $a \ge 0$, the condition $r \ge 0$ stays true for ever, and a derivation would need another one above it without end. No finite derivation exists, so no $s'$ satisfies $\langle W, s\rangle \Downarrow s'$. In big-step semantics, non-termination appears as the absence of a result.

The rules can be copied almost literally into an interpreter, with one line for each case. (Each round of a loop is a nested call, so a loop of thousands of rounds, like one that never ends, stops with an error at Python's recursion limit.)

```python
def execute(c, s):
    match c:
        case ("skip",):
            return s
        case ("assign", x, e):
            return {**s, x: e(s)}
        case ("seq", c1, c2):
            return execute(c2, execute(c1, s))
        case ("if", b, c1, c2):
            return execute(c1 if b(s) else c2, s)
        case ("while", b, body):
            return execute(c, execute(body, s)) if b(s) else s

body = ("seq", ("assign", "r", lambda s: s["r"] - s["b"]),
               ("assign", "q", lambda s: s["q"] + 1))
W = ("while", lambda s: s["r"] >= s["b"], body)
print(execute(W, {"a": 7, "b": 3, "q": 0, "r": 7}))
```

```output
{'a': 7, 'b': 3, 'q': 2, 'r': 1}
```

## Hoare triples

A **Hoare triple** $\{P\}\, C\, \{Q\}$ consists of a command between two statements about the state, written in [predicate logic](../../discrete-mathematics/logic-and-proof/predicate-logic.md). It is valid if

$$
\forall s\, \forall s' \;\big(P(s) \land \langle C, s\rangle \Downarrow s' \;\Rightarrow\; Q(s')\big).
$$

This is **partial correctness**: if the run terminates, the result is right. Tony Hoare proposed the following system for proving triples in 1969, building on work by Robert Floyd. (The rule for `if` is a later addition.) The notation $Q[E/x]$ means $Q$ with $E$ in place of every free occurrence of $x$.

$$
\{Q[E/x]\}\; x := E\; \{Q\}
\qquad
\frac{\{P\}\,C_1\,\{R\} \quad \{R\}\,C_2\,\{Q\}}{\{P\}\,C_1; C_2\,\{Q\}}
\qquad
\frac{\{P \land B\}\,C_1\,\{Q\} \quad \{P \land \lnot B\}\,C_2\,\{Q\}}{\{P\}\ \texttt{if } B \texttt{ then } C_1 \texttt{ else } C_2\ \{Q\}}
$$

$$
\frac{\{I \land B\}\,C\,\{I\}}{\{I\}\ \texttt{while } B \texttt{ do } C\ \{I \land \lnot B\}}
\qquad
\frac{P \Rightarrow P' \quad \{P'\}\,C\,\{Q'\} \quad Q' \Rightarrow Q}{\{P\}\,C\,\{Q\}}
$$

For `skip` the rule is $\{P\}\ \texttt{skip}\ \{P\}$. The last rule shown, **consequence**, allows a stronger precondition and a weaker postcondition. The rule for `while` is the [loop invariant](../../algorithms-and-data-structures/foundations/loop-invariants-and-correctness.md) turned into a formal rule.

## Why the rules can be trusted

*Assignment.* The rule runs backwards, which surprises most people. Let $n = E(s)$. The run ends in $s[x \mapsto n]$. Saying that $Q$ holds there is the same as saying that $Q$ holds in $s$ once every $x$ is read as $E$, which is $Q[E/x]$. For instance, to have $x > 5$ after `x := x + 1` we need $x + 1 > 5$ before.

*While.* Assume that $\{I \land B\}\,C\,\{I\}$ is valid and that $I(s)$ holds, and suppose $\langle \texttt{while } B \texttt{ do } C, s\rangle \Downarrow s''$. We show $I(s'')$ and $\lnot B(s'')$ by induction on the height of the derivation. If the first rule was used last, then $B(s)$ is false and $s'' = s$, so both hold. If the second was used last, then $B(s)$ is true and $C$ takes $s$ to some $s'$. The assumption gives $I(s')$. The derivation from $s'$ to $s''$ is part of the whole one, hence shorter, and the induction hypothesis gives the claim. $\blacksquare$

The other rules follow directly from the definitions. A proof built from sound rules therefore proves a valid triple.

## Verifying the division program

The goal is $\{a \ge 0 \land b > 0\}\ \cdots\ \{a = qb + r \land 0 \le r < b\}$. Choose the invariant $I:\ a = qb + r \land r \ge 0$.

*Before the loop.* Working backwards, substitute $a$ for $r$ in $I$, then $0$ for $q$. The result is $a = 0\cdot b + a \land a \ge 0$, which follows from the precondition.

*Body.* We need $\{I \land r \ge b\}\ r := r - b;\ q := q + 1\ \{I\}$. Substituting $q + 1$ for $q$ in $I$, and then $r - b$ for $r$, gives

$$
a = (q + 1)b + (r - b) \;\land\; r - b \ge 0 .
$$

The first part simplifies to $a = qb + r$ and the second to $r \ge b$. Both are contained in $I \land r \ge b$.

*After the loop.* The rule gives $I \land \lnot(r \ge b)$, that is $a = qb + r$ and $0 \le r < b$, the goal.

Look for the use of $b > 0$: there is none. The triple is valid for $b = 0$ too, because the loop then never ends and partial correctness promises nothing. For **total correctness** we add a variant, here $r$: it is non-negative by $I$, and each round lowers it by $b$, which is a decrease precisely when $b > 0$. This condition must be carried along in the invariant, which is possible because the loop does not change $b$.

## Common mistakes

**Writing the assignment rule forwards.** The tempting $\{P\}\ x := E\ \{P \land x = E\}$ is wrong. With $E = x + 1$ it would conclude $x = x + 1$.

**Reading a triple as a promise to stop.** The triple $\{\text{true}\}\ \texttt{while true do skip}\ \{\text{false}\}$ is valid for partial correctness.

**Choosing an invariant that is true but too weak.** The statement $r \ge 0$ is invariant, yet it says nothing about $a$ and $q$. The invariant needs $a = qb + r$ to give the result.

**Forgetting what the model leaves out.** With machine integers, $q + 1$ may overflow. If two names can denote one memory cell, as with [reference parameters](../language-concepts/parameter-passing-and-evaluation-strategies.md), the substitution $Q[E/x]$ misses the change to the other name, and the rule for assignment is unsound as it stands.

## Connections

Once the invariants are supplied, applying the rules is mechanical and leaves only implications between formulas, such as those of the body above. Program verifiers work in this way: people, or heuristics, provide invariants, and a theorem prover tries to discharge the implications. It cannot always succeed, since no algorithm decides the truth of every statement of integer arithmetic. The same semantics gives a precise meaning to the claim that a [compiler](compilers-and-interpreters.md) preserves behaviour: source and target must relate the same starts to the same ends.
