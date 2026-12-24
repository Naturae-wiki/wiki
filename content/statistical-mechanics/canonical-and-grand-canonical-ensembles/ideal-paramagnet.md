---
id: statistical-mechanics/canonical-and-grand-canonical-ensembles/ideal-paramagnet
title: Ideal paramagnet
summary: Alignment of independent magnetic moments with an applied field, giving Curie's law.
prerequisites:
- statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function
tags: [statistical-mechanics, paramagnetism, curie-law, brillouin-function]
aliases: [paramagnete ideale, paramagnetismo di spin, legge di Curie]
references:
  - title: Paramagnetism
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Paramagnetism
    license: CC-BY-SA-4.0
    note: Checked the regime of validity of Curie's law, saturation, the exceptions (interactions, conduction electrons) and the effective moment 5.92 of a manganese(II) salt.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many salts contain ions that behave like tiny permanent magnets. Without a field the magnets point in all directions and the crystal has no net magnetization. A field favours one direction, thermal agitation opposes the ordering, and the balance decides how strongly the material is magnetized. The ideal paramagnet is the model in which the magnets ignore one another. It can be solved exactly, it explains the $1/T$ law found for weakly magnetic materials, and it is the principle behind a method of cooling below one kelvin.

## The idea in words

A magnetic moment in a field has lower energy when it points along the field. If this were the only effect, all moments would align at once. But there are many more disordered arrangements than ordered ones, and contact with a heat bath gives the moments the energy they need to explore them.

A single number measures the outcome: the magnetic energy of one moment divided by the thermal energy $k_\text{B}T$. If the ratio is small, moments along the field outnumber those against it only slightly, and the excess is proportional to the ratio, that is to field over temperature. If the ratio is large, nearly every moment is aligned, and a stronger field can do no more. The first case is Curie's law and the second is saturation.

## Precise statement

Consider $N$ independent moments fixed at the sites of a crystal of volume $V$, with number density $n = N/V$, in equilibrium at absolute temperature $T$. Each has two states: its component along the magnetic field is $+\mu$ or $-\mu$, with $\mu>0$ in $\mathrm{J/T}$. (Here $\mu$ is a magnetic moment, not a chemical potential.) In a field of magnitude $B$, in tesla, the energies are $-\mu B$ and $+\mu B$. The **magnetization** $M$ is the mean moment per unit volume, in $\mathrm{A/m}$:

$$
M = n\mu\tanh x,\qquad x = \frac{\mu B}{k_\text{B}T}
$$

where $k_\text{B}$ is the Boltzmann constant. The largest possible value, $M_\text{s} = n\mu$, is the **saturation magnetization**. For $x\ll1$ the magnetization is proportional to the field. The susceptibility $\chi = \mu_0M/B$, a pure number, with $\mu_0$ the vacuum permeability, then obeys **Curie's law**:

$$
\chi = \frac{C_\text{Curie}}{T},\qquad C_\text{Curie} = \frac{\mu_0n\mu^2}{k_\text{B}}
$$

The Curie constant is in kelvin. This form assumes $\chi\ll1$, so that the field inside the material is practically the applied one.

An electron spin has $\mu\approx\mu_\text{B} = 9.274\times10^{-24}\unit{J/T}$, the **Bohr magneton**. A useful ratio is $\mu_\text{B}/k_\text{B} = 0.672\unit{K/T}$.

## Derivation for two states

**One moment.** The [partition function](partition-function.md) of a single moment has two terms:

$$
Z_1 = e^{x}+e^{-x} = 2\cosh x
$$

The probabilities of the two states are $P_\pm = e^{\pm x}/(2\cosh x)$. The mean component along the field is

$$
\langle\mu_z\rangle = \mu P_+-\mu P_- = \mu\,\frac{e^x-e^{-x}}{e^x+e^{-x}} = \mu\tanh x
$$

Multiplying by $n$ gives $M$.

**All moments.** The moments sit at distinguishable sites and do not interact, so $Z = Z_1^N$, without a factor $1/N!$. The free energy $F$, the energy $U$ and the entropy $S$ are

