---
id: thermodynamics/open-and-chemical-systems/chemical-potential
title: "Chemical potential"
summary: "The energy cost of adding particles, mu = (dG/dN)_{T,p}, for open systems."
prerequisites: [thermodynamics/thermodynamic-potentials/gibbs-free-energy]
tags: [thermodynamics, chemical-potential, open-systems]
aliases: [potenziale chimico]
references:
  - title: "Chemical potential"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chemical_potential"
    license: "CC-BY-SA-4.0"
    note: "Partial molar Gibbs energy at fixed T and p, internal and total (electrochemical) potential, and the Fermi level."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Open a bottle of perfume and the scent spreads through the room. Heat flows from hot to cold until temperatures match, and a piston moves until pressures match. What has to match before *particles* stop moving? The answer is the **chemical potential** $\mu$. It measures how much the free energy of a system rises when a little more of a substance is added. If the same molecule costs more free energy here than there, moving it there lowers the total, so matter drifts from high $\mu$ to low $\mu$. The picture to keep in mind is a "level" for matter, like the water level in connected tanks: the flow stops when the levels are equal, however different the tanks are.

## Definition

For a system whose amount of matter can change, the [fundamental relation](../thermodynamic-potentials/fundamental-thermodynamic-relation.md) gains one term:

$$
\dd U = T\,\dd S - p\,\dd V + \mu\,\dd N .
$$

Here $U$ is the internal energy in joules, $T$ the absolute temperature in kelvins, $S$ the entropy in $\mathrm{J/K}$, $p$ the pressure in pascals, $V$ the volume in cubic metres and $N$ the amount of substance. If $N$ is in moles, $\mu$ is in $\mathrm{J/mol}$, the choice made on this page. If $N$ counts particles, $\mu$ is in joules per particle, and the two differ by the factor $N_\text{A} = 6.022\times10^{23}\unit{mol^{-1}}$. In a mixture there is one term $\mu_i\,\dd N_i$ for each species.

Subtracting $\dd(TS)$ gives the [Helmholtz free energy](../thermodynamic-potentials/helmholtz-free-energy.md) $F = U - TS$, and adding $\dd(pV)$ to that gives the [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md) $G = F + pV$:

$$
\dd F = -S\,\dd T - p\,\dd V + \mu\,\dd N, \qquad \dd G = -S\,\dd T + V\,\dd p + \mu\,\dd N .
$$

The last term is the same in all three, because neither step touches it. Reading off its coefficient,

$$
\mu = \left(\frac{\partial U}{\partial N}\right)_{S,V} = \left(\frac{\partial F}{\partial N}\right)_{T,V} = \left(\frac{\partial G}{\partial N}\right)_{T,p} .
$$

These are three routes to one number. The variables held fixed matter: adding matter at constant $T$ and $V$ changes $U$ by an amount that is *not* $\mu$.

## Why matter flows down in chemical potential

Let two regions 1 and 2, at the same temperature and with fixed volumes, exchange an amount $\dd N$, positive when it passes from 1 to 2. The total free energy changes by

$$
\dd F = \mu_1(-\dd N) + \mu_2\,\dd N = (\mu_2 - \mu_1)\,\dd N .
$$

At fixed $T$ and $V$ a spontaneous change lowers $F$. So if $\mu_1 > \mu_2$, then $\dd N > 0$: matter goes from the higher to the lower chemical potential, until the two are equal. The full argument from maximum entropy, which also covers temperature and pressure, is in [conditions for phase equilibrium](../thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md).

For a single substance there is a simple reading of $\mu$. At given $T$ and $p$, twice the matter has twice the Gibbs energy, so $G = N\,g(T, p)$ and

$$
\mu = \left(\frac{\partial G}{\partial N}\right)_{T,p} = g(T, p) = \frac GN .
$$

The chemical potential of a pure substance is its Gibbs free energy per mole. Dividing $\dd G$ for fixed $N$ by $N$ then gives $\dd\mu = -s\,\dd T + v\,\dd p$, with $s$ and $v$ the molar entropy and volume. In a mixture it is a sum, $G = \sum_i\mu_iN_i$, as shown in [Euler relation and Gibbs–Duhem equation](euler-relation-and-gibbs-duhem.md).

## The ideal gas

At constant temperature $\dd\mu = v\,\dd p$, and one mole of ideal gas has $v = RT/p$, with $R = 8.314\unit{J/(mol\,K)}$. Integrating from a standard pressure $p^\circ$, usually $1\unit{bar}$, to $p$:

