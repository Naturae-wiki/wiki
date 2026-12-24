---
id: analysis/fourier-analysis-and-transforms/laplace-transform
title: Laplace transform
summary: An integral transform turning differential equations into algebraic ones, suited to initial value problems.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [laplace, integral-transform, initial-value-problems]
aliases: [trasformata di Laplace]
references:
  - title: "Laplace transform"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Laplace_transform"
    license: "CC-BY-SA-4.0"
    note: "Region of convergence, derivative and shift rules, conditions of the final value theorem, role of poles."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many problems in physics come with a starting time: a switch closes, a mass is released, a nucleus is created, and we ask what happens next. The Laplace transform is built for them. It weighs a function of time $t\ge0$ with a decaying exponential $e^{-st}$ and records the total for each value of $s$. Seen this way, differentiation becomes multiplication by $s$ and the initial conditions enter by themselves, so a linear differential equation turns into an algebraic one. The picture to keep in mind is a map of the complex $s$-plane with a few marked points, the *poles*: where they lie tells you how the function decays, oscillates or grows.

## Definition and convergence

For a function $f(t)$ defined for $t\ge0$, the Laplace transform is

$$
F(s)=\mathcal{L}\{f\}(s)=\int_0^\infty f(t)\,e^{-st}\,\dd t,
$$

where $s$ is a complex number. If $t$ is a time in seconds, $s$ is measured in $\mathrm{s^{-1}}$, because $st$ must be a pure number, and $F$ has the units of $f$ times seconds.

The integral converges if $f$ does not grow faster than an exponential. If $|f(t)|\le Ce^{\alpha t}$ for some real constants $C$ and $\alpha$, then for $\mathrm{Re}\,s>\alpha$

$$
|F(s)|\le\int_0^\infty Ce^{\alpha t}e^{-t\,\mathrm{Re}\,s}\,\dd t=\frac{C}{\mathrm{Re}\,s-\alpha}.
$$

So $F$ exists on a half-plane to the right of some vertical line. This is the gain over the [Fourier transform](fourier-transform.md): a growing function such as $e^{t}$ has no Fourier transform, but it has a Laplace transform for $\mathrm{Re}\,s>1$. When the half-plane includes the imaginary axis, setting $s=\mathrm{i}\omega$ gives the Fourier transform of $f$ taken as zero for $t<0$.

The basic pair is the exponential, with $a$ any complex constant and $\mathrm{Re}\,s>\mathrm{Re}\,a$:

$$
\mathcal{L}\{e^{at}\}=\int_0^\infty e^{-(s-a)t}\,\dd t=\frac{1}{s-a}.
$$

Several others follow from it. Setting $a=0$ gives $\mathcal L\{1\}=1/s$. Writing $\sin\omega t=(e^{\mathrm{i}\omega t}-e^{-\mathrm{i}\omega t})/2\mathrm{i}$ gives

$$
\mathcal{L}\{\sin\omega t\}=\frac{1}{2\mathrm{i}}\left(\frac{1}{s-\mathrm{i}\omega}-\frac{1}{s+\mathrm{i}\omega}\right)=\frac{\omega}{s^2+\omega^2}.
$$

Differentiating $\int_0^\infty e^{-st}\dd t=1/s$ with respect to $s$, $n$ times, gives $\mathcal L\{t^n\}=n!/s^{n+1}$.

## Why derivatives become algebra

Let $F$ be the transform of $f$, and integrate by parts:

