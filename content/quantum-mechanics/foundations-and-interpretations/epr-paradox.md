---
id: quantum-mechanics/foundations-and-interpretations/epr-paradox
title: EPR paradox
summary: Argument by Einstein, Podolsky and Rosen that quantum mechanics is incomplete, based on correlated particles.
prerequisites:
  - quantum-mechanics/open-systems/partial-trace
tags: [quantum-mechanics, foundations, epr, entanglement, locality]
aliases: [paradosso EPR, paradosso di Einstein-Podolsky-Rosen]
references:
  - title: Einstein–Podolsky–Rosen paradox
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Einstein%E2%80%93Podolsky%E2%80%93Rosen_paradox
    license: CC-BY-SA-4.0
    note: Checked the 1935 dates, the reality criterion, the structure of the argument, Einstein's later version, Bohr's reply and Bohm's 1951 spin variant.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In May 1935 Albert Einstein, Boris Podolsky and Nathan Rosen published a short article asking whether the quantum description of physical reality can be considered complete. Their answer was no. They did not claim that quantum mechanics predicts wrong results. They claimed that a pair of correlated particles has properties that the quantum state does not mention. The argument is called a paradox, but it is better read as a deduction: from certain premises about reality and locality, incompleteness follows. The question is which premises to keep.

## The idea in words

Put one glove of a pair in each of two boxes and send the boxes far apart. Opening one box and finding a left glove tells you at once that the other holds a right glove. Nothing travels between the boxes, because the gloves were left and right from the start.

Quantum mechanics allows pairs of particles that are correlated in the same perfect way, but for *several* quantities at once, including quantities that cannot have definite values together in any quantum state. If the glove explanation holds for each of them, then the distant particle had all those values from the start. The quantum state does not contain them, so it leaves something out.

## The premises

The argument rests on the following statements. The wording is ours.

1. **Completeness condition.** A theory is complete only if every element of physical reality has a counterpart in it.
2. **Reality criterion.** If the value of a quantity can be predicted with certainty, without disturbing the system in any way, then there is an element of reality corresponding to that quantity. This is a sufficient condition, not a definition of reality.
3. **Locality.** When two systems no longer interact, nothing done to the first makes a real change in the second.
4. **Quantum predictions.** The perfect correlations given by the quantum state are correct.

Position $x$ and momentum $p$ along one axis satisfy $xp - px = \mathrm i\hbar$, so they have no common eigenstate: no quantum state assigns sharp values to both. The same holds for two different components of a spin one-half.

## The original argument: position and momentum

Take two particles on a line, with positions $x_1, x_2$ (in metres) and momenta $p_1, p_2$ (in $\mathrm{kg\,m/s}$). The separation $x_1-x_2$ and the total momentum $p_1+p_2$ do commute:

$$
[x_1-x_2,\;p_1+p_2] = [x_1,p_1]-[x_2,p_2] = \mathrm i\hbar-\mathrm i\hbar = 0
$$

The mixed terms vanish because operators of different particles commute. Nothing therefore forbids a state in which both are as sharp as we like, say $x_1-x_2 = d$ and $p_1+p_2 = 0$. The argument now has three steps.

- Measure $x_1$. The value $x_2 = x_1-d$ can be predicted with certainty. By locality particle 2 was not disturbed. By the reality criterion, $x_2$ is an element of reality.
- Measure $p_1$ instead. The value $p_2 = -p_1$ can be predicted with certainty, and $p_2$ is an element of reality for the same reason.
- By locality, what is real about particle 2 cannot depend on which measurement was chosen far away. So $x_2$ and $p_2$ are both real. No quantum state contains both values, hence the description is incomplete.

Only one of the two measurements can be made on a given pair. EPR saw this objection and answered that it would make the reality of $x_2$ and $p_2$ depend on a measurement performed on the *other* system, which they considered unreasonable. This is where locality does the work.

