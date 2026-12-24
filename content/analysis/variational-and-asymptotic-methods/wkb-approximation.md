---
id: analysis/variational-and-asymptotic-methods/wkb-approximation
title: "WKB approximation"
summary: "A semiclassical approximation for solutions of ODEs with a large or small parameter, with turning point connection."
prerequisites: [analysis/variational-and-asymptotic-methods/asymptotic-expansions, differential-equations/special-functions/airy-functions]
tags: [wkb, semiclassical, quantum-mechanics, asymptotics]
aliases: [approssimazione WKB]
references:
  - title: "WKB approximation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/WKB_approximation"
    license: "CC-BY-SA-4.0"
    note: "Origin of the name and date of the application to quantum mechanics (Wentzel, Kramers, Brillouin, 1926)."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A wave that enters a region where its wavelength changes gently is hardly reflected; it adapts. Its crests crowd together or spread out, and its height adjusts so that no energy is lost on the way. The **WKB approximation** turns this picture into a formula. It gives approximate solutions of linear second-order equations whose coefficients vary little over one wavelength, and it is named after Gregor Wentzel, Hendrik Kramers and Léon Brillouin, who applied it to quantum mechanics in 1926. There it is the bridge to classical mechanics: the phase of the wave is built from the classical momentum, and the method works when $\hbar$ is small compared with the classical action.

## The formula and its derivation

Take a particle of mass $m$ and energy $E$ in a potential $V(x)$ in one dimension. The stationary [Schrödinger equation](../../differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md) can be written

$$
\hbar^2\psi''(x)+p(x)^2\,\psi(x)=0,\qquad p(x)=\sqrt{2m\,\big(E-V(x)\big)},
$$

where $p$, in $\mathrm{kg\,m/s}$, is the momentum that a classical particle would have at $x$. The small $\hbar$ multiplies the highest derivative, the mark of a [singular perturbation](singular-perturbation-theory.md). If $p$ were constant, the solutions would be $e^{\pm ipx/\hbar}$. This suggests writing $\psi=e^{iS(x)/\hbar}$, with $S$ an unknown function in $\mathrm{J\,s}$. Then

