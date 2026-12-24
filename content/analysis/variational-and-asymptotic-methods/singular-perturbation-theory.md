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

Many problems can be solved exactly once some small quantity is set to zero: no friction, no viscosity, no wavelength. The hope is then to add the small effect as a correction. Often this works. Sometimes the zero problem is a different *kind* of problem: it has fewer solutions, it cannot meet all the boundary conditions, or its corrections grow until they are no longer corrections. The perturbation is then called **singular**. The picture to keep in mind is a small force that acts for a very long time, or in a very narrow place: small does not mean negligible everywhere. This page shows how to recognise a singular problem and how to repair the expansion, first on a quadratic equation and then on an oscillator with weak friction.

## Regular and singular problems

Let $\varepsilon$ be a small dimensionless parameter and $y(x;\varepsilon)$ the solution of some problem. A **regular** perturbation problem is one in which a single [asymptotic expansion](asymptotic-expansions.md)

$$
y(x;\varepsilon)\sim y_0(x)+\varepsilon\,y_1(x)+\varepsilon^2y_2(x)+\cdots
$$

holds with the same accuracy over the whole domain (it is *uniform* in $x$). One inserts it, collects equal powers of $\varepsilon$ and solves the resulting problems in turn. The first is the problem with $\varepsilon=0$.

A problem is **singular** when no such expansion covers everything. Three signs give it away:

- $\varepsilon$ multiplies the highest power or the highest derivative. In $\varepsilon y''+y'+y=0$, setting $\varepsilon=0$ leaves a first-order equation, which in general cannot satisfy two boundary conditions.
- The corrections grow. If $y_1$ contains a term proportional to $t$, then $\varepsilon y_1$ is as large as $y_0$ when $t\sim1/\varepsilon$.
- The solution lives on two very different scales of length or time.

The parameter must be dimensionless. "Small friction" means nothing until it is compared with something else, and that comparison often shows where the trouble will be.

## A missing root

The simplest example has no derivatives:

$$
\varepsilon x^2+x-1=0 .
$$

For $\varepsilon=0$ the only root is $x=1$, yet for every small $\varepsilon\neq0$ there are two. To find the lost one, ask which two terms can balance while the third stays small. This is the method of **dominant balance**.

| balance | size of $x$ | neglected term | verdict |
|---|---|---|---|
| $x\sim1$ | $1$ | $\varepsilon x^2\sim\varepsilon$, small | consistent |
| $\varepsilon x^2\sim x$ | $1/\varepsilon$ | $1$, small against $1/\varepsilon$ | consistent |
| $\varepsilon x^2\sim1$ | $\varepsilon^{-1/2}$ | $x\sim\varepsilon^{-1/2}$, large | impossible |

The first balance gives the regular root. Iterating $x=1-\varepsilon x^2$ from $x=1$ yields $1-\varepsilon$, then $1-\varepsilon(1-\varepsilon)^2$, so

$$
x_1=1-\varepsilon+2\varepsilon^2+O(\varepsilon^3).
$$

The second balance says that the other root is of size $1/\varepsilon$. Rescale to make it of order one: $x=X/\varepsilon$ turns the equation into $X^2+X-\varepsilon=0$, which is regular. Put $X=-1+a\varepsilon+b\varepsilon^2$. At order $\varepsilon$, $-2a+a-1=0$, so $a=-1$. At order $\varepsilon^2$, $a^2-2b+b=0$, so $b=1$. Dividing by $\varepsilon$,

$$
x_2=-\frac1\varepsilon-1+\varepsilon+O(\varepsilon^2).
$$

For $\varepsilon=0.01$ the exact roots are $0.990195$ and $-100.990195$; the formulas give $0.9902$ and $-100.99$. The left panel of the figure shows why a naive expansion misses the second root: it runs off to infinity as $\varepsilon\to0$.

![Left: the sizes of the two roots against ε on logarithmic scales; one tends to 1, the other grows as 1/ε. Right: an oscillator with weak damping, ε = 0.05. The naive two-term expansion (dashed) follows the exact motion (solid) for a few swings and then grows without limit, while the two-scale result (circles) stays close at all times.](../../../figures/analysis/variational-and-asymptotic-methods/secular-growth-and-missing-root.svg)

## Corrections that grow: secular terms

Now take a [damped oscillator](../../mechanics/oscillations/damped-oscillator.md) of mass $m$, spring constant $k$ and friction coefficient $b$. With $\omega_0=\sqrt{k/m}$, the dimensionless time $t=\omega_0T$, where $T$ is time in seconds, and $\varepsilon=b/(2m\omega_0)$, the equation of motion is

$$
\ddot y+2\varepsilon\dot y+y=0,\qquad y(0)=1,\quad\dot y(0)=0 .
$$

Insert $y=y_0+\varepsilon y_1+\cdots$. At order one, $\ddot y_0+y_0=0$ gives $y_0=\cos t$. At order $\varepsilon$,

$$
\ddot y_1+y_1=-2\dot y_0=2\sin t .
$$

The right-hand side drives the oscillator exactly at its own frequency, so the response grows. The solution with $y_1(0)=\dot y_1(0)=0$ is $y_1=\sin t-t\cos t$. The naive result is therefore

$$
y\approx\cos t+\varepsilon(\sin t-t\cos t).
$$