## Bohm's version: two spins

In 1951 David Bohm recast the example with spins, which is the form used today. Two spin one-half particles, $A$ and $B$, are in the **singlet** state

$$
|S\rangle = \frac{1}{\sqrt2}\big(|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle\big)
$$

Here $\uparrow$ and $\downarrow$ are the two results along $z$, and the first arrow refers to $A$. Measuring the spin along a unit vector $\vers n$, in units of $\hbar/2$, gives $\pm1$ and is represented by $\sigma_n = n_x\sigma_x+n_y\sigma_y+n_z\sigma_z$, where $\sigma_x|\!\uparrow\rangle = |\!\downarrow\rangle$, $\sigma_x|\!\downarrow\rangle = |\!\uparrow\rangle$, $\sigma_y|\!\uparrow\rangle = \mathrm i|\!\downarrow\rangle$, $\sigma_y|\!\downarrow\rangle = -\mathrm i|\!\uparrow\rangle$, $\sigma_z|\!\uparrow\rangle = |\!\uparrow\rangle$ and $\sigma_z|\!\downarrow\rangle = -|\!\downarrow\rangle$.

**Perfect anticorrelation along every axis.** Leave out the factor $1/\sqrt2$ and act on each particle in turn:

| operator | acting on $A$ | acting on $B$ |
|---|---|---|
| $\sigma_x$ | $\lvert\downarrow\downarrow\rangle-\lvert\uparrow\uparrow\rangle$ | $\lvert\uparrow\uparrow\rangle-\lvert\downarrow\downarrow\rangle$ |
| $\sigma_y$ | $\mathrm i\lvert\downarrow\downarrow\rangle+\mathrm i\lvert\uparrow\uparrow\rangle$ | $-\mathrm i\lvert\uparrow\uparrow\rangle-\mathrm i\lvert\downarrow\downarrow\rangle$ |
| $\sigma_z$ | $\lvert\uparrow\downarrow\rangle+\lvert\downarrow\uparrow\rangle$ | $-\lvert\uparrow\downarrow\rangle-\lvert\downarrow\uparrow\rangle$ |

In each row the second result is minus the first. By linearity, for every direction $\vers n$,

$$
(\sigma_n\otimes\mathbb 1)\,|S\rangle = -(\mathbb 1\otimes\sigma_n)\,|S\rangle
$$

Multiply by $\sigma_n\otimes\mathbb 1$ and use $\sigma_n^2 = \mathbb 1$. This gives $(\sigma_n\otimes\sigma_n)|S\rangle = -|S\rangle$: the product of the two results along any common axis is $-1$ with certainty.

**Each particle alone.** The [partial trace](../open-systems/partial-trace.md) over $A$ gives $\rho_B = \tfrac12\mathbb 1$. Taken alone, $B$ gives $+1$ or $-1$ with probability $1/2$ along every axis. The state predicts nothing about $B$, yet a measurement on $A$ allows a certain prediction. Applying the EPR premises to the axes $x$ and $z$, the $x$ and $z$ components of the spin of $B$ are both elements of reality, although $\sigma_x\sigma_z\neq\sigma_z\sigma_x$.

## Worked example: how sharp must the correlation be?

The state with exactly sharp $x_1-x_2$ and $p_1+p_2$ cannot be normalized. A proper state is the Gaussian

$$
\psi(x_1,x_2)\propto\exp\!\Big[-\frac{(x_1-x_2)^2}{4s^2}-\frac{(x_1+x_2)^2}{16L^2}\Big]
$$

Here $s$ is the spread (standard deviation) of $x_1-x_2$, $L$ that of the midpoint, and $d=0$ for simplicity. The midpoint and the separation are independent, so $x_1$ and $x_2$ each have variance $V = L^2+s^2/4$, and their covariance is $C = L^2-s^2/4$. For a Gaussian, once $x_1$ is known, the remaining variance of $x_2$ is $V-C^2/V$. The total momentum has spread $\hbar/2L$, and the same algebra applies to the momenta. The results are