$$
\mathcal{L}\{f'\}=\Big[f(t)\,e^{-st}\Big]_0^\infty+s\int_0^\infty f(t)\,e^{-st}\,\dd t=sF(s)-f(0).
$$

The upper boundary term vanishes because $\mathrm{Re}\,s>\alpha$; the lower one leaves the initial value. Applying the rule to $f'$ itself,

$$
\mathcal{L}\{f''\}=s\,\mathcal L\{f'\}-f'(0)=s^2F(s)-s\,f(0)-f'(0).
$$

Two more rules come from changes of variable. Multiplying by an exponential shifts $s$: $\mathcal{L}\{e^{at}f(t)\}=F(s-a)$. Delaying a signal by $t_0>0$, so that it is zero before $t_0$, multiplies its transform by an exponential: substituting $u=t-t_0$,

$$
\int_{t_0}^\infty f(t-t_0)\,e^{-st}\,\dd t=e^{-st_0}\int_0^\infty f(u)\,e^{-su}\,\dd u=e^{-st_0}F(s).
$$

Finally, products of transforms correspond to [convolutions](convolution.md) in time: $\mathcal{L}^{-1}\{FG\}(t)=\int_0^t f(\tau)\,g(t-\tau)\,\dd\tau$.

## Worked example: a heavily damped oscillator

A mass on a spring with strong friction obeys $y''+3y'+2y=0$, with $t$ in seconds, $y$ in centimetres and coefficients $3\unit{s^{-1}}$ and $2\unit{s^{-2}}$. It is released at rest from $y(0)=1\unit{cm}$. Transform each term:

$$
\left[s^2Y-s\right]+3\left[sY-1\right]+2Y=0\quad\Rightarrow\quad Y(s)=\frac{s+3}{(s+1)(s+2)}.
$$

Split this into partial fractions $\frac{A}{s+1}+\frac{B}{s+2}$. Multiplying by $s+1$ and setting $s=-1$ gives $A=2/1=2$; multiplying by $s+2$ and setting $s=-2$ gives $B=1/(-1)=-1$. Reading the table backwards,

$$
Y(s)=\frac{2}{s+1}-\frac{1}{s+2}\quad\Rightarrow\quad y(t)=2e^{-t}-e^{-2t}.
$$

The initial data come out right: $y(0)=2-1=1$ and $y'(0)=-2+2=0$. After one second $y=0.7358-0.1353=0.600\unit{cm}$.

Now start the same system from rest at $y=0$ and switch on a constant push of $4\unit{cm/s^2}$ at $t=0$. The right-hand side transforms to $4/s$, so

$$
Y(s)=\frac{4}{s(s+1)(s+2)}=\frac{2}{s}-\frac{4}{s+1}+\frac{2}{s+2},\qquad y(t)=2-4e^{-t}+2e^{-2t}.
$$

This gives $0.799\unit{cm}$ after $1\unit{s}$ and $1.806\unit{cm}$ after $3\unit{s}$, approaching $2\unit{cm}$. That limit is the static balance $2y=4$, as it should be. No separate search for a particular solution was needed: the switched-on push and the starting state both entered through the same algebra.

## Poles tell the story

In both examples $Y(s)$ is a ratio of polynomials, and each term of its partial fractions has the form $A/(s-p)$, which inverts to $Ae^{pt}$. The numbers $p$ are the poles of $Y$. The real part of a pole is a growth or decay rate and the imaginary part is an angular frequency. The figure shows the four typical cases.

![Left: the complex plane of $s$ with four sets of poles marked by crosses; the half-plane of negative real part is shaded. Right: the corresponding functions of time. A: a negative real pole gives pure decay. B: a complex pair with negative real part gives a damped oscillation. C: a pair on the imaginary axis gives a steady oscillation. D: a positive real pole gives exponential growth.](../../../figures/analysis/fourier-analysis-and-transforms/laplace-poles-and-time-behaviour.svg)

At late times the pole furthest to the right dominates. In the first example that is $s=-1$, so $y\approx2e^{-t}$ once the faster term has died. A repeated pole $1/(s-p)^m$ gives $t^{m-1}e^{pt}/(m-1)!$, a power times the exponential.

If every pole of $sF(s)$ has a negative real part, $f$ settles to a constant, and only the term $1/s$ survives. Its coefficient is the **final value**:

$$
\lim_{t\to\infty}f(t)=\lim_{s\to0}s\,F(s).
$$

For the pushed oscillator, $sY(s)=4/((s+1)(s+2))\to4/2=2\unit{cm}$, in agreement with the solution.

The units provide another check. In the pushed oscillator $sY(s)$ must have the units of $y$, since $s$ is in $\mathrm{s^{-1}}$ and $Y$ in $\mathrm{cm\,s}$, and indeed $4\unit{cm/s^2}$ divided by two rates in $\mathrm{s^{-1}}$ is a length.

## Going back: the Bromwich integral

Partial fractions and a table are enough for most problems. The general inverse follows from the Fourier inversion formula. Choose a real number $c$ to the right of all singularities of $F$. The function $f(t)e^{-ct}$, taken as zero for $t<0$, then decays, and its Fourier transform is $F(c+\mathrm{i}\omega)$. Therefore

$$
f(t)\,e^{-ct}=\frac{1}{2\pi}\int_{-\infty}^{\infty}F(c+\mathrm{i}\omega)\,e^{\mathrm{i}\omega t}\,\dd\omega .
$$

Multiply by $e^{ct}$ and change variable to $s=c+\mathrm{i}\omega$, $\dd s=\mathrm{i}\,\dd\omega$:

$$
f(t)=\frac{1}{2\pi\mathrm{i}}\int_{c-\mathrm{i}\infty}^{c+\mathrm{i}\infty}F(s)\,e^{st}\,\dd s .
$$

For $t>0$ and $F$ decaying at large $|s|$, the contour can be closed on the left, and the [residue theorem](../complex-analysis/residue-theorem.md) turns the integral into a sum over the poles: the partial fractions again.

## Common mistakes and limits

- **Using the final-value rule blindly.** For $F=1/(s-1)$ the limit $sF(s)\to0$ says nothing about $f=e^{t}$, which grows; for $\sin\omega t$ the limit is zero but the function never settles. Check the poles first.
- **Dropping the initial values.** The rule $f'\to sF$ holds only when $f(0)=0$.
- **Ignoring the region of convergence.** $1/(s-a)$ represents $e^{at}$ through the integral only for $\mathrm{Re}\,s>\mathrm{Re}\,a$; elsewhere it is an analytic continuation.
- **Applying it to nonlinear equations.** The transform of $y^2$ is not $Y^2$. The method needs a linear equation, and it is simplest when the coefficients are constant.
- **Functions that grow too fast.** $e^{t^2}$ has no Laplace transform for any $s$.

A quick check in every problem is the large-$s$ limit: $sF(s)\to f(0)$. In the first example $s(s+3)/((s+1)(s+2))\to1$, the starting position.

## Connections

This page builds on the [Fourier transform](fourier-transform.md). It gives a second route to the solutions of [second-order linear equations](../../differential-equations/ordinary-differential-equations/second-order-linear-odes.md) and of the [damped](../../mechanics/oscillations/damped-oscillator.md) and [driven](../../mechanics/oscillations/driven-oscillator.md) oscillators. For a [system of coupled linear equations](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md), such as a radioactive decay chain or an electrical network, it reduces the problem to linear algebra. In circuit and control theory the ratio of output to input in the $s$-plane is called the *transfer function*, and its poles decide whether the system is stable.
