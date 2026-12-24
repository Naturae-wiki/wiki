---
id: theory-of-computation/computability/lambda-calculus
title: Lambda calculus
summary: Computation as function application and substitution, equal in power to Turing machines.
prerequisites: [theory-of-computation/computability/church-turing-thesis]
tags: [computability, lambda-calculus, models-of-computation]
aliases: [lambda calcolo, calcolo lambda]
references:
  - title: "Open Logic Text: Introduction to the lambda calculus (syntax, reduction, Church-Rosser)"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/lambda-calculus/introduction/reduction.tex
    license: CC-BY-4.0
    note: Checked the conventions, beta reduction, terms without normal form and terms that reduce in several ways.
  - title: "Open Logic Text: Lambda definable arithmetical functions"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/lambda-calculus/introduction/lambda-definability.tex
    license: CC-BY-4.0
    note: Checked Church numerals and the theorem that lambda definable and partial computable functions coincide.
  - title: "Open Logic Text: Fixpoints"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/lambda-calculus/lambda-definability/fixpoints.tex
    license: CC-BY-4.0
    note: Checked Turing's fixed-point term and its reduction, and its use for recursive definitions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A Turing machine computes by moving a head and changing symbols. The lambda calculus has no memory, no steps through a list of instructions and no numbers. It has functions of one argument, and one rule: to apply a function, replace its parameter by the argument. Alonzo Church's system looks too poor to do anything, yet numbers, conditions, data structures and unbounded loops can all be built inside it, and it computes exactly what [Turing machines](turing-machines.md) compute. This agreement between two very different models is part of the evidence for the [Church-Turing thesis](church-turing-thesis.md).

## Terms

A **lambda term** is one of three things:

- a variable $x, y, z, \dots$;
- an **application** $(M\,N)$, where $M$ and $N$ are terms: the function $M$ applied to the argument $N$;
- an **abstraction** $(\lambda x.\,M)$, where $x$ is a variable and $M$ a term: the function that maps $x$ to $M$.

Two conventions save parentheses. Application groups to the left, so $M\,N\,P$ means $(M\,N)\,P$. The body of an abstraction extends as far to the right as possible, so $\lambda x.\,x\,y$ means $\lambda x.\,(x\,y)$. We also write $\lambda x y.\,M$ for $\lambda x.\,\lambda y.\,M$. A function of two arguments is thus a function that takes the first and returns a function waiting for the second, a device called currying.

In $\lambda x.\,M$ the occurrences of $x$ in $M$ that no inner $\lambda x$ claims are **bound** by this $\lambda$; occurrences bound by no $\lambda$ are **free**. The name of a bound variable does not matter: $\lambda x.\,x$ and $\lambda y.\,y$ are regarded as the same term, as $\int_0^1 x^2\,\dd x$ and $\int_0^1 y^2\,\dd y$ are the same number.

## The one rule of computation

A subterm of the form $(\lambda x.\,M)\,N$ is called a **redex**. The rule of **beta reduction** replaces it by the body with the argument substituted:

$$
(\lambda x.\,M)\,N \;\to\; M[x := N]
$$

Here $M[x := N]$ is $M$ with every free $x$ replaced by $N$. There is one precaution. If a free variable of $N$ would land under a $\lambda$ with the same name, the bound variable must be renamed first. In $(\lambda x.\,\lambda y.\,x)\,y$ the careless result $\lambda y.\,y$ is the identity, whereas the correct one is $\lambda z.\,y$, the function with constant value $y$.

A term with no redex is in **normal form**. This is the final result of a computation. Not every term has one. With $\omega = \lambda x.\,x\,x$, a function that applies its argument to itself, the term $\omega\,\omega$ reduces to $\omega\,\omega$ again, for ever. It is the infinite loop of the lambda calculus.

## Order of evaluation

A term may contain several redexes, and nothing says which to contract first. The figure follows every choice for one term.

