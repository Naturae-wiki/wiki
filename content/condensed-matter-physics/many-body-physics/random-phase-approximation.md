---
id: condensed-matter-physics/many-body-physics/random-phase-approximation
title: Random phase approximation
summary: Resummation of bubble diagrams giving screening of the Coulomb interaction and collective plasma modes.
prerequisites:
  - condensed-matter-physics/many-body-physics/feynman-diagrams-in-many-body-theory
tags: [condensed-matter, many-body, screening, plasmons, electron-gas]
aliases: [approssimazione delle fasi casuali, RPA, funzione di Lindhard]
references:
  - title: Random phase approximation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Random_phase_approximation
    license: CC-BY-SA-4.0
    note: Checked the papers of Bohm and Pines (1951-1953), Lindhard (1954), Gell-Mann and Brueckner (1957) and the origin of the name.
  - title: Correlation energy of the paramagnetic electron gas at the thermodynamic limit
    author: Sam Azadi, N. D. Drummond, Sam M. Vinko
    url: https://arxiv.org/abs/2209.10227
    license: CC-BY-4.0
    note: Checked the high-density expansion of the correlation energy and took the Monte Carlo energy at spacing parameter 4.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Coulomb force has a long range, and in a metal it acts between some $10^{29}$ electrons per cubic metre. Treating it as a small correction, order by order, gives infinite results from the second order on. The random phase approximation (RPA) sums one infinite family of terms, the worst ones, and the infinities disappear. Two familiar facts come out together: a static charge in a metal is screened, and the electrons can oscillate collectively as a plasmon.

## The idea in words

Bring a charge into an electron gas. The electrons move in response to its field. The displaced electrons create a field of their own, to which the electrons respond again, and so on. In the end each electron feels the total average field, made by the external charge and by all the others.

The RPA makes one simplification: the electrons respond to this total field *as if they were free*. Everything specific about the metal is then contained in the response of a free Fermi gas, which can be computed. What is left out are the correlations beyond the average field, for example that two electrons avoid each other at short distance.

David Bohm and David Pines developed the method between 1951 and 1953. In the motion of density waves they found terms that couple a wave of wave vector $\vec q$ to others. These carry phases that depend on the positions of the many electrons, and were assumed to average to zero. Hence the name. In 1957 Murray Gell-Mann and Keith Brueckner obtained the same approximation by summing diagrams.

## Precise statement

Let $\vec q$ be a wave vector, $\omega$ an angular frequency, and $v_q = e^2/\varepsilon_0q^2$ the Fourier transform of the Coulomb repulsion, an energy times a volume. The response of free electrons is the **Lindhard function**

$$
P_0(q,\omega) = \frac2V\sum_{\vec k}\frac{f_{\vec k}-f_{\vec k+\vec q}}{\varepsilon_{\vec k+\vec q}-\varepsilon_{\vec k}-\hbar\omega-\mathrm i0^+}
$$

Here $V$ is the volume, $\varepsilon_{\vec k} = \hbar^2k^2/2m_\text{e}$ with $m_\text{e}$ the electron mass, $f_{\vec k}$ the Fermi occupation, and the factor $2$ counts the spin. An $\varepsilon$ with a wave vector as index is an energy, while $\varepsilon(q,\omega)$ below is the dimensionless dielectric function. $P_0$ is a number of states per unit energy and volume. In the RPA the effective interaction and the dielectric function are

$$
W(q,\omega) = \frac{v_q}{1+v_qP_0(q,\omega)} = \frac{v_q}{\varepsilon(q,\omega)},\qquad
\varepsilon(q,\omega) = 1+v_qP_0(q,\omega)
$$

The time dependence is $e^{-\mathrm i\omega t}$, so $\mathrm{Im}\,\varepsilon\ge0$ for $\omega>0$ means absorption. The ions are replaced by a uniform positive background.

## Derivation

**The bubble.** The simplest way in which the medium can modify the repulsion between two electrons is that the first one excites an electron out of the Fermi sea, leaving a hole, and the second one absorbs the pair. In the [diagrams](feynman-diagrams-in-many-body-theory.md) this is a closed loop of two solid lines between two wavy lines, a **bubble**. By the rules it contributes $v_q\,(-P_0)\,v_q$. The additional interaction gives one factor $-1$, the closed loop another. The sum over the internal frequency of the two Green's functions gives $-P_0/2$ for each spin.

