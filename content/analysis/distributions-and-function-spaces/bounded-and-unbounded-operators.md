---
id: analysis/distributions-and-function-spaces/bounded-and-unbounded-operators
title: Bounded and unbounded operators
summary: Operators with or without a finite norm, and the domain issues of position and momentum.
prerequisites: [analysis/distributions-and-function-spaces/hilbert-spaces]
tags: [operators, unbounded-operators, self-adjoint]
aliases: [operatori limitati e non limitati]
references:
  - title: "Unbounded operator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Unbounded_operator"
    license: "CC-BY-SA-4.0"
    note: "Domains, adjoint, symmetric versus self-adjoint operators, Hellinger-Toeplitz theorem."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A matrix can be applied to every vector, and it stretches a unit vector by at most some fixed factor. In an infinite-dimensional [Hilbert space](hilbert-spaces.md) both statements can fail. Think of differentiation: a rapidly wiggling wave of modest size has a huge derivative, and by wiggling faster it can be made as large as we like. There is no largest stretch, and for some vectors the result is not in the space at all. Operators with a largest stretch are called **bounded**; the others are **unbounded**. Position, momentum and energy are of the second kind, so this is not a mathematical curiosity but the normal situation in quantum mechanics.

## Bounded operators

Let $A$ be a linear operator on a Hilbert space $\mathcal H$ with norm $\|\psi\|$. It is bounded if a number $M$ exists with $\|A\psi\|\le M\|\psi\|$ for every $\psi\in\mathcal H$. The smallest such $M$ is the **operator norm**

$$
\|A\|=\sup_{\psi\neq0}\frac{\|A\psi\|}{\|\psi\|} .
$$

It has the units of $A$. Every matrix is bounded. So are projectors and unitary operators, all of norm $1$ (leaving aside the zero projector), and multiplication by a function $g(x)$ with $|g|\le M$.

**Bounded is the same as continuous.** If $A$ is bounded, $\|A\psi-A\phi\|\le\|A\|\,\|\psi-\phi\|$, so nearby vectors have nearby images. If $A$ is unbounded, there are unit vectors $\psi_n$ on which it acts, with $\|A\psi_n\|\ge n$. Then $\chi_n=\psi_n/n$ tends to zero while $\|A\chi_n\|\ge1$ does not. An unbounded operator is discontinuous everywhere: a tiny error in the state can produce a large error in the result.

The norm is not the largest eigenvalue in general. The matrix $\begin{pmatrix}0&2\\0&0\end{pmatrix}$ has only the eigenvalue $0$ but norm $2$. For Hermitian matrices the norm is the largest $|\lambda|$.

## How an operator fails to be bounded

**Differentiation.** On $L^2(0,\pi)$ take $f_n(x)=\sin nx$. Then $f_n'=n\cos nx$, and since $\sin^2$ and $\cos^2$ both integrate to $\pi/2$,

