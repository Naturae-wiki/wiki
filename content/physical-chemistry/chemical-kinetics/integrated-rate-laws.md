---
id: physical-chemistry/chemical-kinetics/integrated-rate-laws
title: "Integrated rate laws"
summary: "Concentration against time for zero-, first- and second-order reactions, half-lives, and the linear plots used to recognise the order."
prerequisites: [physical-chemistry/chemical-kinetics/rate-laws-and-reaction-order]
tags: [chemical-kinetics, integrated-rate-law, half-life, first-order, second-order]
aliases: ["Leggi cinetiche integrate", "Equazioni cinetiche integrate", "Tempo di dimezzamento"]
references:
  - title: "Chemistry 2e, Integrated Rate Laws"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68791/index.cnxml"
    license: "CC-BY-4.0"
    note: "Integrated laws, half-lives and linear plots for orders 0, 1 and 2; rate constant of the isomerisation of cyclopropane at 499 °C."
  - title: "Rate equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rate_equation"
    license: "CC-BY-SA-4.0"
    note: "Half-life for a general order n different from 1, and first order as a separate limiting case."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A rate law says how fast a reaction goes for the concentrations present now. In the laboratory the question is usually another one: how much reactant will be left after an hour, or how long must we wait for $95\%$ conversion? To answer it the rate law has to be added up over time, moment by moment, while the concentration that controls the rate is itself changing. The result is an **integrated rate law**, an equation for concentration against time.

Integrated laws also work in the opposite direction. Each order produces a curve of a different shape, and a suitable change of variable turns one of them, and no other, into a straight line. A single run followed over time can thus reveal the order and the rate constant.

## The equation to solve

Consider a reaction $a\,\mathrm{A} \rightarrow \text{products}$ whose rate depends only on A, with order $n$: $v = k[\mathrm{A}]^n$. By the definition of the [rate of reaction](rate-of-reaction.md), $v = -\frac1a\,\dd[\mathrm{A}]/\dd t$. Therefore

$$
-\frac{\dd[\mathrm{A}]}{\dd t} = k_\mathrm{A}[\mathrm{A}]^n, \qquad k_\mathrm{A} = a\,k
$$

The constant $k_\mathrm{A}$ refers to the consumption of A. When $a = 1$ it is the same as $k$; when $a = 2$ it is twice as large. Books that write the equation directly with $k$ are using $k_\mathrm{A}$, or assuming $a=1$.

We also assume that volume and temperature are constant and that the reverse reaction is negligible. At $t=0$ the concentration is $[\mathrm{A}]_0$. The equation is separable: all the terms in $[\mathrm{A}]$ can be moved to one side and the time to the other, and then both sides are integrated.

## Order zero

With $n = 0$ the rate of consumption is constant, $\dd[\mathrm{A}] = -k_\mathrm{A}\,\dd t$. Integrating from $0$ to $t$,

$$
[\mathrm{A}] = [\mathrm{A}]_0 - k_\mathrm{A}t
$$

The graph is a straight line that reaches zero at $t = [\mathrm{A}]_0/k_\mathrm{A}$. After that time the formula would give negative concentrations and no longer applies. In practice the reaction leaves zero order somewhat earlier, because the condition behind it (for example a surface completely covered by A) fails when A becomes scarce.

## Order one

With $n=1$, dividing by $[\mathrm{A}]$ gives

$$
\int_{[\mathrm{A}]_0}^{[\mathrm{A}]}\frac{\dd c}{c} = -\int_0^t k_\mathrm{A}\,\dd t'
\qquad\Rightarrow\qquad
\ln\frac{[\mathrm{A}]}{[\mathrm{A}]_0} = -k_\mathrm{A}t
$$

or, taking the exponential,

$$
[\mathrm{A}] = [\mathrm{A}]_0\,e^{-k_\mathrm{A}t}
$$

In equal times the concentration falls by equal *factors*. Only the ratio $[\mathrm{A}]/[\mathrm{A}]_0$ appears, so any quantity proportional to the concentration (an absorbance, a partial pressure of A) can be used without converting it. The [law of radioactive decay](../../nuclear-physics/decays/radioactive-decay-law.md) is the same equation, although there the constant does not depend on temperature.

## Order two

With $n=2$,

