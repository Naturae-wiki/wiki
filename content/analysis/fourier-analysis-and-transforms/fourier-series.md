---
id: analysis/fourier-analysis-and-transforms/fourier-series
title: Fourier series
summary: Expansion of a periodic function in sines and cosines, with convergence properties.
prerequisites: [algebra/linear-algebra/inner-product]
tags: [fourier, series, periodic-functions]
aliases: [serie di Fourier, sviluppo in serie di Fourier, serie trigonometrica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Fourier series"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fourier_series"
    license: "CC-BY-SA-4.0"
    note: "History (Fourier 1807 and 1822, Dirichlet 1829); pointwise convergence under Dirichlet conditions; mean-square and Carleson convergence; Kolmogorov's divergent series (1922)."
  - title: "Gibbs phenomenon"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gibbs_phenomenon"
    license: "CC-BY-SA-4.0"
    note: "Overshoot of about 9% of the jump; Wilbraham (1848), Gibbs (1899), Bôcher (1906, who named it)."
---

A Fourier series writes a periodic function as a sum of sines and cosines whose frequencies are integer multiples of a fundamental one. The picture to keep in mind is a single note held on an instrument: one repeating waveform, heard as a fundamental tone plus overtones at twice, three times, four times its frequency, each with its own loudness. The Fourier series is the list of those loudnesses.

The method works because these oscillations are mutually orthogonal under the [inner product](../../algebra/linear-algebra/inner-product.md) $\langle f,g\rangle=\int_0^T f^*g\,\dd t$, so each coefficient is found by a projection, exactly as the components of a vector are found from an orthonormal basis. Joseph Fourier introduced such expansions to solve the heat equation, in a memoir of 1807 and in his book *Théorie analytique de la chaleur* of 1822. Physics still uses them for vibrating strings, heat conduction in a bar, periodic driving forces and the spectrum of any repeating signal.

## Definition and coefficients

Let $f(t)$ have period $T$, so $f(t+T)=f(t)$ for all $t$, and set the fundamental angular frequency $\omega_0 = 2\pi/T$. The complex form of the series is

$$
f(t) = \sum_{n=-\infty}^{\infty} c_n\, e^{\mathrm{i} n\omega_0 t}, \qquad c_n = \frac{1}{T}\int_0^T f(t)\, e^{-\mathrm{i} n\omega_0 t}\,\dd t .
$$

The integral may be taken over any interval of length $T$, since the integrand is periodic. For real $f$ one can use the equivalent real form

$$
f(t) = \frac{a_0}{2} + \sum_{n=1}^\infty \left[a_n\cos(n\omega_0 t) + b_n \sin(n\omega_0 t)\right],\quad a_n=\frac{2}{T}\int_0^T f\cos(n\omega_0 t)\,\dd t,\quad b_n=\frac{2}{T}\int_0^T f\sin(n\omega_0 t)\,\dd t .
$$

The two forms are linked by $c_n=\tfrac12(a_n-\mathrm{i}b_n)$ and $c_{-n}=\tfrac12(a_n+\mathrm{i}b_n)$ for $n\ge1$, with $c_0=a_0/2$. For real $f$ this means $c_{-n}=c_n^*$: the negative-frequency coefficients carry no new information. The term $a_0/2=c_0$ is the mean value of $f$ over one period. If $f$ is even all $b_n$ vanish; if $f$ is odd all $a_n$ vanish. The coefficients have the same dimensions as $f$, because $\frac1T\int\dd t$ is dimensionless.

## Where the coefficients come from

The functions $e_n(t)=e^{\mathrm{i}n\omega_0 t}$ are orthogonal. For $m\ne n$,

$$
\frac1T\int_0^T e_n^*\,e_m\,\dd t=\frac1T\int_0^T e^{\mathrm{i}(m-n)\omega_0 t}\,\dd t=\frac{e^{\mathrm{i}(m-n)2\pi}-1}{\mathrm{i}(m-n)\omega_0 T}=0 ,
$$

because $e^{2\pi\mathrm{i}\,\text{(integer)}}=1$, while for $m=n$ the integrand is $1$ and the result is $1$. In short, $\frac1T\int_0^T e^{\mathrm{i}(m-n)\omega_0 t}\dd t=\delta_{mn}$. Now suppose $f=\sum_m c_m e_m$. Multiply both sides by $e_n^*$, integrate over one period and divide by $T$: every term except $m=n$ drops out, and what remains is the formula for $c_n$. This is the same step as finding the component $v_n=\langle \hat e_n,\vec v\rangle$ of a vector in an orthonormal basis.

The argument assumed the expansion exists. A sharper statement does not need that assumption. Among all trigonometric polynomials of degree $N$, the partial sum $S_N(t)=\sum_{n=-N}^{N}c_n e^{\mathrm{i}n\omega_0 t}$ is the one closest to $f$ in mean square, because it is the orthogonal projection of $f$ onto the span of $e_{-N},\dots,e_N$. Expanding $\frac1T\int|f-S_N|^2\dd t\ge0$ gives Bessel's inequality, $\sum_{n=-N}^{N}|c_n|^2\le\frac1T\int_0^T|f|^2\dd t$, for every $N$. So the coefficients of any square-integrable $f$ are square-summable and $c_n\to0$ as $|n|\to\infty$. Equality in the limit $N\to\infty$ is [Parseval's theorem](parseval-and-plancherel-theorems.md).