The term $\varepsilon t\cos t$ is called **secular**, from the Latin for "age", because astronomers met such terms in planetary motions followed over centuries. It is not wrong: it is the start of the Taylor series of $e^{-\varepsilon t}\cos t$. But a truncated Taylor series is useless once $\varepsilon t\sim1$.

## Multiple scales

The cure is to admit that there are two clocks: the fast time $t$ of the swings and the slow time $\tau=\varepsilon t$ of the decay. In the method of **multiple scales** one writes $y=Y(t,\tau)$ and treats the two as independent variables. The chain rule gives

$$
\frac{\dd}{\dd t}=\frac{\partial}{\partial t}+\varepsilon\frac{\partial}{\partial\tau},\qquad
\frac{\dd^2}{\dd t^2}=\frac{\partial^2}{\partial t^2}+2\varepsilon\frac{\partial^2}{\partial t\,\partial\tau}+O(\varepsilon^2).
$$

Expand $Y=Y_0+\varepsilon Y_1+\cdots$. At order one, $Y_0=A(\tau)\cos\big(t+\phi(\tau)\big)$: the amplitude and the phase are constant on the fast clock, but may drift on the slow one. At order $\varepsilon$,

$$
\frac{\partial^2Y_1}{\partial t^2}+Y_1=-2\frac{\partial^2Y_0}{\partial t\,\partial\tau}-2\frac{\partial Y_0}{\partial t}
=2\,(A'+A)\sin(t+\phi)+2A\phi'\cos(t+\phi).
$$

Both terms on the right are resonant. The freedom in $A$ and $\phi$ is now used to remove them: $A'=-A$ and $\phi'=0$. With the initial conditions $A(0)=1$ and $\phi(0)=0$,

$$
y\approx e^{-\varepsilon t}\cos t .
$$

The same recipe works when no exact solution is at hand. For the [Duffing oscillator](../../mechanics/nonlinear-dynamics-and-chaos/duffing-oscillator.md) $\ddot y+y+\varepsilon y^3=0$, use $\cos^3\theta=\frac34\cos\theta+\frac14\cos3\theta$. Removing the resonant part gives $A'=0$ and $\phi'=\frac38A^2$: the frequency becomes $1+\frac38\varepsilon A^2$. For $\varepsilon=0.1$ and $A=1$ this is $1.0375$, against $1.0367$ from integrating the motion numerically.

## Worked example: how long can each formula be trusted?

Take $m=0.20\unit{kg}$, $k=20\unit{N/m}$ and $b=0.20\unit{kg/s}$. Then $\omega_0=10\unit{rad/s}$ and $\varepsilon=0.20/(2\times0.20\times10)=0.05$, a pure number since $\mathrm{kg/s}$ divided by $\mathrm{kg\cdot rad/s}$ has no units. The exact solution is $e^{-\varepsilon t}\big(\cos\omega t+\frac\varepsilon\omega\sin\omega t\big)$ with $\omega=\sqrt{1-\varepsilon^2}$.

| $t$ | time $T$ | exact | naive | two scales |
|---|---|---|---|---|
| 10 | $1.0\unit{s}$ | $-0.529$ | $-0.447$ | $-0.509$ |
| 20 | $2.0\unit{s}$ | $0.175$ | $0.046$ | $0.150$ |
| 40 | $4.0\unit{s}$ | $-0.080$ | $0.704$ | $-0.090$ |
| 60 | $6.0\unit{s}$ | $-0.049$ | $1.890$ | $-0.047$ |

The two-scale error never exceeds $0.049$, about $\varepsilon$, at any time. The *phase* slowly slips, because $\omega\approx1-\varepsilon^2/2$, and is wrong by one radian at $t\approx2/\varepsilon^2=800$. By then the amplitude has fallen to $e^{-40}$, so it does not matter here; in a problem without damping it would, and a third clock $\varepsilon^2t$ would be needed.

## Which method for which symptom

- **Rapid change in a thin region**, with $\varepsilon$ on the highest derivative: rescale inside the region and match to the solution outside. See [mathematical boundary layers](mathematical-boundary-layers.md).
- **Slow drift of an oscillation**: multiple scales, as above, or the closely related averaging over one period.
- **Rapid oscillation or decay everywhere**, with slowly changing coefficients: the [WKB approximation](wkb-approximation.md), where $\hbar$ multiplies the highest derivative.

## Common mistakes

- **Trusting a small $\varepsilon$ alone.** What must be small is the correction, $\varepsilon y_1$, everywhere in the domain.
- **Discarding a root or a boundary condition** because the $\varepsilon=0$ problem has no place for it. It signals another scale.
- **Checking only the residual.** The naive expansion satisfies the oscillator equation up to $\varepsilon^2$ times a growing factor. Look at how the residual behaves at the edges of the domain.
- **Adding more naive terms.** The next ones contain $\varepsilon^2t^2$ and fail at the same time, $t\sim1/\varepsilon$.

## Connections

The page builds on [asymptotic expansions](asymptotic-expansions.md), whose uniformity is what fails here. In mechanics the removal of secular terms gives the amplitude-dependent period of [anharmonic oscillations](../../mechanics/oscillations/anharmonic-oscillations.md) and of the [pendulum at large amplitude](../../mechanics/oscillations/large-amplitude-pendulum.md), where $\varepsilon=-\frac16$ in the Duffing equation reproduces the frequency factor $1-A^2/16$.