![Every way of reducing (λx. x x)((λy. y) z). Contracting the outer redex first duplicates the argument and needs three steps to finish; simplifying the argument first needs two. All paths meet in the normal form z z.](../../../figures/theory-of-computation/computability/lambda-reduction-graph.svg)

That the paths meet is a general fact, the **Church-Rosser theorem**: if $M$ reduces in some number of steps to $N_1$ and also to $N_2$, there is a term $P$ to which both reduce. We do not prove it here, but an important consequence follows at once: **a term has at most one normal form**. If $N_1$ and $N_2$ are both normal, neither can be reduced further, so $N_1 = P = N_2$, up to the names of bound variables.

The order can still decide whether the result is reached at all. In $(\lambda x y.\,y)\,(\omega\,\omega)$, contracting $\omega\,\omega$ again and again never ends, while contracting the whole term discards it and gives $\lambda y.\,y$ in one step. Always contracting the leftmost redex, the one whose $\lambda$ comes first in the text, is a safe strategy: it finds the normal form whenever there is one, a second theorem that we state without proof. The price may be extra steps, as the left side of the figure shows.

## Numbers and arithmetic

Data must be represented by functions. The **Church numeral** of $n$ is the function that iterates its argument $n$ times:

$$
\underline{n} = \lambda f x.\,\underbrace{f(f(\cdots(f}_{n}\,x)\cdots))
$$

So $\underline 0 = \lambda f x.\,x$ and $\underline 2 = \lambda f x.\,f(f\,x)$. To add, iterate $n$ times and then $m$ times more; to multiply, iterate "iterate $n$ times" $m$ times:

$$
\mathrm{Add} = \lambda m n f x.\,m\,f\,(n\,f\,x), \qquad \mathrm{Mul} = \lambda m n f.\,m\,(n\,f)
$$

**Worked example.** Compute $1 + 2$. After the arguments are substituted for $m$ and $n$,

$$
\begin{aligned}
\mathrm{Add}\,\underline 1\,\underline 2 &\to\to \lambda f x.\,\underline 1\,f\,(\underline 2\,f\,x) \\
&\to\to \lambda f x.\,\underline 1\,f\,(f(f\,x)) \\
&\to\to \lambda f x.\,f(f(f\,x)) = \underline 3 .
\end{aligned}
$$

Each line takes two steps because each function involved receives two arguments, one at a time. In general $\underline n\,f\,x$ reduces to $n$ copies of $f$ around $x$, and $\underline m\,f$ applied to that adds $m$ more, so the result is $\underline{m+n}$.

## Choices, pairs and the predecessor

A truth value is a function that chooses between two arguments: $\mathrm{T} = \lambda x y.\,x$ and $\mathrm{F} = \lambda x y.\,y$. Then "if $b$ then $M$ else $N$" is written $b\,M\,N$. The test for zero is

$$
\mathrm{IsZero} = \lambda n.\,n\,(\lambda x.\,\mathrm F)\,\mathrm T .
$$

Zero iterations leave $\mathrm T$; one or more give $\mathrm F$. A pair is a function that hands its two components to whoever asks: $\langle M, N\rangle = \lambda s.\,s\,M\,N$. Applying it to $\mathrm T$ gives the first component, and to $\mathrm F$ the second.

Pairs solve a problem that is harder than it looks, subtracting one. A numeral can only iterate forwards, so iterate the map $\langle a, b\rangle \mapsto \langle b, b+1\rangle$ starting from $\langle 0, 0\rangle$. After $n \ge 1$ rounds the pair is $\langle n-1, n\rangle$; take the first component. For $n = 0$ this gives $0$, the usual convention.

Python has anonymous functions, so the definitions can be run almost literally. The function `show` converts a numeral into an ordinary integer.

