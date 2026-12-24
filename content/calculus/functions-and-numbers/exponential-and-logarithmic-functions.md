---
id: calculus/functions-and-numbers/exponential-and-logarithmic-functions
title: "Exponential and logarithmic functions"
summary: "Growth in proportion to size, the number e, and the logarithm as the inverse that turns products into sums."
prerequisites: [calculus/functions-and-numbers/functions-and-graphs]
tags: [exponential, logarithm, euler-number]
aliases: ["Funzioni esponenziali e logaritmiche", "Numero di Nepero", "Logaritmo naturale"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-riemann.tex, section The logarithm and the exponential: existence, laws, real powers, change of base, limit for the exponential"
  - title: "Active Prelude to Calculus"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/prep"
    license: "CC-BY-SA-4.0"
    note: "sec-exp-e and sec-exp-log-properties: natural base, laws of logarithms, solving exponential equations"
---

Some quantities grow by addition: a tap fills a tank by the same number of litres every minute. Others grow by multiplication: each bacterium divides, so a culture twice as large gains twice as many cells in the same time. Exponential functions describe the second kind, where equal times bring equal *factors*. The logarithm asks the reverse question: how long until the quantity has been multiplied by a given factor? Because it converts factors into times, and successive times add, the logarithm turns multiplication into addition.

## Powers with real exponents

Fix a base $b>0$. For a positive integer $n$, $b^n$ is a product of $n$ factors. Set $b^0=1$, $b^{-n}=1/b^n$, and $b^{m/n}=\sqrt[n]{b^m}$ for integers $m$ and $n\ge1$. These choices are forced by the wish to keep the rule $b^{x+y}=b^xb^y$; for instance $b^{1/2}b^{1/2}$ must be $b$.

For irrational $x$ the completeness of the [real numbers](real-numbers.md) helps. If $b>1$, define

$$
b^x=\sup\{b^q : q \text{ rational},\ q\le x\},
$$

and for $0<b<1$ put $b^x=(1/b)^{-x}$; finally $1^x=1$. So $2^{\sqrt2}$ is approached by $2^{1.4}\approx2.639$, $2^{1.41}\approx2.657$, $2^{1.414}\approx2.665$.

**Properties.** For $a,b>0$ and all real $x,y$:

$$
b^{x+y}=b^xb^y,\qquad (b^x)^y=b^{xy},\qquad (ab)^x=a^xb^x .
$$

The **exponential function** with base $b\neq1$ is $x\mapsto b^x$, from $\mathbb R$ to $(0,\infty)$. It is continuous and bijective, strictly increasing for $b>1$ and strictly decreasing for $0<b<1$. We use these facts without proof. For rational exponents the laws follow from counting factors; a clean proof for real exponents constructs the logarithm first, as an integral, once the [Fundamental theorem of calculus](../integrals/fundamental-theorem-of-calculus.md) is available.

The law of addition contains the idea of proportional growth. If $f(t)=Cb^t$ with $C\neq0$, then

$$
\frac{f(t+h)}{f(t)}=\frac{Cb^{t+h}}{Cb^t}=b^h ,
$$

which does not depend on $t$. The change over a step $h$ is $f(t+h)-f(t)=(b^h-1)f(t)$, a fixed multiple of the current size.

## The number e

Which base is the natural one? Let a quantity $1$ grow for one unit of time at a rate of 100% per unit. Added once at the end, the growth gives $2$. Added in $n$ equal steps, each on the amount already reached, it gives

$$
e_n=\left(1+\frac1n\right)^n .
$$

Numerically $e_1=2$, $e_{12}\approx2.6130$, $e_{365}\approx2.7146$. The values rise more and more slowly.

**Theorem.** The sequence $e_n$ is increasing, and $e_n<3$ for all $n$.

**Proof.** By the binomial formula the term with $1/n^k$ is

$$
\binom nk\frac1{n^k}=\frac{n(n-1)\cdots(n-k+1)}{k!\,n^k}=\frac1{k!}\left(1-\frac1n\right)\left(1-\frac2n\right)\cdots\left(1-\frac{k-1}n\right),
$$

and $e_n$ is the sum of these for $k=0,1,\dots,n$. When $n$ is replaced by $n+1$, every bracket increases, so no term decreases, and one more positive term is added. Hence $e_{n+1}>e_n$.

The brackets are at most $1$, so each term is at most $1/k!$. For $k\ge1$ we have $k!=1\cdot2\cdot3\cdots k\ge2^{k-1}$. Therefore

$$
e_n\le1+\sum_{k=1}^n\frac1{2^{k-1}}=1+2-\frac1{2^{n-1}}<3 .\qquad\blacksquare
$$

An increasing sequence that is bounded above converges to its supremum. That limit is the number

$$
e=\lim_{n\to\infty}\left(1+\frac1n\right)^n=2.71828\ldots
$$

More generally, and again without proof here, $(1+x/n)^n\to e^x$ for every real $x$: continuous growth at rate $x$ multiplies by $e^x$. What singles out this base in calculus is that the slope of $e^x$ at each point equals its height, so the function is its own derivative; see [Derivatives of elementary functions](../derivatives/derivatives-of-elementary-functions.md).

## The logarithm and its laws

Since $x\mapsto b^x$ is a bijection from $\mathbb R$ onto $(0,\infty)$, it has an inverse, by the theorem in [Functions and graphs](functions-and-graphs.md). This is the **logarithm to base $b$**, for $b>0$ and $b\neq1$:

$$
y=\log_b u\quad\Longleftrightarrow\quad b^y=u ,\qquad u>0 .
$$

Its domain is $(0,\infty)$ and its range is $\mathbb R$. The **natural logarithm** is $\ln=\log_e$. The graphs of $e^x$ and $\ln x$ are mirror images in the line $y=x$.

![The exponential $e^x$ and its inverse $\ln x$ are reflections of each other in the dashed line. The point $(1,e)$ on the first corresponds to $(e,1)$ on the second.](../../../figures/calculus/functions-and-numbers/exponential-and-logarithm.svg)

**Theorem.** For $u,v>0$ and real $s$,

$$
\log_b(uv)=\log_bu+\log_bv,\qquad \log_b\frac uv=\log_bu-\log_bv,\qquad \log_b(u^s)=s\log_bu .
$$

If also $c>0$ and $c\neq1$, then $\log_bu=\dfrac{\log_cu}{\log_cb}$.

**Proof.** Let $x=\log_bu$ and $y=\log_bv$, so $u=b^x$ and $v=b^y$. Then $uv=b^{x+y}$, which says $\log_b(uv)=x+y$. Similarly $u/v=b^xb^{-y}=b^{x-y}$, and $u^s=(b^x)^s=b^{sx}$; read off the exponents. For the last claim, take $\log_c$ of $u=b^x$ and use the third law: $\log_cu=x\log_cb$. Here $\log_cb\neq0$ because $b\neq1$, so we may divide. $\blacksquare$

Applying the inverse relation to $b=e^{\ln b}$ gives $b^x=e^{x\ln b}$. All exponential functions are thus horizontal rescalings of $e^x$, reflected as well when $b<1$, and one base suffices.

## Exponentials outgrow powers

For $b>1$ the exponential function eventually exceeds every power of the variable, however slowly it starts. Write $b=1+h$ with $h>0$. For an integer $n\ge2$ all the terms of the binomial formula for $(1+h)^n$ are positive, so keeping only the one with $h^2$ gives

$$
b^n\ge\frac{n(n-1)}2h^2,\qquad\text{hence}\qquad \frac{b^n}n\ge\frac{(n-1)h^2}2\to\infty .
$$

For a power $n^k$ with $k$ a positive integer, apply this to the base $b^{1/k}$, which is also greater than $1$:

$$
\frac{b^n}{n^k}=\left(\frac{(b^{1/k})^n}{n}\right)^k\to\infty .
$$

The same holds for a real variable: if $n\le x<n+1$ with $n\ge1$, then $x<2n$, so $b^x/x^k\ge b^n/(2n)^k=2^{-k}\,b^n/n^k\to\infty$.

The word "eventually" matters. With $b=1.01$ and $n=100$ we have $1.01^{100}\approx2.70$, far below $100$. The exponential overtakes $n$ for good only at $n=652$, but at $n=1000$ it is already about $20959$. Read backwards, the result says that logarithms grow very slowly: $\ln x$ tends to infinity, yet $\ln x/x\to0$ (put $x=e^y$, so that the quotient is $y/e^y$). Multiplying $x$ by a thousand adds only $\ln1000\approx6.91$ to its logarithm. This is why logarithmic scales are used to show very small and very large quantities on one axis: equal distances on such a scale stand for equal ratios.

## Worked example: from two measurements to a law

A culture has $500$ cells at time $t=0$ and $1200$ at $t=3$ hours. Assume that it grows exponentially, $N(t)=500\,e^{kt}$. When will it have doubled, and how large is it after $5$ hours?

From $1200=500\,e^{3k}$ we get $e^{3k}=2.4$, so

$$
k=\frac{\ln2.4}{3}\approx\frac{0.8755}{3}\approx0.2918\ \text{per hour}.
$$

The doubling time $T$ satisfies $e^{kT}=2$, so $T=\ln2/k\approx0.6931/0.2918\approx2.38$ hours. After five hours, $N(5)=500\,e^{5k}=500\cdot2.4^{5/3}\approx2151$.

*Check.* Equal times must bring equal factors, so $N(6)=500\cdot2.4^2=2880$, and $N(5)$ should lie between $1200$ and $2880$, as it does. In terms of doublings, five hours are $5/2.375\approx2.105$ doubling times, and $500\cdot2^{2.105}\approx2151$. Joining the two measurements by a straight line would give only $500+5\cdot\frac{700}3\approx1667$. The model has limits, of course: no culture grows exponentially for ever, because food and space run out.

## Common mistakes and where it leads

- **Splitting the logarithm of a sum.** $\ln(u+v)$ is not $\ln u+\ln v$ in general: $\ln(1+1)\approx0.693$, whereas $\ln1+\ln1=0$.
- **Ignoring the domain.** The law $\ln(x^2)=2\ln x$ needs $x>0$. For $x\neq0$ of either sign, $\ln(x^2)=2\ln|x|$.
- **Confusing $e^x$ with $x^e$, or $2^x$ with $x^2$.** The variable is in the exponent in one and in the base in the other. At $x=10$, $2^x=1024$ and $x^2=100$.
- **Adding percentages.** Growing by 10% twice gives the factor $1.1^2=1.21$, not $1.2$.

Combinations of $e^x$ and $e^{-x}$ give the [Hyperbolic functions](hyperbolic-functions.md), and an imaginary exponent leads to rotations in [Complex numbers](complex-numbers.md). With a negative rate the same function describes the [Radioactive decay law](../../nuclear-physics/decays/radioactive-decay-law.md), where the doubling time becomes a half-life.