$$
\psi'=\frac{iS'}\hbar\,\psi,\qquad \psi''=\left(\frac{iS''}\hbar-\frac{S'^2}{\hbar^2}\right)\psi ,
$$

and the equation becomes, still exactly, $S'^2-i\hbar S''=p^2$. Now insert the [asymptotic expansion](asymptotic-expansions.md) $S=S_0+\hbar S_1+\cdots$ and collect powers of $\hbar$.

- **Order $\hbar^0$:** $S_0'^2=p^2$, so $S_0=\pm\int^xp\,\dd x'$.
- **Order $\hbar^1$:** $2S_0'S_1'=iS_0''$, so $S_1'=\frac i2\,\frac{p'}p$ and $S_1=\frac i2\ln p$.

The first correction contributes $e^{iS_1}=e^{-\frac12\ln p}=1/\sqrt p$. Together,

$$
\psi(x)\approx\frac{C_\pm}{\sqrt{p(x)}}\exp\!\left(\pm\frac i\hbar\int^xp(x')\,\dd x'\right).
$$

The exponent adds up the phase, one $2\pi$ for each local wavelength $2\pi\hbar/p$. The prefactor makes $|\psi|^2\propto1/p$: the probability is large where the particle is slow, just as a pendulum is most often seen near the ends of its swing. The flux, proportional to $|\psi|^2p$, is the same everywhere.

In a **forbidden region**, $E<V$, $p$ is imaginary and the oscillation is replaced by

$$
\psi(x)\approx\frac1{\sqrt{|p|}}\left[C\,e^{-\frac1\hbar\int^x|p|\,\dd x'}+D\,e^{+\frac1\hbar\int^x|p|\,\dd x'}\right].
$$

## When is it valid?

The derivation neglects $\hbar S''$ against $S'^2$, that is,

$$
\hbar\left|\frac{\dd p}{\dd x}\right|\ll p^2,\qquad\text{or}\qquad \frac{m\hbar\,|V'|}{|p|^3}\ll1,
$$

where the second form uses $p\,p'=-mV'$. Both sides of the first have units of momentum squared. In words, the reduced wavelength $\hbar/p$ must change by a small fraction of itself over its own length.

The condition always fails at a **classical turning point** $x_t$, where $E=V(x_t)$ and $p=0$. The factor $1/\sqrt p$ then diverges, although the true wave function is perfectly smooth. How close can one go? Near $x_t$, $|p|^2\approx2m|V'|\,d$ at distance $d$. Putting this into the condition gives $d\gg\ell$, up to a factor of order one, with $\ell=\big(\hbar^2/2m|V'|\big)^{1/3}$. For the oscillator state in the figure, the left-hand side of the condition divided by the right is $0.04$ at $\xi=1$ but $0.55$ at $\xi=2.5$, where the curves indeed begin to separate.

## Crossing a turning point

Within a few $\ell$ of the turning point the potential is nearly a straight line, and there the Schrödinger equation is solved exactly by an [Airy function](../../differential-equations/special-functions/airy-functions.md). It acts as the inner solution of a [boundary layer](mathematical-boundary-layers.md): its forms far to the left and far to the right are matched to WKB on each side. Suppose the forbidden region is at $x>b$. The function $\mathrm{Ai}(s)$, with $s=(x-b)/\ell$, decays there as $e^{-\zeta}/(2\sqrt\pi s^{1/4})$ and oscillates on the other side as $\sin(\zeta+\pi/4)/(\sqrt\pi|s|^{1/4})$. Here $\zeta=\frac23|s|^{3/2}$ is precisely $\frac1\hbar\int|p|\,\dd x$ measured from $b$. So the decaying wave continues as

$$
\underbrace{\frac{2}{\sqrt p}\,\sin\!\left(\frac1\hbar\int_x^bp\,\dd x'+\frac\pi4\right)}_{x<b,\ \text{allowed}}
\quad\longleftrightarrow\quad
\underbrace{\frac1{\sqrt{|p|}}\,\exp\!\left(-\frac1\hbar\int_b^x|p|\,\dd x'\right)}_{x>b,\ \text{forbidden}} .
$$

The extra $\pi/4$ records that the wave leaks a little beyond the turning point instead of vanishing there.

![The state n = 4 of a harmonic oscillator: exact wave function (solid) and WKB approximation (dashed). They nearly coincide in the middle of the allowed region and in the tails. The WKB form diverges at the turning points ξ = −3 and ξ = 3 (dotted lines), where the exact function is smooth.](../../../figures/analysis/variational-and-asymptotic-methods/wkb-oscillator-state.svg)

## Bound states: the quantisation rule

Let the particle be confined between turning points $a<b$. Set $\Phi=\frac1\hbar\int_a^bp\,\dd x$ and $\theta(x)=\frac1\hbar\int_a^xp\,\dd x'$. Coming from the left, the wave must be proportional to $\sin(\theta+\frac\pi4)$; coming from the right, to $\sin(\Phi-\theta+\frac\pi4)$. The second equals $\sin\big[(\Phi+\frac\pi2)-(\theta+\frac\pi4)\big]$, which is $\pm\sin(\theta+\frac\pi4)$ for all $x$ only if $\Phi+\frac\pi2$ is a multiple of $\pi$. Hence

$$
\int_a^bp(x)\,\dd x=\left(n+\tfrac12\right)\pi\hbar,\qquad n=0,1,2,\dots
$$

Over a full cycle $\oint p\,\dd x=(n+\frac12)\,h$, with $h=2\pi\hbar$: the old Bohr–Sommerfeld rule, corrected by the $\frac12$. The integral is the classical action, the same quantity as in [action–angle variables](../../mechanics/hamiltonian-mechanics/action-angle-variables.md).

## Worked examples

**Harmonic oscillator.** For $V=\frac12m\omega^2x^2$ the orbit in the plane $(x,p)$ is an ellipse with semi-axes $\sqrt{2E/(m\omega^2)}$ and $\sqrt{2mE}$. Its area is $\oint p\,\dd x=2\pi E/\omega$, so $E_n=(n+\frac12)\hbar\omega$, which happens to be exact. For $\omega=1.0\times10^{15}\unit{rad/s}$, $\hbar\omega=0.658\unit{eV}$ and $E_2=1.65\unit{eV}$. The wave function is not exact, as the figure shows for $n=4$. In the units of the figure the exact $\psi(0)$ is $0.4600$ and WKB gives $0.4607$.

**A test against an exact answer.** Let a particle fall under a constant force $F$ onto a hard wall at $x=0$. The wall demands $\psi=0$ there, so $\sin(\Phi+\frac\pi4)=0$ and $\Phi=(n-\frac14)\pi$ with $n=1,2,\dots$ With $V=Fx$ the turning point is at $E/F$ and $\Phi=\frac23\big(E/F\ell\big)^{3/2}$, so $E_n=F\ell\,\big[\frac{3\pi(4n-1)}8\big]^{2/3}$. In units of $F\ell$ this gives $2.320$, $4.082$ and $5.517$; the exact energies are the zeros of the Airy function, $2.338$, $4.088$ and $5.521$. The error is $0.8\,\%$ in the ground state and only $0.06\,\%$ two states higher.

**Tunnelling out of a metal.** An electron faces a barrier of height $\phi=4.5\unit{eV}$, lowered by an electric field $\mathcal E=5.0\times10^9\unit{V/m}$ to the triangle $\phi-e\mathcal Ex$, whose width is $\phi/(e\mathcal E)=0.90\unit{nm}$. If the exponential is small, the transmission probability is about its square, $T\approx\exp\big(-\frac2\hbar\int|p|\,\dd x\big)$. Here

$$
\frac2\hbar\int_0^{\phi/e\mathcal E}\!\!\sqrt{2m(\phi-e\mathcal Ex)}\,\dd x=\frac{4\sqrt{2m}\,\phi^{3/2}}{3\hbar e\mathcal E}=13.0,
$$

so $T\approx e^{-13.0}=2\times10^{-6}$. This is the exponent of Fowler–Nordheim field emission. The same integral over the Coulomb barrier explains the enormous spread of alpha-decay lifetimes.

## Common mistakes and limits

- **Using $1/\sqrt p$ at the turning point.** The divergence belongs to the approximation, not to the wave.
- **Using $n+\frac12$ with a hard wall.** An infinitely steep wall forces $\psi=0$ and brings no $\pi/4$. With one wall and one smooth turning point the rule has $n+\frac34$ in place of $n+\frac12$; with two walls, $n+1$.
- **Expecting the lowest states to be accurate.** The approximation improves with growing $n$, when many wavelengths fit in the well. The oscillator's energies are a lucky exception.
- **Following a decaying wave deeper into the forbidden region.** A tiny error in the coefficient of the growing exponential soon dominates there, so the connection formulas must be used with care about direction.

## Connections

WKB needs [asymptotic expansions](asymptotic-expansions.md) and [Airy functions](../../differential-equations/special-functions/airy-functions.md). At leading order $S_0'^2=p^2$ is the [Hamilton–Jacobi equation](../../mechanics/hamiltonian-mechanics/hamilton-jacobi-equation.md) of classical mechanics. For light in a medium of slowly varying refractive index the same step leads from waves to rays, and so to [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md). For an oscillator whose frequency drifts slowly in time, the $1/\sqrt p$ law becomes the conservation of an [adiabatic invariant](../../mechanics/hamiltonian-mechanics/adiabatic-invariants.md).
