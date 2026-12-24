---
id: thermodynamics/open-and-chemical-systems/grand-potential
title: "Grand potential"
summary: "Omega = F - mu N, the potential for systems at fixed T, V and mu."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-potential]
tags: [thermodynamics, potentials, open-systems]
aliases: [granpotenziale, potenziale gran canonico]
references:
  - title: "Grand potential"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Grand_potential"
    license: "CC-BY-SA-4.0"
    note: "Minimum at equilibrium, the name Landau free energy, and when it equals minus pV."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A litre of air inside an open window has no fixed amount of gas: molecules come and go all the time. The same is true of a patch of metal surface under a gas, or of the electrons in a wire that is part of a circuit. What stays fixed is not the number of particles but the conditions imposed by the surroundings: their temperature and their [chemical potential](chemical-potential.md). For such systems the right energy function is the **grand potential** $\Omega$, also called the *Landau free energy*. It plays the role that the Helmholtz free energy plays for a closed vessel. The picture to keep in mind is a vessel connected to a huge tank: particles enter as long as each one lowers the total, and $\Omega$ is the bottom of the valley where the exchange settles.

## Definition and differential

With $U$ the internal energy, $T$ the absolute temperature, $S$ the entropy, $\mu$ the chemical potential in $\mathrm{J/mol}$ and $N$ the amount of substance in moles,

$$
\Omega = F - \mu N = U - TS - \mu N ,
$$

where $F$ is the [Helmholtz free energy](../thermodynamic-potentials/helmholtz-free-energy.md). $\Omega$ is measured in joules. Start from $\dd F = -S\,\dd T - p\,\dd V + \mu\,\dd N$, with $p$ the pressure and $V$ the volume, and subtract $\dd(\mu N) = \mu\,\dd N + N\,\dd\mu$:

$$
\dd\Omega = -S\,\dd T - p\,\dd V - N\,\dd\mu .
$$

The term $\mu\,\dd N$ has cancelled, and $\mu$ has taken the place of $N$ as an independent variable. This exchange of a variable for its slope is a [Legendre transform](../../mechanics/hamiltonian-mechanics/legendre-transform.md). If $\Omega(T, V, \mu)$ is known, everything else follows by differentiation:

$$
S = -\left(\frac{\partial\Omega}{\partial T}\right)_{V,\mu}, \qquad p = -\left(\frac{\partial\Omega}{\partial V}\right)_{T,\mu}, \qquad N = -\left(\frac{\partial\Omega}{\partial\mu}\right)_{T,V} .
$$

## Why it is a minimum at equilibrium

Let the system have a fixed volume and exchange heat and particles with a reservoir so large that its temperature $T$ and chemical potential $\mu$ never change. When the system gains energy $\dd U$ and matter $\dd N$, the reservoir loses them. The reservoir's volume is also fixed, so its entropy changes by

$$
\dd S_\text{res} = \frac{\dd U_\text{res} - \mu\,\dd N_\text{res}}{T} = -\frac{\dd U - \mu\,\dd N}{T} .
$$

Add the entropy change $\dd S$ of the system and multiply by $T$:

$$
T\,\dd S_\text{tot} = T\,\dd S - \dd U + \mu\,\dd N = -\dd(U - TS - \mu N) ,
$$

because $T$ and $\mu$ are constant. The second law requires $\dd S_\text{tot} \ge 0$, so $U - TS - \mu N$ can only decrease, and equilibrium is its **minimum** at fixed $T$, $V$ and $\mu$.

During the approach the system is not yet in equilibrium with the reservoir, so the $\mu$ here is that of the *reservoir*. At fixed $T$ and $V$ the quantity to minimize is $F(N) - \mu N$. Setting its derivative to zero gives $(\partial F/\partial N)_{T,V} = \mu$: the system's own chemical potential has become equal to the reservoir's.

## Minus pressure times volume

For a homogeneous system large enough to be extensive, the [Euler relation](euler-relation-and-gibbs-duhem.md) states $U = TS - pV + \mu N$. Inserting this in the definition,

$$
\Omega = -pV .
$$

The minus sign has a simple meaning: $\Omega$ is lower where the pressure is higher, so if two phases compete for the same volume at given $T$ and $\mu$, the one with the higher pressure wins. There is also a direct argument. At fixed $T$ and $\mu$, the pressure of a homogeneous substance is fixed too, so $(\partial\Omega/\partial V)_{T,\mu} = -p$ is a constant, and $\Omega$ grows in proportion to $V$ from zero at zero volume.

So whoever calculates $\Omega(T, V, \mu)$ has found the equation of state. The result does not hold when size and shape matter: at an interface of area $A$ and surface tension $\gamma$ a term $\gamma A$ is added.

## Worked example: filling a litre