The result agrees with the response formula on the page on [Green's functions](many-body-greens-functions.md): a field that moves an electron from $\vec k$ to $\vec k+\vec q$ has the response $(f_{\vec k}-f_{\vec k+\vec q})/(\varepsilon_{\vec k+\vec q}-\varepsilon_{\vec k}-\hbar\omega-\mathrm i0^+)$. Adding all $\vec k$ and both spins gives $P_0$.

**The chain.** The effective interaction is the sum of chains with $0,1,2,\dots$ bubbles,

$$
W = v_q-v_qP_0v_q+v_qP_0v_qP_0v_q-\dots = \frac{v_q}{1+v_qP_0}
$$

All bubbles carry the same $\vec q$, because momentum is conserved at each vertex. For $q\to0$ each additional bubble brings another factor $1/q^2$. At a given order the chains are therefore the most divergent diagrams. The sum is finite.

**The same result without diagrams.** Let $\phi$ be the total potential energy of an electron, and $\phi_\text{ext}$ the external part. Free electrons respond with a density change $\delta n = -P_0\phi$. This density adds a potential energy $v_q\,\delta n$. So $\phi = \phi_\text{ext}-v_qP_0\phi$, or $\phi = \phi_\text{ext}/\varepsilon$.

## Two limits

**Static screening.** At $\omega = 0$ and $T = 0$ the sum can be done exactly:

$$
P_0(q,0) = g(E_\text{F})\,F\!\left(\frac q{2k_\text{F}}\right),\qquad
F(x) = \frac12+\frac{1-x^2}{4x}\ln\left|\frac{1+x}{1-x}\right|
$$

Here $k_\text{F}$ is the Fermi wave number and $g(E_\text{F})$ the density of states at the Fermi energy of the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md). For small $q$, $F\to1$ and

$$
\varepsilon(q,0)\to1+\frac{k_\text{s}^2}{q^2},\qquad k_\text{s}^2 = \frac{e^2g(E_\text{F})}{\varepsilon_0},\qquad W(q\to0,0) = \frac1{g(E_\text{F})}
$$

This is the *Thomas-Fermi* result: the potential of a charge falls off as $e^{-k_\text{s}r}/r$. The infinite value of $v_q$ at $q = 0$ has become finite.

At $q = 2k_\text{F}$ the slope of $F$ is infinite, because no wave vector longer than $2k_\text{F}$ can connect two points of the Fermi surface. As a consequence the potential at large distance is not exponential but oscillates as $\cos(2k_\text{F}r)/r^3$. These are the **Friedel oscillations**.

**Fast fields.** In the second term of $P_0$ rename $\vec k+\vec q\to-\vec k$. With $\Delta = \varepsilon_{\vec k+\vec q}-\varepsilon_{\vec k}$,

$$
P_0 = \frac2V\sum_{\vec k}f_{\vec k}\left[\frac1{\Delta-\hbar\omega}+\frac1{\Delta+\hbar\omega}\right] = -\frac2V\sum_{\vec k}\frac{2\Delta\,f_{\vec k}}{(\hbar\omega)^2-\Delta^2}
$$

For small $q$, expand in $\Delta/\hbar\omega$. The energy difference is $\Delta = \hbar^2\vec k\cdot\vec q/m_\text{e}+\hbar^2q^2/2m_\text{e}$. The average of its first part over the sphere is zero, so with $n$ electrons per unit volume $P_0\simeq-nq^2/m_\text{e}\omega^2$. The next term contains $\Delta^3$, whose leading average uses $\langle(\vec k\cdot\vec q)^2\rangle = k_\text{F}^2q^2/5$. Therefore

$$
\varepsilon(q,\omega)\simeq1-\frac{\omega_p^2}{\omega^2}\left(1+\frac35\frac{q^2v_\text{F}^2}{\omega^2}\right),\qquad\omega_p^2 = \frac{ne^2}{\varepsilon_0m_\text{e}}
$$

with $v_\text{F}$ the Fermi velocity. Where $\varepsilon = 0$ a density wave sustains itself without an external field: a **plasmon**, with $\omega^2\simeq\omega_p^2+\tfrac35v_\text{F}^2q^2$.

## Worked example: sodium

Sodium has $n = 2.54\times10^{28}\unit{m^{-3}}$, so $k_\text{F} = 9.09\unit{nm^{-1}}$ and $E_\text{F} = 3.15\unit{eV}$.