```python
zero = lambda f: lambda x: x
succ = lambda n: lambda f: lambda x: f(n(f)(x))
add = lambda m: lambda n: lambda f: lambda x: m(f)(n(f)(x))
mul = lambda m: lambda n: lambda f: m(n(f))
T, F = lambda x: lambda y: x, lambda x: lambda y: y
pair = lambda a: lambda b: lambda s: s(a)(b)
pred = lambda n: n(lambda p: pair(p(F))(succ(p(F))))(pair(zero)(zero))(T)
show = lambda n: n(lambda k: k + 1)(0)

two = succ(succ(zero))
three = succ(two)
print(show(add(two)(three)), show(mul(two)(three)), show(pred(three)), show(pred(zero)))
```

```output
5 6 2 0
```

## Recursion without names

Lambda terms have no names, so a function cannot call itself by name. Self-application does the job. Let

$$
\Theta = U\,U, \qquad U = \lambda u g.\,g\,(u\,u\,g) .
$$

For every term $G$, two steps give

$$
\Theta\,G = U\,U\,G \;\to\; (\lambda g.\,g\,(U\,U\,g))\,G \;\to\; G\,(U\,U\,G) = G\,(\Theta\,G) .
$$

So $\Theta\,G$ behaves as a fixed point of $G$. To define the factorial, take

$$
G = \lambda r n.\,\mathrm{IsZero}\,n\;\underline 1\;(\mathrm{Mul}\,n\,(r\,(\mathrm{Pred}\,n)))
$$

and $\mathrm{Fact} = \Theta\,G$. Then $\mathrm{Fact}\,\underline 3$ reduces to $G\,\mathrm{Fact}\,\underline 3$, whose body uses $\mathrm{Fact}$ where $r$ stood. A fresh copy of the function is unrolled each time one is needed. With the leftmost strategy the unrolling stops at $n = 0$, where $\mathrm{IsZero}$ discards the branch containing $r$.

## Why it equals Turing machines

A term $F$ **defines** a partial function $f$ on the natural numbers if $F\,\underline n$ reduces to $\underline{f(n)}$ when $f(n)$ is defined and has no normal form otherwise.

**Theorem.** A partial function is lambda definable if and only if a Turing machine computes it.

*From terms to machines.* A term is a finite string. Finding the leftmost redex, renaming and substituting are mechanical operations on strings, so a machine can write $F\,\underline n$ on its tape, contract leftmost redexes until none is left, and read off the numeral. If there is no normal form, it runs for ever, as it should.

*From machines to terms (outline).* Represent a configuration by nested pairs: the state, the symbol under the head, and the parts of the tape on the left and on the right as lists. States and symbols are finitely many, so each can be a selector, like $\mathrm T$ and $\mathrm F$ but with more arguments. The transition function is a finite table, hence a term $\mathrm{Step}$ made of nested choices. The run of the machine is then the recursion

$$
\mathrm{Run} = \Theta\,(\lambda r c.\,\mathrm{Halted}\,c\;(\mathrm{Output}\,c)\;(r\,(\mathrm{Step}\,c))) .
$$

What remains is to convert numerals to tapes and back, which is again a matter of iteration.

One consequence is that no algorithm decides whether a given term has a normal form, because such an algorithm would solve the [halting problem](halting-problem.md).

## Common mistakes

- **Reading $f\,g\,x$ as $f(g(x))$.** It means $(f\,g)\,x$.
- **Substituting without renaming.** Capture of a free variable changes the meaning, as in the example above.
- **Expecting each reduction to shorten the term.** $(\lambda x.\,x\,x\,y)(\lambda x.\,x\,x\,y)$ grows by one $y$ at every step.
- **Using $\Theta$ directly in Python.** Python evaluates arguments before the call, so $\Theta\,G$ would unroll without end; a variant that delays the self-application is needed.

## Where this leads

Anonymous functions, currying and passing functions as arguments came into programming languages from here, and functional programming takes this calculus as its core. Adding types excludes terms such as $\omega$, and with them, in the simplest typed systems, all infinite reductions; this is where type systems begin.