$$
\frac{\|f_n'\|}{\|f_n\|}=\frac{n\sqrt{\pi/2}}{\sqrt{\pi/2}}=n .
$$

The left panel of the figure compares this with multiplication by $\cos x$, whose ratio never exceeds $1$.

**Position.** The operator $(\hat x\psi)(x)=x\,\psi(x)$ on $L^2(\mathbb R)$ stretches a narrow packet centred at $x_0$ by about $|x_0|$, and $x_0$ can be anything. It can even throw a vector out of the space. The function $\psi(x)=(1+x^2)^{-1/2}$ has

$$
\|\psi\|^2=\int_{-\infty}^\infty\frac{\dd x}{1+x^2}=\pi,\qquad\text{but}\qquad\int_{-\infty}^\infty\frac{x^2}{1+x^2}\,\dd x=\infty .
$$

So $\psi$ is a normalizable state on which $\hat x$ cannot act: the mean of $x^2$ is infinite.

![Left: the factor by which two operators stretch $\sin nx$ on the interval from 0 to $\pi$; for the derivative (circles) it equals n and has no limit, for multiplication by $\cos x$ (squares) it stays below the norm 1. Right: for $\psi=(1+x^2)^{-1/2}$ the density $|\psi|^2$ has area $\pi$ (solid), while $|x\psi|^2$ tends to 1 (dashed) and has infinite area, so $\psi$ is outside the domain of $\hat x$.](../../../figures/analysis/distributions-and-function-spaces/unbounded-operators-growth-and-domain.svg)

## Domains

An unbounded operator must therefore come with a **domain** $D(A)$, the subspace of vectors on which it acts. For position the natural choice is $D(\hat x)=\{\psi\in L^2:\int x^2|\psi|^2\dd x<\infty\}$. For momentum $\hat p=-\mathrm{i}\hbar\,\dd/\dd x$ on the line, where $\hbar=1.055\times10^{-34}\unit{J\,s}$, it is the set of (absolutely continuous) $\psi$ with both $\psi$ and $\psi'$ in $L^2$. We ask that $D(A)$ be *dense*: every vector of $\mathcal H$ is a limit of vectors in the domain.

The domain is part of the operator. The same formula with two domains is two operators, with possibly different spectra. Sums and products need care too: $AB\psi$ makes sense only if $\psi\in D(B)$ and $B\psi\in D(A)$.

## Symmetric is not yet self-adjoint

The **adjoint** $A^\dagger$ is defined by $\langle A^\dagger\phi,\psi\rangle=\langle\phi,A\psi\rangle$ for all $\psi\in D(A)$; its domain contains every $\phi$ for which such a vector $A^\dagger\phi$ exists. The operator is **symmetric** if $\langle\phi,A\psi\rangle=\langle A\phi,\psi\rangle$ for all $\phi,\psi\in D(A)$. It is **self-adjoint** if in addition $A^\dagger$ has the same domain as $A$. For bounded operators defined everywhere the two notions coincide.

Momentum on an interval $(0,L)$ shows the difference. Integrating by parts,

$$
\langle\phi,\hat p\psi\rangle-\langle\hat p\phi,\psi\rangle=-\mathrm{i}\hbar\left[\phi^*(L)\,\psi(L)-\phi^*(0)\,\psi(0)\right].
$$

- **Walls:** $\psi(0)=\psi(L)=0$. The bracket vanishes, so $\hat p$ is symmetric. But it vanishes for *any* $\phi$ with a square-integrable derivative, so $D(\hat p^\dagger)$ is larger than $D(\hat p)$. Not self-adjoint.
- **A closed loop:** $\psi(L)=e^{\mathrm{i}\alpha}\psi(0)$ with $\alpha$ real. The bracket is $\psi(0)\,[e^{\mathrm{i}\alpha}\phi^*(L)-\phi^*(0)]$. It vanishes for all $\psi$ exactly when $\phi(L)=e^{\mathrm{i}\alpha}\phi(0)$, the same condition. Self-adjoint, for each $\alpha$.

**Numbers.** On the loop, $e^{\mathrm{i}kx}$ is in the domain if $kL=2\pi n+\alpha$, so the eigenvalues are $p_n=\hbar(2\pi n+\alpha)/L$. For $L=1\unit{nm}$ they are spaced by $h/L=6.63\times10^{-25}\unit{kg\,m/s}$, whatever $\alpha$. Different $\alpha$ shift them and correspond to different physics, such as a magnetic flux through the ring.

**A half-line** $(0,\infty)$ is worse: only the term at $x=0$ remains, and nothing can cancel it. Symmetry needs $\psi(0)=0$, while $\phi(0)$ stays free. No choice of domain helps, so there is no self-adjoint momentum there.

The distinction matters because self-adjoint operators have a real spectrum and a spectral decomposition, from which probabilities are computed (see [continuous spectrum](continuous-spectrum.md)). For a symmetric operator that is not self-adjoint this can fail. On the half-line, $\hat p^\dagger$ has the normalizable eigenfunction $e^{-\kappa x}$ with the imaginary eigenvalue $\mathrm{i}\hbar\kappa$.

The **Hellinger–Toeplitz theorem** closes a tempting way out: a symmetric operator defined on *all* of $\mathcal H$ is automatically bounded. Unbounded observables always have a restricted domain.

## Why quantum mechanics needs them

Suppose $\hat x$ and $\hat p$ were bounded, self-adjoint and obeyed $[\hat x,\hat p]=\mathrm{i}\hbar$. Repeated use of the product rule for commutators gives $[\hat x,\hat p^{\,n}]=\mathrm{i}\hbar n\,\hat p^{\,n-1}$. Take norms, using $\|\hat p^{\,n}\|=\|\hat p\|^n$ for a self-adjoint operator:

$$
n\hbar\,\|\hat p\|^{n-1}\le2\,\|\hat x\|\,\|\hat p\|^n\quad\Rightarrow\quad n\hbar\le2\,\|\hat x\|\,\|\hat p\| .
$$

Here $\hat p\neq0$, since otherwise the commutator would vanish. No fixed right-hand side can exceed $n\hbar$ for every $n$, so at least one of the two is unbounded. In particular no finite matrices will do, as the trace also shows: the trace of a commutator is zero, that of $\mathrm{i}\hbar$ is not.

**Worked example: a state with infinite mean energy.** The harmonic oscillator has levels $E_n=\hbar\omega(n+\frac12)$. Let the state have probability $\frac{6}{\pi^2n^2}$ for each $n\ge1$. These add up to $1$, so the state is normalized. Its mean energy, summed up to $n=N$, is

$$
\frac{\langle E\rangle_N}{\hbar\omega}=\frac6{\pi^2}\sum_{n=1}^N\frac{n+\frac12}{n^2},
$$

which is $3.65$ for $N=100$ and $9.25$ for $N=10^6$, growing like $\frac6{\pi^2}\ln N$ without limit. This is a valid vector of $\mathcal H$ but lies outside the domain of the Hamiltonian. Yet the levels above $n=100$ hold only $0.6\%$ of the probability: a small change of state brings the energy back to a finite value.

## Common mistakes

- **"Hermitian is enough."** For unbounded operators, ask about the domain and the boundary conditions.
- **Manipulating commutators without checking domains.** On the loop, $\hat x\psi$ generally breaks the condition $\psi(L)=e^{\mathrm{i}\alpha}\psi(0)$, so $\hat p\hat x\psi$ is not defined there and the usual uncertainty relation cannot be quoted blindly.
- **"Unbounded means infinite results."** Each $A\psi$ with $\psi\in D(A)$ is an ordinary vector of finite length. What is missing is a common bound.

## Connections

The page extends the [linear operators](../../algebra/linear-algebra/linear-operators.md) and [Hermitian matrices](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md) of finite dimension to [Hilbert spaces](hilbert-spaces.md). The boundary terms met here are those of [Sturm–Liouville problems](../../differential-equations/ordinary-differential-equations/sturm-liouville-problems.md). The next step is the spectrum of such operators, which may be [continuous](continuous-spectrum.md).