$$
F = -Nk_\text{B}T\ln(2\cosh x),\quad U = -N\mu B\tanh x,\quad S = \frac{U-F}{T} = Nk_\text{B}\big[\ln(2\cosh x)-x\tanh x\big]
$$

The total moment also follows from the free energy, as $VM = -(\partial F/\partial B)_T$, because $\partial x/\partial B = \mu/k_\text{B}T$.

**Weak field.** Since $\tanh x\approx x$ for small $x$, $M\approx n\mu^2B/k_\text{B}T$, which is Curie's law. The next term of the series is $-x^3/3$, so the relative error is about $x^2/3$: less than $0.4\%$ for $x = 0.1$.

**Heat capacity.** At fixed field, $C_B = (\partial U/\partial T)_B = Nk_\text{B}\,x^2/\cosh^2x$. This is the Schottky peak of a two-level system with spacing $2\mu B$. Its maximum, $0.44\,Nk_\text{B}$, occurs at $k_\text{B}T = 0.83\,\mu B$.

## General angular momentum

An ion may have total angular momentum quantum number $J = \tfrac12,1,\tfrac32,\dots$ Its component along the field takes $2J+1$ values, giving energies $-g\mu_\text{B}m_JB$ with $m_J = -J,\dots,J$. The number $g$, the Landé factor, is close to $2$ when the moment comes only from spin. With $y = g\mu_\text{B}B/k_\text{B}T$, the sum over $m_J$ is a finite geometric series:

$$
Z_1 = \sum_{m_J=-J}^{J}e^{m_Jy} = \frac{\sinh[(J+\tfrac12)y]}{\sinh(\tfrac12y)}
$$

The mean moment is $g\mu_\text{B}\,\partial\ln Z_1/\partial y$, so

$$
M = ng\mu_\text{B}\left[\left(J+\tfrac12\right)\coth\left(J+\tfrac12\right)y-\tfrac12\coth\tfrac y2\right]
$$

Divided by its saturation value $ng\mu_\text{B}J$, and written in terms of $x = Jy$, this is the **Brillouin function** $B_J(x)$. For small $u$, $\coth u\approx1/u+u/3$. The $1/y$ terms cancel, and the rest is $\tfrac y3[(J+\tfrac12)^2-\tfrac14] = \tfrac y3J(J+1)$. Curie's law therefore holds for every $J$, with

$$
C_\text{Curie} = \frac{\mu_0n\,\mu_\text{eff}^2}{3k_\text{B}},\qquad \mu_\text{eff} = g\sqrt{J(J+1)}\,\mu_\text{B}
$$

For $J = \tfrac12$ and $g = 2$, $\mu_\text{eff}^2 = 3\mu_\text{B}^2$ and the two-state result returns. For $J\to\infty$ at fixed largest moment $\mu$, the moment can point in any direction, and the limit is the classical **Langevin function** $\coth x-1/x$ with $x = \mu B/k_\text{B}T$.