$$
\int_{[\mathrm{A}]_0}^{[\mathrm{A}]}\frac{\dd c}{c^2} = \left[-\frac1c\right]_{[\mathrm{A}]_0}^{[\mathrm{A}]} = -k_\mathrm{A}t
\qquad\Rightarrow\qquad
\frac{1}{[\mathrm{A}]} = \frac{1}{[\mathrm{A}]_0} + k_\mathrm{A}t
$$

Solving for the concentration, $[\mathrm{A}] = [\mathrm{A}]_0/(1+k_\mathrm{A}[\mathrm{A}]_0t)$. At long times, when $k_\mathrm{A}[\mathrm{A}]_0t\gg1$, this becomes $[\mathrm{A}]\approx1/(k_\mathrm{A}t)$: the concentration left no longer depends on how much there was at the start.

**Two different reactants.** For $\mathrm{A+B\rightarrow products}$ with $v = k[\mathrm{A}][\mathrm{B}]$, let $x$ be the concentration that has reacted, so that $\dd x/\dd t = k([\mathrm{A}]_0-x)([\mathrm{B}]_0-x)$. If $[\mathrm{A}]_0\ne[\mathrm{B}]_0$, partial fractions give

$$
\frac{1}{([\mathrm{A}]_0-x)([\mathrm{B}]_0-x)} = \frac{1}{[\mathrm{B}]_0-[\mathrm{A}]_0}\left(\frac{1}{[\mathrm{A}]_0-x}-\frac{1}{[\mathrm{B}]_0-x}\right)
$$

and integrating from $x=0$,

$$
\frac{1}{[\mathrm{B}]_0-[\mathrm{A}]_0}\,\ln\frac{[\mathrm{A}]_0\,[\mathrm{B}]}{[\mathrm{B}]_0\,[\mathrm{A}]} = kt
$$

As a check, let B be in large excess: $[\mathrm{B}]\approx[\mathrm{B}]_0$ and $[\mathrm{B}]_0-[\mathrm{A}]_0\approx[\mathrm{B}]_0$. The formula reduces to $\ln([\mathrm{A}]_0/[\mathrm{A}]) = k[\mathrm{B}]_0t$, the pseudo-first-order law of the isolation method. If instead $[\mathrm{A}]_0=[\mathrm{B}]_0$, the two concentrations stay equal and the simple second-order law holds.

## Half-lives

The **half-life** $t_{1/2}$ is the time in which the concentration of A falls to half the value it had at the start of the interval considered. Setting $[\mathrm{A}]=[\mathrm{A}]_0/2$ in each law:

| Order | Integrated law | Half-life | Straight-line plot | Slope |
|---|---|---|---|---|
| 0 | $[\mathrm{A}]=[\mathrm{A}]_0-k_\mathrm{A}t$ | $\dfrac{[\mathrm{A}]_0}{2k_\mathrm{A}}$ | $[\mathrm{A}]$ against $t$ | $-k_\mathrm{A}$ |
| 1 | $\ln[\mathrm{A}]=\ln[\mathrm{A}]_0-k_\mathrm{A}t$ | $\dfrac{\ln2}{k_\mathrm{A}}$ | $\ln[\mathrm{A}]$ against $t$ | $-k_\mathrm{A}$ |
| 2 | $\dfrac1{[\mathrm{A}]}=\dfrac1{[\mathrm{A}]_0}+k_\mathrm{A}t$ | $\dfrac{1}{k_\mathrm{A}[\mathrm{A}]_0}$ | $1/[\mathrm{A}]$ against $t$ | $+k_\mathrm{A}$ |

A constant half-life is the signature of first order. For order zero each successive half-life is half the previous one, and for order two it is double. The same calculation for any order $n\ne1$ gives

$$
t_{1/2} = \frac{2^{\,n-1}-1}{(n-1)\,k_\mathrm{A}\,[\mathrm{A}]_0^{\,n-1}}
$$

which returns the first and third lines of the table for $n=0$ and $n=2$. So the logarithm of $t_{1/2}$, plotted against that of $[\mathrm{A}]_0$, has slope $1-n$: another way to measure an order.

![Left: fraction of reactant left against time in units of the first half-life, for orders 0, 1 and 2. The curves cross at one half and then separate: order 0 finishes at two half-lives, order 2 has a long tail. Right: the logarithm of the same fractions is a straight line only for order 1.](../../../figures/physical-chemistry/chemical-kinetics/integrated-laws-and-test-plots.svg)

