---
id: analysis/variational-and-asymptotic-methods/singular-perturbation-theory
title: "Singular perturbation theory"
summary: "Perturbation problems where a small parameter multiplies the highest derivative, requiring matched or multiple scales."
prerequisites: [analysis/variational-and-asymptotic-methods/asymptotic-expansions]
tags: [perturbation-theory, asymptotics, multiple-scales]
aliases: [teoria delle perturbazioni singolari, perturbazioni singolari]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A perturbation problem is regular when setting the small parameter $\varepsilon$ to zero gives a problem of the same type, whose solution is the leading term of the answer. It is singular when $\varepsilon=0$ changes the nature of the problem, for instance by lowering the order of an equation. Then a naive expansion fails somewhere, and a more careful method is needed.

## Regular versus singular

In a regular problem the solution is expanded as $y\sim y_0+\varepsilon y_1+\varepsilon^2y_2+\cdots$ (an [asymptotic expansion](asymptotic-expansions.md) in powers of $\varepsilon$), and each term is found in turn by inserting the series and equating powers of $\varepsilon$. A problem is singular if:

- the small parameter multiplies the highest derivative, as in $\varepsilon y''+y'+y=0$, so that setting $\varepsilon=0$ loses a boundary condition;
- the domain is infinite or the expansion becomes non-uniform, with terms that grow so that $\varepsilon y_1$ is no longer small compared to $y_0$ (secular terms in oscillations);
- the solution has different structures on different length or time scales.

## Worked example: an algebraic equation

The simplest singular case is $\varepsilon x^2+x-1=0$. At $\varepsilon=0$ it has one root $x=1$, but for $\varepsilon\neq0$ it has two. The missing root is large: the balance $\varepsilon x^2\sim x$ gives $x\sim1/\varepsilon$. Rescaling $x=X/\varepsilon$ gives $X^2+X-\varepsilon=0$, which is regular in $\varepsilon$, with $X\approx\varepsilon-\varepsilon^2$ and $X\approx-1-\varepsilon+\varepsilon^2$. The first corresponds to the regular root $x_1$ (found more directly by iterating $x=1-\varepsilon x^2$), the second is the new one:

$$
x_1\approx1-\varepsilon+2\varepsilon^2,\qquad x_2\approx-\frac1\varepsilon-1+\varepsilon .
$$

Numerical check for $\varepsilon=0.01$: the exact roots are $\big(-1\pm\sqrt{1.04}\big)/0.02=0.99020$ and $-100.99$. The expansions give $1-0.01+0.0002=0.9902$ and $-100-1+0.01=-100.99$. A third check: the product of the roots is exactly $-1/\varepsilon=-100$, and $0.9902\times(-100.99)=-100.0$.

## Matched asymptotics and multiple scales

For differential equations there are two main strategies.

1. **Matched asymptotic expansions.** The domain is divided into an outer region, where the leading problem ($\varepsilon=0$) holds, and a thin inner region (a [boundary layer](mathematical-boundary-layers.md)), where the variable is rescaled, $X=x/\varepsilon^\alpha$, so that the highest derivative is restored. The two solutions are matched in an overlap region where both are valid.
2. **Multiple scales.** For problems like the weakly damped oscillator $\ddot y+y+2\varepsilon\dot y=0$, one introduces independent variables $\tau_0=t$, $\tau_1=\varepsilon t$ and chooses the amplitude's dependence on $\tau_1$ to remove secular terms. The result $y\approx A\,e^{-\varepsilon t}\cos t$ is uniformly valid up to times of order $1/\varepsilon$ and beyond.

## Uses

Singular perturbations appear in fluid dynamics (boundary layers at walls at high Reynolds number), in the WKB treatment of quantum mechanics where $\hbar$ multiplies the highest derivative (see the [WKB approximation](wkb-approximation.md)), in the motion of planets over long times, and in nonlinear oscillators. The check on any result is to substitute it back and verify that the residual is of higher order in $\varepsilon$ everywhere in the domain.