Connect an empty vessel of $V = 1\unit{L}$ to a large tank of ideal gas at $300\unit{K}$ and $1\unit{bar}$. For an ideal gas the chemical potential depends on density as $RT\ln(N/V)$ plus a function of $T$. Call $N_0$ the amount at which it equals the reservoir's value. Then the gas in the vessel, containing $N$, has a chemical potential higher than $\mu$ by $RT\ln(N/N_0)$, and

$$
\frac{\partial(F - \mu N)}{\partial N} = RT\ln\frac{N}{N_0} \quad\Longrightarrow\quad F - \mu N = RT\,N\left(\ln\frac{N}{N_0} - 1\right) ,
$$

which is zero for the empty vessel. The left panel of the figure plots it. The minimum is at $N = N_0 = pV/(RT) = 100/(8.314\times300) = 0.0401\unit{mol}$, and its value is

$$
\Omega = -RT\,N_0 = -100\unit{J} = -pV .
$$

![Left: a 1 litre vessel connected to a gas reservoir at 300 K and 1 bar. The quantity F minus mu N against the amount in the vessel has its minimum, minus 100 J, at 40 mmol: with less gas, more enters; with more, some leaves. Right: the minimum value against the chemical potential of the reservoir. The slope of the dashed tangent is minus the amount of gas.](../../../figures/thermodynamics/open-and-chemical-systems/grand-potential-minimum.svg)

A vessel holding half or twice the equilibrium amount has $-85\unit{J}$ or $-61\unit{J}$ instead. The right panel repeats the calculation for other reservoirs. Since the pressure of an ideal gas is proportional to $e^{\mu/RT}$, so is $-\Omega$. Its slope gives the amount of gas, $-\partial\Omega/\partial\mu = -\Omega/(RT) = pV/(RT)$, which is the ideal gas law.

## Connection with statistical mechanics

From here on, count $N$ in particles, so $\mu$ is an energy per particle and $R$ becomes the Boltzmann constant $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$. The grand partition function adds up all numbers of particles, with $Z_N$ the partition function for exactly $N$:

$$
\mathcal Z = \sum_{N=0}^{\infty}e^{\mu N/(k_\text{B}T)}\,Z_N, \qquad \Omega = -k_\text{B}T\ln\mathcal Z .
$$

For a monatomic ideal gas $Z_N = (V/\lambda^3)^N/N!$, where $\lambda = h/\sqrt{2\pi mk_\text{B}T}$ is the thermal wavelength of atoms of mass $m$ and $h$ is Planck's constant. The sum is the series of an exponential, so $\ln\mathcal Z = e^{\mu/(k_\text{B}T)}\,V/\lambda^3$ and $\Omega = -k_\text{B}T\,V\,e^{\mu/(k_\text{B}T)}/\lambda^3$, as in the right panel.

**A single adsorption site.** Suppose one spot on a surface is either empty or holds one atom, bound with energy $\varepsilon$. Then $\mathcal Z = 1 + e^{(\mu + \varepsilon)/(k_\text{B}T)}$. Differentiating $\Omega$ gives the average occupation, and expressing $\mu$ through the gas pressure, $e^{\mu/(k_\text{B}T)} = p\lambda^3/(k_\text{B}T)$,

$$
\theta = -\frac{\partial\Omega}{\partial\mu} = \frac{1}{1 + e^{-(\mu + \varepsilon)/(k_\text{B}T)}} = \frac{p}{p + p_0}, \qquad p_0 = \frac{k_\text{B}T}{\lambda^3}\,e^{-\varepsilon/(k_\text{B}T)} .
$$

This is the *Langmuir isotherm*. For argon with an illustrative $\varepsilon = 0.10\unit{eV}$ at $87.3\unit{K}$, $\lambda = 2.96\times10^{-11}\unit{m}$ and $p_0 = 79\unit{kPa}$, so at $10\unit{kPa}$ a site is filled $11\,\%$ of the time and at $100\unit{kPa}$ $56\,\%$. Warming to $100\unit{K}$ at $100\unit{kPa}$ cuts this to $14\,\%$. Counting with a fixed total number of atoms would have been much more awkward, and the same trick makes quantum gases tractable, such as the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md).

## Limits and common mistakes

- **Using $\Omega$ for a closed vessel.** If $N$ is fixed, minimize $F$; if $T$ and $p$ are fixed, minimize $G$. The potential must match what the surroundings control.
- **Applying $\Omega = -pV$ everywhere.** The adsorption site above has no volume and no pressure of its own, yet it has a grand potential.
- **Differentiating with the wrong variables fixed.** $N = -\partial\Omega/\partial\mu$ holds at constant $T$ and $V$, with $\Omega$ written in terms of $T$, $V$ and $\mu$.
- **Thinking that $N$ is exactly constant at equilibrium.** It fluctuates. For the ideal gas the typical relative fluctuation is $1/\sqrt N$, with $N$ counted in particles: about $6\times10^{-12}$ for the litre above, but large for a few particles.
- **Confusing symbols.** $\Omega$ often also denotes the number of microstates, a different quantity.