## Worked example: a first-order gas reaction

Cyclopropane rearranges to propene, its isomer, in a first-order reaction with $k = 5.95\times10^{-4}\unit{s^{-1}}$ at $499\,^\circ\mathrm{C}$. Here $a=1$. The half-life is

$$
t_{1/2} = \frac{0.6931}{5.95\times10^{-4}\unit{s^{-1}}} = 1.16\times10^{3}\unit{s} \approx 19\unit{min}
$$

To convert $95\%$ of the gas, $[\mathrm{A}]/[\mathrm{A}]_0 = 0.05$, so $t = \ln20/k = 5.03\times10^3\unit{s}$, or $84\unit{min}$. A quick check: $95\%$ conversion lies between four half-lives ($93.75\%$) and five ($96.9\%$), and $5.03/1.16 = 4.3$. The result does not depend on the initial pressure, as long as the pressure is not so low that the reaction ceases to be first order.

## Worked example: recognising the order

A reactant A is followed in solution. The data are constructed, with an uncertainty of about $0.5\%$.

| $t$ / s | $[\mathrm{A}]$ / $\mathrm{(mol/L)}$ | $\ln([\mathrm{A}]\,/\,\mathrm{(mol/L)})$ | $1/[\mathrm{A}]$ / $\mathrm{(L/mol)}$ |
|---|---|---|---|
| 0 | 0.1000 | −2.303 | 10.00 |
| 100 | 0.0668 | −2.706 | 14.97 |
| 200 | 0.0498 | −3.000 | 20.08 |
| 400 | 0.0334 | −3.399 | 29.94 |
| 800 | 0.0199 | −3.917 | 50.25 |

The slope of the logarithm falls from $-4.0\times10^{-3}\unit{s^{-1}}$ in the first interval to $-1.3\times10^{-3}\unit{s^{-1}}$ in the last, so the reaction is not first order. The slopes of $1/[\mathrm{A}]$ in the four intervals are $0.0497$, $0.0511$, $0.0493$ and $0.0508\unit{L\,mol^{-1}\,s^{-1}}$, constant within the errors. The reaction is second order, and a least-squares line gives $k_\mathrm{A} = 0.0503\unit{L\,mol^{-1}\,s^{-1}}$.

The half-lives agree: the concentration halves in about $200\unit{s}$, from $0.100$ to $0.050\unit{mol/L}$, and the next halving, to $0.025\unit{mol/L}$, takes about $400\unit{s}$ more: it falls between the readings at $400$ and $800\unit{s}$. The formula gives $1/(0.0503\times0.100) = 199\unit{s}$ for the first one.

## Common mistakes and limits

- **Judging from too little conversion.** Up to the first half-life the three curves of the figure stay close together, and a few per cent of experimental error can hide the difference. Follow the reaction for at least two or three half-lives before deciding on an order.
- **Applying $\ln2/k$ to every reaction.** It holds for first order. For other orders the half-life changes as the reaction proceeds.
- **Forgetting the factor $a$.** For $\mathrm{2\,A\rightarrow products}$ with $v=k[\mathrm{A}]^2$, the slope of $1/[\mathrm{A}]$ is $2k$.
- **Plotting the wrong quantity.** For a second-order test, an absorbance or a total pressure must first be converted into the concentration of A.
- **Ignoring the reverse reaction.** If the reaction stops at an equilibrium with some A left, $[\mathrm{A}]$ tends to a value different from zero, and all these plots bend at long times.

Dimensions give a quick check of any formula of this kind: $k_\mathrm{A}t$ must have the unit of $[\mathrm{A}]$ for order 0, no unit for order 1, and the unit of $1/[\mathrm{A}]$ for order 2.

## Connections

The starting point is the [rate law](rate-laws-and-reaction-order.md), and the technique is the separation of variables of [first-order differential equations](../../differential-equations/ordinary-differential-equations/first-order-odes.md). With a reverse reaction the same method leads to *reversible reactions and relaxation methods*. Several reactions in sequence give coupled equations, which the *steady-state approximation* simplifies. In photochemistry the first-order law describes the decay of excited molecules, whose lifetime is $1/k$, the time to fall to $1/e$ of the initial value.