$$
\mu(T, p) = \mu^\circ(T) + \int_{p^\circ}^{p}\frac{RT}{p'}\,\dd p' = \mu^\circ(T) + RT\ln\frac{p}{p^\circ} .
$$

The logarithm means that equal *ratios* of pressure give equal steps of $\mu$. At $298.15\unit{K}$ each doubling adds $RT\ln2 = 1.72\unit{kJ/mol}$, whether from $0.5$ to $1\unit{bar}$ or from $2$ to $4$, as the left panel of the figure shows. In a mixture of ideal gases each species follows the same formula with its own partial pressure $p_i$. This logarithm is the source of the [law of mass action](law-of-mass-action.md).

![Left: chemical potential of an ideal gas at 298 K against pressure, relative to its value at 1 bar. Every doubling of the pressure (dashed steps) raises it by the same 1.72 kJ/mol (arrows). Right: a nitrogen column at 290 K. With height the gas term (solid) falls exactly as much as the gravitational energy (dashed) rises, so their sum (dotted) is uniform.](../../../figures/thermodynamics/open-and-chemical-systems/chemical-potential-gas-and-height.svg)

**Worked example: argon.** The entropy of argon at $298.15\unit{K}$ and $1\unit{bar}$ is $s = 154.85\unit{J/(mol\,K)}$ ([entropy of an ideal gas](../second-law/entropy-of-an-ideal-gas.md)). Counting energy from atoms at rest, $U/N = \frac32RT = 3.72\unit{kJ/mol}$ and $pV/N = RT = 2.48\unit{kJ/mol}$. Then

$$
\mu = \frac{U + pV - TS}{N} = 3.72 + 2.48 - 46.17 = -39.97\unit{kJ/mol} ,
$$

or $-0.41\unit{eV}$ per atom. Why negative? Read it as $(\partial U/\partial N)_{S,V}$. One more atom brings many new arrangements and so more entropy. To keep $S$ fixed, the gas must be cooled at the same time, and $U$ falls.

## External fields: the isothermal atmosphere

If particles also have potential energy in an external field, it is part of the cost of moving them. In gravity the quantity that must be uniform is $\mu + Mgh$, with $M$ the molar mass, $g$ the acceleration of gravity and $h$ the height. For an ideal gas at uniform $T$, with $p_0$ the pressure at the bottom,

$$
RT\ln\frac{p(h)}{p_0} + Mgh = 0 \quad\Longrightarrow\quad p(h) = p_0\,e^{-Mgh/(RT)} ,
$$

the **barometric formula**. For nitrogen, $M = 0.0280\unit{kg/mol}$, at $290\unit{K}$, the height over which the pressure falls by a factor $e$ is $RT/(Mg) = 2411/0.2747 = 8.8\times10^3\unit{m}$. At $5\unit{km}$ the gravitational energy is $1.37\unit{kJ/mol}$, the gas term is $-1.37\unit{kJ/mol}$, and $p/p_0 = 0.57$. The right panel shows the balance. The real atmosphere is colder higher up, so this is only a model of it.

**Check.** The same result follows from hydrostatics: $\dd p/\dd h = -\rho g$ with density $\rho = pM/(RT)$ has this exponential as its solution.

For ions and electrons the external term is electrical, $z\mathcal F\phi$, with $z$ the charge number, $\mathcal F = 96\,485\unit{C/mol}$ the Faraday constant and $\phi$ the electric potential. The sum is the **electrochemical potential**. For a singly charged ion in dilute solution, where $\mu$ is also logarithmic in the concentration, a tenfold ratio of concentrations is balanced at $298\unit{K}$ by $RT\ln10/\mathcal F = 59\unit{mV}$. Batteries and nerve cells work with voltages of this origin.

## Common mistakes and limits

- **"Particles always move from high to low concentration."** They move down in $\mu$. In the column above, equilibrium has *unequal* concentrations; the same is true of a liquid and its vapour.
- **Forgetting the logarithm's reference.** Only $p/p^\circ$ can go into a logarithm. A value of $\mu$ means something only with its standard state and its zero of energy.
- **Comparing $\mu$ at different temperatures.** With unequal $T$, the entropy argument compares $\mu/T$, and heat and matter flows are coupled ([fluxes and forces](../irreversible-thermodynamics/fluxes-and-forces.md)).
- **Mixing internal and total.** Some texts call $\mu + Mgh$ the chemical potential, others only the first term. Check which is meant.
- **Using the ideal formula for dense gases.** At high pressure $v \ne RT/p$, and the pressure in the logarithm is replaced by a corrected one, the *fugacity*.

## Connections

This page builds on the [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md). Equal $\mu$ across an interface gives phase equilibrium; the balance $\sum_i\nu_i\mu_i = 0$ gives [chemical equilibrium](chemical-equilibrium.md); its lowering by a solute gives [osmotic pressure](osmotic-pressure.md). When $\mu$ rather than $N$ is controlled, the natural potential is the [grand potential](grand-potential.md). For electrons in solids, $\mu$ is called the *Fermi level*; at low temperature it is close to the Fermi energy of the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md).
