---
id: condensed-matter-physics/magnetism/paramagnetism
title: Paramagnetism
summary: Alignment of permanent magnetic moments with an applied field, giving the Curie law and Pauli paramagnetism in metals.
prerequisites:
- condensed-matter-physics/electrons-in-solids/free-fermi-gas
tags: [magnetism, paramagnetism, curie-law, hunds-rules, pauli-paramagnetism]
aliases: [paramagnetismo, legge di Curie, paramagnetismo di Pauli]
references:
  - title: Magnetochemistry
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magnetochemistry
    license: CC-BY-SA-4.0
    note: Source of the observed effective moments of the trivalent rare-earth ions (figure) and of chromium(III).
  - title: Paramagnetism
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Paramagnetism
    license: CC-BY-SA-4.0
    note: Source of the measured susceptibilities of sodium, aluminium and platinum; checked the Landau ratio, Van Vleck paramagnetism and the validity of Curie's law.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Liquid oxygen sticks to the poles of a strong magnet, and a salt of dysprosium is pulled towards it. A piece of aluminium is attracted too, but hundreds of times more weakly. All three are paramagnets: their magnetization points along the applied field and disappears when the field is removed. This page explains which materials carry permanent moments, how large those moments are, and why the electrons of a metal respond so differently from the ions of a salt.

## The idea in words

An electron has a magnetic moment because of its spin, and another one if it circulates around a nucleus. In a filled shell the moments cancel in pairs. A permanent moment therefore needs a partly filled shell, such as the $3d$ shell of the iron group or the $4f$ shell of the rare earths, or else electrons that are not bound to atoms at all.

These two cases behave differently. Moments bound to separate ions are free to choose their orientation. The field pulls them into line and thermal agitation scrambles them, so the response grows on cooling. Conduction electrons fill a Fermi sphere, two per orbital state. To turn its spin, an electron needs an empty state of the opposite spin, and only those next to the Fermi surface find one. Their response is weak and almost independent of temperature.

## Precise statement

Let $M$ be the magnetization, the magnetic moment per unit volume in $\mathrm{A/m}$, and $B$ the flux density in teslas. For a weak response the susceptibility is the pure number $\chi = \mu_0M/B$, with $\mu_0$ the vacuum permeability. A material is paramagnetic when $\chi>0$ and $M$ vanishes with the field. The natural unit of moment is the **Bohr magneton** $\mu_\text{B} = e\hbar/2m_e = 9.274\times10^{-24}\unit{J/T}$, where $e$ is the elementary charge and $m_e$ the electron mass.

**Independent ions.** Let there be $n$ ions per unit volume, each with total angular momentum quantum number $J$, at absolute temperature $T$. If the magnetic energy is much smaller than $k_\text{B}T$, **Curie's law** holds:

$$
\chi = \frac CT,\qquad C = \frac{\mu_0n\,p^2\mu_\text{B}^2}{3k_\text{B}},\qquad p = g_J\sqrt{J(J+1)}
$$

The Curie constant $C$ is in kelvin and $p$ is the **effective moment** in Bohr magnetons. The Landé factor $g_J$ depends on the total spin $S$ and total orbital angular momentum $L$ of the shell:

$$
g_J = 1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}
$$

**Conduction electrons.** For a free Fermi gas far below its Fermi temperature $T_F$, with density of states $g(E)$ per unit volume (both spins), the **Pauli susceptibility** is

$$
\chi_\text{P} = \mu_0\mu_\text{B}^2\,g(E_F) = \frac{3n\mu_0\mu_\text{B}^2}{2k_\text{B}T_F}
$$

## Curie's law from the level populations

In a field along $z$ an ion has levels $E_m = -g_J\mu_\text{B}Bm$ with $m = -J,\dots,J$. (The sign of $m$ is chosen so that $m>0$ means a moment along the field.) Write $y = g_J\mu_\text{B}B/k_\text{B}T$. The Boltzmann weights are $e^{my}\approx1+my$ for small $y$, so the mean value of $m$ is