## Convergence

Whether $S_N(t)\to f(t)$ depends on what kind of convergence one asks for.

- **In mean square.** For every square-integrable $f$, $\int_0^T|f-S_N|^2\dd t\to 0$. This is the natural statement in the [Hilbert space](../distributions-and-function-spaces/hilbert-spaces.md) $L^2$, where the $e_n$ form a complete orthonormal basis.
- **Pointwise.** If $f$ is piecewise smooth (Dirichlet's theorem of 1829 covers this), $S_N(t)\to\tfrac12\left[f(t^+)+f(t^-)\right]$ at every point: to $f(t)$ where $f$ is continuous, and to the midpoint of the jump where it is not.
- **Uniformly.** If $f$ is continuous everywhere, including across the end of each period, and piecewise smooth, the convergence is uniform.

Mere continuity is not enough for pointwise convergence: there are continuous functions whose Fourier series diverges at a point, and Kolmogorov constructed in 1922 an integrable function whose series diverges almost everywhere. For square-integrable functions, Carleson's theorem guarantees convergence almost everywhere. None of this troubles the functions met in physics, but it explains why careful statements always name their hypotheses.

The smoothness of $f$ controls how fast the coefficients decay. Integrating by parts over one period, with no boundary terms because everything is periodic, gives

$$
c_n[f'] = \mathrm{i}n\omega_0\,c_n[f] .
$$

Each derivative that is still piecewise continuous buys one more power of $1/n$. A function with a jump has $c_n\sim 1/n$; a continuous function with a kink has $c_n\sim 1/n^2$; a function with $p$ continuous derivatives has coefficients falling faster than $1/n^p$; an infinitely smooth one has coefficients falling faster than any power.

Near a jump the partial sums overshoot, and the overshoot does not shrink as $N$ grows; it only narrows. This is the **Gibbs phenomenon**. The limiting overshoot is $\left(\frac{1}{\pi}\operatorname{Si}(\pi)-\frac12\right)\approx0.0895$ of the jump height, where $\operatorname{Si}(x)=\int_0^x\frac{\sin u}{u}\dd u$. Henry Wilbraham described it in 1848; J. Willard Gibbs published a correct account in 1899, and Maxime Bôcher gave it its name in 1906.

## Worked example: the square wave

Take period $T$ and $f(t)=+1$ for $0<t<T/2$, $f(t)=-1$ for $T/2<t<T$. The function is odd about $t=0$, so only $b_n$ survive:

$$
b_n=\frac{2}{T}\left[\int_0^{T/2}\sin(n\omega_0 t)\,\dd t-\int_{T/2}^{T}\sin(n\omega_0 t)\,\dd t\right]=\frac{2\,(1-\cos n\pi)}{n\pi}=\begin{cases}\dfrac{4}{n\pi}& n \text{ odd}\\[4pt] 0 & n\text{ even.}\end{cases}
$$

Hence $f(t)=\frac{4}{\pi}\left[\sin\omega_0 t+\tfrac13\sin 3\omega_0 t+\tfrac15\sin 5\omega_0 t+\dots\right]$. The fundamental has amplitude $4/\pi\approx 1.273$, larger than the wave itself. Even harmonics are absent because the wave satisfies $f(t+T/2)=-f(t)$.

**Checks.** At $t=T/4$, where $f=1$, the sines equal $1,-1,1,\dots$ and the series gives $\frac4\pi\left(1-\frac13+\frac15-\dots\right)=\frac4\pi\cdot\frac\pi4=1$. At the jump $t=0$ every term is zero, matching the midpoint value $0$. Parseval gives $\frac12\sum b_n^2=\frac{8}{\pi^2}\left(1+\frac19+\frac1{25}+\dots\right)=1$, the mean of $f^2$, which is the classic way to show that the odd reciprocal squares sum to $\pi^2/8$.

**Gibbs, numerically.** Keeping harmonics up to $N=9$ (five terms), the partial sum peaks at $t=T/20$ with value $1.182$. With harmonics up to $N=99$ the peak sits at $t=T/200$ and reaches $1.179$, close to the limit $\frac{2}{\pi}\operatorname{Si}(\pi)\approx1.1790$. In general the first peak lies at $t=T/(2(N+1))$ when $N$ is the highest odd harmonic kept. The overshoot, about $0.179$ above the level $1$, is $9\%$ of the jump height $2$. Meanwhile the root-mean-square error falls steadily, from $0.435$ with one term to $0.201$ at $N=9$ and $0.125$ at $N=25$: the series converges in mean square even though its overshoot never drops below $0.179$.

![Partial sums of the square wave of period T with harmonics up to N = 1, 5 and 25, over one period. All three cross zero at the jumps; for N = 5 and 25 the overshoot just after them narrows as N grows but stays near 1.18 instead of 1, while the single sine of N = 1 peaks at 1.27](../../../figures/analysis/fourier-analysis-and-transforms/square-wave-partial-sums.svg)

The figure shows the square wave and three of its partial sums. The ripples crowd towards the jumps as more harmonics are added, and once several harmonics are kept the first peak keeps nearly the same height, about 1.18, while it moves closer to the discontinuity.

## Worked example: the triangle wave

Integrating the square wave removes the jump and leaves a kink. Take the even triangle wave $g(t)=1-4|t|/T$ for $|t|\le T/2$, repeated with period $T$. It has mean zero, so $a_0=0$, and evenness kills the $b_n$. A short integration gives

$$
a_n=\frac{8}{\pi^2n^2}\ \ (n\ \text{odd}),\qquad a_n=0\ \ (n\ \text{even}),
$$

so $g(t)=\frac{8}{\pi^2}\left[\cos\omega_0t+\tfrac19\cos3\omega_0t+\tfrac1{25}\cos5\omega_0t+\dots\right]$. One check is the derivative rule: on $0<t<T/2$ the slope is $-4/T$, so $g'$ is the square wave of the previous example times $-4/T$. Differentiating $a_n\cos n\omega_0t$ gives $-n\omega_0a_n\sin n\omega_0t$, and $n\omega_0\,a_n=\frac{2\pi n}{T}\cdot\frac{8}{\pi^2n^2}=\frac4T\cdot\frac{4}{n\pi}$, which is the square-wave coefficient times $4/T$, with the minus sign in front, as expected. The coefficients now fall as $1/n^2$, and the convergence is uniform. The largest error sits at the kink, $t=0$: with harmonics up to $N=1$ it is $1-8/\pi^2\approx0.189$, up to $N=9$ it is $0.040$, and up to $N=25$ it is $0.016$. For comparison, the square-wave sum up to $N=9$ is still off by up to $0.10$ even at distances between $T/10$ and $T/4$ from its jumps.

## Common mistakes

- **Mixing normalizations.** Books use the interval $[-\pi,\pi]$, $[0,T]$ or $[-L,L]$, and put the factor $\tfrac12$ either on $a_0$ or in its formula. With the formulas above, $a_0/2$ (not $a_0$) is the mean value. Always recompute one simple case to fix the convention.
- **Even or odd about which point.** Symmetry kills sines or cosines only if it holds about $t=0$ of the chosen origin. Shifting the square wave by $T/4$ turns its sine series into a cosine series with alternating signs.
- **Expecting the Gibbs overshoot to disappear.** More terms make it narrower, not lower. Smoothing the partial sums (for example by Fejér averaging) is needed to remove it.
- **Differentiating term by term.** It is allowed only when the differentiated series still converges. For the square wave the derivative series $\frac{4\omega_0}{\pi}\sum_{n\ \text{odd}}\cos n\omega_0t$ diverges, since the derivative contains [Dirac deltas](../distributions-and-function-spaces/dirac-delta.md) at the jumps.
- **Confusing the kinds of convergence.** A small mean-square error says nothing about the error at one point, as the square wave shows.

## Connections

A function given only on a finite interval $[0,L]$ can be extended periodically, or as an odd or even function of period $2L$, to give a sine or cosine series. This is how boundary conditions are handled in [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md), for instance for the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) in a bar or the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) on a string, where each harmonic evolves independently. The same idea makes the response of a linear system to a periodic drive the sum of its responses to each harmonic. Letting $T\to\infty$ turns the discrete frequencies $n\omega_0$ into a continuum and the sum into an integral, leading to the [Fourier transform](fourier-transform.md). Sampling one period at $N$ points instead gives the discrete Fourier transform, computed in practice by the [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md).