$$
\Delta(x_2|x_1) = \frac{s}{\sqrt{1+s^2/4L^2}},\qquad \Delta(p_2|p_1) = \frac{\hbar}{2L}\,\frac{1}{\sqrt{1+s^2/4L^2}}
$$

Take $s = 1\unit{nm}$ and $L = 5\unit{nm}$. Then $\Delta(x_2|x_1) = 0.995\unit{nm}$ and $\Delta(p_2|p_1) = 1.049\times10^{-26}\unit{kg\,m/s}$. Their product is $1.04\times10^{-35}\unit{J\,s}$, while $\hbar/2 = 5.27\times10^{-35}\unit{J\,s}$. The errors with which we can infer $x_2$ *or* $p_2$ multiply to only $0.198$ of the minimum that any single quantum state of particle 2 allows.

![Gaussian pair with s = 1 nm and L = 5 nm. The contours contain most of the joint probability of the two positions (left) and of the two momenta (right). A result for particle 1, dashed line, leaves only the narrow range marked by the bar for particle 2](../../../figures/quantum-mechanics/foundations-and-interpretations/epr-correlations.svg)

## Checks

**Uncertainty is respected.** The two inferred errors refer to different experiments on different pairs. Without information from particle 1, the spreads are $5.02\unit{nm}$ and $5.30\times10^{-26}\unit{kg\,m/s}$, whose product, $2.7\times10^{-34}\unit{J\,s}$, lies above $\hbar/2$.

**Limits.** In general the product is $\frac{\hbar}{2}\,\frac{s/L}{1+s^2/4L^2}$; the units are those of $\hbar$. For $s/L\to0$ it tends to zero, the ideal EPR case. For $s = 2L$ the covariance vanishes, $\psi$ is a product of two functions, and the product is exactly $\hbar/2$: no correlation, no argument.

**No message is sent.** The state $\rho_B$ is the same whatever is done to $A$. The person at $B$ cannot tell which measurement was made, or whether any was made.

## Responses

Bohr replied in October 1935. He agreed that there is no mechanical disturbance of particle 2, but held that the choice of measurement on particle 1 fixes the conditions under which predictions about particle 2 have a meaning, so the two elements of reality cannot be combined.

Einstein later preferred a version without the reality criterion. Different measurements on $A$ lead to different quantum states for $B$. If the real situation of $B$ does not depend on what is done at $A$, then one real situation corresponds to several quantum states, and the state is not a complete description of it.

Each interpretation gives up or reinterprets something. Bohmian mechanics accepts that the quantum state is incomplete and adds particle positions, but drops locality. Views that take collapse as a physical process also drop premise 3. In the many-worlds view a measurement does not have one single result, which changes what "predict with certainty" means. Copenhagen-type and QBist views question the reality criterion. EPR hoped for another way, a local completion of the theory. *Bell's theorem* shows, under assumptions stated there, that such a completion cannot reproduce all quantum predictions.

## Common mistakes

- **"EPR proved quantum mechanics wrong."** They accepted its predictions and questioned its completeness.
- **"EPR allows faster-than-light signals."** The unchanged $\rho_B$ excludes this.
- **"The perfect correlations are already inexplicable."** They are not. Predetermined opposite values explain equal-axis results in the singlet completely. The difficulty appears only when different axes are compared.
- **"One spin component is shown to depend on the distant choice."** The argument *assumes* that it does not.

## Connections

This page uses the reduced state from the [partial trace](../open-systems/partial-trace.md) and the correlated states of a [tensor product](../../algebra/linear-algebra/tensor-product.md). *Bell's theorem* turns the locality premise into a testable inequality, and the *CHSH inequality* gives it a form suited to experiment. The singlet is also the standard resource in *entanglement* and *quantum teleportation*.