$$
\langle m\rangle = \frac{\sum_m m\,(1+my)}{\sum_m(1+my)} = \frac{y\sum_mm^2}{2J+1} = \frac{y\,J(J+1)}{3}
$$

The terms linear in $m$ cancel between $m$ and $-m$, and we used $\sum_mm^2 = \frac13J(J+1)(2J+1)$. Then $M = ng_J\mu_\text{B}\langle m\rangle$ gives Curie's law. Beyond small $y$ the magnetization saturates at $ng_J\mu_\text{B}J$; the page *Ideal paramagnet* derives the full curve.

**The Landé factor.** The moment operator of the shell is $-\mu_\text{B}(\vec L+2\vec S)$, with angular momenta in units of $\hbar$. The factor $2$ is the $g$-factor of electron spin, more precisely $2.0023$. Within the $2J+1$ states of fixed $J$, the Wigner–Eckart theorem (see [tensor operators](../../quantum-mechanics/angular-momentum/tensor-operators.md)) makes every vector operator proportional to $\vec J = \vec L+\vec S$. So $\vec L+2\vec S\to g_J\vec J$, and multiplying by $\vec J$ gives

$$
g_JJ(J+1) = (\vec J+\vec S)\cdot\vec J = J(J+1)+\vec S\cdot\vec J
$$

Squaring $\vec L = \vec J-\vec S$ gives $\vec S\cdot\vec J = \frac12[J(J+1)+S(S+1)-L(L+1)]$, and the formula follows.

## Which J? Hund's rules

The electrostatic repulsion between the electrons of a shell, followed by the weaker spin–orbit coupling, selects the ground state. **Hund's rules** summarize the outcome:

1. $S$ takes the largest value the Pauli principle allows.
2. $L$ takes the largest value compatible with that $S$.
3. $J = |L-S|$ if the shell is less than half full, and $J = L+S$ if it is more than half full.

The left panel of the figure applies them to the rare-earth ions. Their $4f$ shell lies deep inside the ion, screened from its neighbours, and the agreement is good. Samarium and europium stand out because their next $J$ level is so close that the field and thermal agitation mix it in. A contribution from such mixing, independent of temperature when the excited level is far above $k_\text{B}T$, is called **Van Vleck paramagnetism**.

![Left: effective moments of trivalent rare-earth ions; Hund's rules (solid line, dots) follow the observed ranges (boxes) except for samarium and europium, while spin alone (dashed) fails. Right: susceptibility against temperature on logarithmic scales; dysprosium ions at a density of 5e27 per cubic metre follow Curie's law, falling as 1/T, while conduction electrons at the density of aluminium give a constant about three hundred times lower at 300 K](../../../figures/condensed-matter-physics/magnetism/effective-moments-and-susceptibility.svg)

The $3d$ shell of the iron group is exposed to the electric field of the neighbouring ions. This field fixes the orbital motion in the lattice, so that the mean orbital moment nearly vanishes. The orbital moment is said to be **quenched**, and $p\approx2\sqrt{S(S+1)}$.

## Pauli paramagnetism

At zero temperature, split the electrons into two populations with moments along and against the field, each with density of states $\frac12g(E)$. The field shifts their energies by $-\mu_\text{B}B$ and $+\mu_\text{B}B$. Electrons move from the second to the first until both are filled to the same level. The shift is minute compared with $E_F$, so $\frac12g(E_F)\,\mu_\text{B}B$ electrons per unit volume change side. Each changes the total moment by $2\mu_\text{B}$, hence $M = \mu_\text{B}^2g(E_F)B$, the stated result. With $g(E_F) = 3n/2E_F$ from the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md), the second form follows. The page *Electron gas in metals* gives the finite-temperature derivation; the correction is of order $(T/T_F)^2$.

## Worked example: a rare-earth salt and a metal

**Dysprosium.** The ion $\mathrm{Dy^{3+}}$ has nine $4f$ electrons in seven orbitals. Seven spins up and two down give $S = \frac52$. The two extra electrons occupy orbitals with $m_\ell = 3$ and $2$, so $L = 5$. The shell is more than half full, so $J = \frac{15}2$. Then