**Screening.** $1/k_\text{s} = 0.068\unit{nm}$. From the full static function, the charge felt at $0.10\unit{nm}$ is $27.5\,\%$ of the bare one, and at $0.20\unit{nm}$ only $2.6\,\%$. The nearest atoms are farther away than that. The Friedel oscillations have the period $\pi/k_\text{F} = 0.35\unit{nm}$ and an amplitude of about one per cent near $0.35\unit{nm}$.

**Plasmon.** $\hbar\omega_p = 5.92\unit{eV}$. Solving $\varepsilon(q,\omega) = 0$ numerically, the energy grows to $8.76\unit{eV}$ at $q_\text{c} = 0.94\,k_\text{F} = 8.6\unit{nm^{-1}}$. There it meets the region of electron-hole pairs, whose upper edge is $\hbar v_\text{F}q+\hbar^2q^2/2m_\text{e}$. Beyond this point the wave gives its energy to single electrons, a process called **Landau damping**.

![Left: plasmon energy of sodium against wave number, solid, ending with a dot where it meets the shaded region in which single electron-hole pairs can be excited. Right: effective charge seen at distance r from a point charge in sodium, relative to the bare charge, in the RPA, solid, and in the Thomas-Fermi approximation, dashed. The dotted curve is the RPA result times ten and shows the Friedel oscillations](../../../figures/condensed-matter-physics/many-body-physics/rpa-plasmon-and-screening.svg)

**Correlation energy.** The energy that the Hartree-Fock method misses is, in the RPA,

$$
\frac{E_\text{c}}N = \frac1n\int\frac{\dd^3q}{(2\pi)^3}\int_0^\infty\frac{\hbar\,\dd u}{2\pi}\Big[\ln\big(1+v_qP_0(q,\mathrm iu)\big)-v_qP_0(q,\mathrm iu)\Big]
$$

Let $r_\text{s}$ be the radius of the sphere containing one electron on average, divided by the Bohr radius. At $r_\text{s} = 4$, close to sodium, numerical integration gives $-1.27\unit{eV}$ per electron. Quantum Monte Carlo calculations give $-0.88\unit{eV}$. The RPA overestimates by $45\,\%$, mainly because at short distance it lets electrons react to the average field but not to each other's exact positions.

## Checks

**Dimensions.** $v_qP_0$ is (energy × volume) × (energy × volume)$^{-1}$, a number.

**Numerics.** Direct integration of the definition of $P_0$ at $q = 0.5\,k_\text{F}$, $\hbar\omega = 4E_\text{F}$ agrees with the closed formula used for the figure.

**High density.** For $r_\text{s}\to0$ the correlation energy per electron, which is negative, behaves as $0.0311\ln r_\text{s}$ in units of $27.2\unit{eV}$. The same coefficient follows from the integral above. A logarithm cannot arise from a finite number of terms in powers of the coupling: it is a trace of the infinite sum.

**Large $q$.** $P_0$ falls as $1/q^2$, and $\varepsilon\to1$. Electrons cannot screen on scales much shorter than their wavelength.

## Common mistakes

- **Expecting the RPA to be a weak-coupling theory in the usual sense.** It is accurate at high density, $r_\text{s}\ll1$, where the kinetic energy dominates. Metals have $r_\text{s}$ between about $2$ and $6$, outside this range.
- **Using the static $\varepsilon$ for a fast process.** Screening needs time, about $1/\omega_p$. For $\omega$ far above $\omega_p$ the interaction is nearly bare.
- **Screening twice.** The external potential is divided by $\varepsilon$. The free response $P_0$ acts on the total field, and the response to the external field is $P_0/\varepsilon$.
- **Thinking that the plasmon is put in by hand.** It is a zero of the same $\varepsilon$ that screens a static charge.

## Limits and connections

The model has no crystal lattice. In real metals transitions between bands contribute to $\varepsilon$, as described in *Plasmons*. The definition of $\varepsilon$ and its link with optics are the subject of *Dielectric function*. Replacing the bare repulsion by $W$ in the exchange term removes the infinite velocity that the *Hartree-Fock approximation* finds at the Fermi surface, since $W$ is finite at $q = 0$. This supports the picture of *Fermi liquid theory*, quasiparticles with a short-range interaction. In one dimension, with linear energies and only small momentum transfers, the same sum of bubbles is exact, a fact that lies behind *Luttinger liquids*.
