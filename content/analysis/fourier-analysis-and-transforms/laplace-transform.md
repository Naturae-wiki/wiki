---
id: analysis/fourier-analysis-and-transforms/laplace-transform
title: Laplace transform
summary: An integral transform turning differential equations into algebraic ones, suited to initial value problems.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [laplace, integral-transform, initial-value-problems]
aliases: [trasformata di Laplace]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Laplace transform maps a function of time $t\ge 0$ to a function of a complex variable $s$. It is a one-sided cousin of the [Fourier transform](fourier-transform.md) in which a decaying exponential is included, so it also handles functions that grow in time and, above all, it builds the initial conditions of a differential equation directly into the algebra.

## Definition

For a function $f(t)$ defined for $t\ge0$, the Laplace transform is

$$
F(s)=\mathcal{L}\{f\}(s)=\int_0^\infty f(t)\,e^{-st}\,\dd t,
$$

with $s$ complex. The integral converges for $\mathrm{Re}\,s>\alpha$ whenever $|f(t)|\le Ce^{\alpha t}$. The variable $s$ has dimension $[T]^{-1}$. Setting $s=\mathrm{i}\omega$ recovers a Fourier transform of $f$ restricted to $t\ge0$. Useful pairs, all for $t\ge 0$:

$$
\mathcal{L}\{1\}=\frac1s,\quad \mathcal{L}\{e^{at}\}=\frac{1}{s-a},\quad \mathcal{L}\{\sin\omega t\}=\frac{\omega}{s^2+\omega^2},\quad \mathcal{L}\{t^n\}=\frac{n!}{s^{n+1}}.
$$

## Operational rules

Integrating by parts gives the key rule for derivatives, with $F=\mathcal L\{f\}$:

$$
\mathcal{L}\{f'\}=sF(s)-f(0),\qquad \mathcal{L}\{f''\}=s^2F(s)-s f(0)-f'(0).
$$

Other rules: $\mathcal{L}\{e^{at}f\}=F(s-a)$ (shift in $s$); $\mathcal{L}\{f(t-t_0)\Theta(t-t_0)\}=e^{-st_0}F(s)$ for a delay $t_0>0$; and $\mathcal{L}\{f*g\}=F\,G$ for the [convolution](convolution.md) $(f*g)(t)=\int_0^t f(\tau)g(t-\tau)\dd\tau$. The inverse transform is the Bromwich integral $f(t)=\frac{1}{2\pi\mathrm{i}}\int_{c-\mathrm{i}\infty}^{c+\mathrm{i}\infty}F(s)e^{st}\dd s$ along a vertical line to the right of all singularities of $F$; in practice one decomposes $F$ into partial fractions and reads off a table.

## Worked example: a damped oscillator

Solve $y''+3y'+2y=0$ with $y(0)=1$, $y'(0)=0$. Transforming each term:

$$
\left[s^2Y-s\right]+3\left[sY-1\right]+2Y=0\;\Rightarrow\; Y(s)=\frac{s+3}{(s+1)(s+2)}=\frac{2}{s+1}-\frac{1}{s+2}.
$$

The partial fractions can be checked by recombining: $\frac{2(s+2)-(s+1)}{(s+1)(s+2)}=\frac{s+3}{(s+1)(s+2)}$. Inverting term by term gives

$$
y(t)=2e^{-t}-e^{-2t}.
$$

Check the initial data: $y(0)=2-1=1$ and $y'(0)=-2+2=0$. At $t=1$ (in units where the rates are $1$ and $2$) $y=2(0.3679)-0.1353\approx 0.6004$. The poles of $Y$ at $s=-1,-2$ are the roots of the characteristic polynomial $s^2+3s+2$; the poles of $F(s)$ always govern the long-time behaviour of $f(t)$.

## Use in physics

Laplace transforms are the standard tool for circuits and control systems (the transfer function is a ratio of polynomials in $s$), for driven oscillators and for radioactive decay chains, where a system of coupled first-order equations turns into linear algebra. Its limit in time follows from the final-value theorem, $\lim_{t\to\infty}f(t)=\lim_{s\to0}sF(s)$, valid when all poles of $sF(s)$ lie in the left half-plane. For the example this gives $\lim_{s\to 0}s(s+3)/((s+1)(s+2))=0$, consistent with the decaying $y(t)$.