![Left: magnetization relative to saturation against x = μB/kT, with μ the largest component of the moment and k the Boltzmann constant, for spin 1/2 (solid), J = 7/2 (dashed) and classical moments (dotted); the thin dotted line is Curie's law for spin 1/2. Right: entropy per spin-1/2 moment at 1.0 T (solid) and 0.25 T (dashed); lowering the field at constant entropy, along the arrow, cools the spins from 1.0 K to 0.25 K](../../../figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/paramagnet-magnetization-entropy.svg)

## Worked example: a copper salt

In copper sulfate pentahydrate each copper ion carries one unpaired electron, which we treat as an independent spin $\tfrac12$ with $\mu = \mu_\text{B}$. In the real salt this is good at room temperature; the figures at one kelvin below describe an ideal salt with the same density of moments. The density is $2286\unit{kg/m^3}$ and the molar mass $249.7\unit{g/mol}$, so $n = 5.51\times10^{27}\unit{m^{-3}}$.

**Room temperature.** At $T = 300\unit K$ and $B = 1.0\unit T$, $x = 0.672/300 = 0.00224$. A fraction $P_+ = 0.5011$ of the moments points along the field: out of a thousand, about one more than half. The Curie constant is $C_\text{Curie} = 0.0432\unit K$ and $\chi = 1.44\times10^{-4}$. The magnetization is $M = 114\unit{A/m}$, compared with $M_\text{s} = 5.11\times10^4\unit{A/m}$.

**One kelvin.** In the same field $x = 0.672$ and $\tanh x = 0.586$, so $79\%$ of the moments are aligned. Curie's law would give $0.672$, already $15\%$ too much.

**Cooling by demagnetization.** The entropy depends on field and temperature only through $B/T$. At $1.0\unit K$ and $1.0\unit T$ it is $0.510\,k_\text{B}$ per moment. If the crystal is thermally isolated and the field is lowered slowly to $0.25\unit T$, $S$ stays constant, so $B/T$ stays constant and the spins cool to $0.25\unit K$. The occupation of the levels does not change; the spacing between them shrinks.

**Where the ideal model stops.** Neighbouring moments produce fields on each other of order $\mu_0M_\text{s} = 0.064\unit T$. The corresponding temperature is $0.064\times0.672 = 0.04\unit K$. Near it this magnetic interaction is no longer a small correction, and it limits the temperature that demagnetization can reach. Neighbouring ions can also be coupled by quantum exchange, which is often stronger. In copper sulfate half of the ions form chains with an exchange energy of about $0.25\unit{meV}$, or $3\unit K$, so the real salt departs from the ideal model already at a few kelvins. Salts used for cooling are chosen with magnetic ions far apart and weakly coupled.

## Checks

**Dimensions.** $\mu B$ is in $\mathrm{(J/T)\,T} = \mathrm J$, so $x$ is a pure number. In $\mu_0n\mu^2/k_\text{B}$ the units are $\mathrm{(T\,m/A)\,m^{-3}\,(J/T)^2/(J/K)}$. With $\mathrm{J/T} = \mathrm{A\,m^2}$ this reduces to $\mathrm K$.

**Entropy limits.** For $x\to0$, $S\to Nk_\text{B}\ln2$: both states are equally likely. For $x\to\infty$, $\ln(2\cosh x)\to x$ and $S\to0$: only one arrangement is left.

**Comparison with measurement.** For a manganese(II) ion, with five unpaired spins, $J = \tfrac52$ and $g = 2$, the model predicts $\mu_\text{eff} = \sqrt{35}\,\mu_\text{B} = 5.92\,\mu_\text{B}$. The value quoted for the salt $[\mathrm{Mn(NH_3)_6}]\mathrm{Cl_2}$ is also $5.92\,\mu_\text{B}$.

## Common mistakes

- **Using Curie's law at any field and temperature.** It requires $\mu B\ll k_\text{B}T$. As $T\to0$ it would give an infinite magnetization, while $M$ cannot exceed $n\mu$.
- **Dividing by $N!$.** The moments are identical but are told apart by their sites.
- **Imagining moments that turn rigidly like compass needles.** In the quantum model the components along the field are discrete, and what changes with $x$ is how often each is occupied.
- **Applying the model to metals.** Conduction electrons are a quantum gas in which most spins cannot flip; their paramagnetism is weak and nearly independent of temperature.
- **Confusing it with a magnet.** Without a field, $M = 0$ at every temperature. Spontaneous magnetization needs interactions.

## Connections

The page is a direct application of the [canonical ensemble](partition-function.md); the energy levels are those of its two-level example. Every material also has a weak opposite response, [diamagnetism](../../condensed-matter-physics/magnetism/diamagnetism.md). Demagnetization cooling illustrates the [third law](../../thermodynamics/thermodynamic-potentials/third-law.md). Letting neighbouring moments interact turns this model into the *Ising model*, and replacing the interaction by an average field gives *mean-field theory*, where the function $\tanh$ appears again.