$$
g_J = 1+\frac{63.75+8.75-30}{127.5} = \frac43,\qquad p = \frac43\sqrt{63.75} = 10.65
$$

The observed range is $10.4$ to $10.6$. Take $n = 5\times10^{27}\unit{m^{-3}}$, typical of a hydrated salt. Then $C = 1.48\unit K$ and at $300\unit K$ $\chi = 4.9\times10^{-3}$. A field of $1\unit T$ gives $M = 3.9\times10^3\unit{A/m}$, under $1\%$ of the saturation value $4.6\times10^5\unit{A/m}$.

**Chromium.** $\mathrm{Cr^{3+}}$ has three $3d$ electrons: $S = \frac32$, $L = 3$. Hund's third rule would give $J = \frac32$, $g_J = \frac25$ and $p = 0.77$. Spin alone gives $p = 3.87$. The observed range, $3.70$ to $3.90$, shows that the orbital moment is quenched.

**Aluminium.** With three conduction electrons per atom, $n = 1.81\times10^{29}\unit{m^{-3}}$ and $E_F = 11.7\unit{eV}$, so $\chi_\text{P} = 1.57\times10^{-5}$. The same field also bends the electron orbits, a [diamagnetic](diamagnetism.md) effect equal to $-\frac13\chi_\text{P}$ for free electrons, which leaves $1.05\times10^{-5}$. The measured value is $2.2\times10^{-5}$. For sodium the corresponding numbers are $0.54\times10^{-5}$ and $0.72\times10^{-5}$. The excess is mainly due to the exchange interaction between electrons and to band structure. In platinum, whose narrow $d$ bands have a high density of states, $\chi = 26\times10^{-5}$.

## Checks

**Dimensions.** $1\unit{J/T} = 1\unit{A\,m^2}$, so $\mu_0n\mu_\text{B}^2$ has units $\mathrm{(T\,m/A)\,m^{-3}\,(A\,m^2)(J/T)} = \mathrm J$. Divided by $k_\text{B}$ it is a temperature, and divided by $k_\text{B}T_F$ a pure number.

**One formula from the other.** For free spins $\frac12$, $p^2 = 3$ and $C = \mu_0n\mu_\text{B}^2/k_\text{B}$. Pauli's result is therefore $\chi_\text{P} = C/(\frac23T_F)$: Curie's law with the temperature replaced by two thirds of the Fermi temperature. For aluminium, $T_F = 1.35\times10^5\unit K$.

**Half-filled shell.** For $\mathrm{Gd^{3+}}$, $L = 0$, so $g_J = 2$ and Hund's rules and the spin-only formula agree at $p = 7.94$, as the figure shows.

## Common mistakes

- **Confusing $p$ with the saturation moment.** Saturation measures $g_JJ$ ($10$ for dysprosium), Curie's law measures $g_J\sqrt{J(J+1)}$ ($10.65$).
- **Extending Curie's law to $T = 0$.** It assumes $g_J\mu_\text{B}JB\ll k_\text{B}T$ and no interactions between moments. One of the two conditions always fails on cooling.
- **Using $J$ for iron-group salts.** With a quenched orbital moment the spin-only value is the right starting point.
- **Assuming that metals cannot have local moments.** In gadolinium metal the $4f$ electrons stay bound and give a Curie-like contribution next to the Pauli term of the conduction electrons.
- **Calling a material non-magnetic because $\chi<0$.** The measured value is a sum. A small paramagnetic term can be hidden by the diamagnetism of the ion cores, as in copper metal.

## Connections

The page builds on the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md) and is the counterpart of [diamagnetism](diamagnetism.md). Both models treat the electrons or ions as independent. The *exchange interaction* couples their spins, and strong enough coupling turns a paramagnet into a *ferromagnet or antiferromagnet* on cooling. A single paramagnetic ion inside a metal is screened by the conduction electrons at low temperature, which is the *Kondo effect*.
