---
id: condensed-matter-physics/lattice-dynamics/lattice-heat-capacity
title: Lattice heat capacity
summary: Contribution of lattice vibrations to specific heat, from the Einstein and Debye models and the T-cubed law at low temperature.
prerequisites:
  - condensed-matter-physics/lattice-dynamics/phonon-dispersion-relations
tags: [condensed-matter, heat-capacity, phonons, debye-model, density-of-states]
aliases: [calore specifico reticolare, capacità termica del reticolo]
references:
  - title: Debye model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Debye_model
    license: CC-BY-SA-4.0
    note: Checked the T-cubed law, the validity at the two temperature limits, the table value 343 K for copper, fitted Debye temperatures that vary with T, and the electronic term.
  - title: Einstein solid
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Einstein_solid
    license: CC-BY-SA-4.0
    note: Checked the 1907 date, the single-frequency assumption and the exponential fall at low temperature that experiments contradict.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Warming a crystal mostly means shaking its atoms harder. The lattice vibrations take up nearly all the heat in an insulator, and in a metal too except within a few kelvin of absolute zero. The amount depends on temperature in a way that reveals the [dispersion relations](phonon-dispersion-relations.md): a cold crystal excites only its slowest waves, a hot one all of them. This page starts from the true spectrum of a crystal, shows which results hold for any crystal, and then places the Einstein and Debye models as two ways of simplifying the spectrum.

## The idea in words

Every vibration mode of angular frequency $\omega$ is a quantum oscillator that accepts energy in steps $\hbar\omega$, the phonons. If the thermal energy $k_\text{B}T$ is much larger than the step, the mode holds an average energy $k_\text{B}T$, like a classical oscillator. If it is much smaller, the mode is frozen. So temperature acts like a slider along the frequency axis: modes below about $k_\text{B}T/\hbar$ count, modes above do not.

The heat capacity is then a count of the active modes. At low temperature only the bottom of the acoustic branches is active. There every crystal looks the same, a medium that carries sound, and the count grows as $T^3$. At high temperature all modes are active and the count is $3N$ for $N$ atoms, again the same for every crystal. The individual character of a solid shows in between.

## Precise statement

Let $N$ be the number of atoms, $V$ the volume, $k_\text{B}$ the Boltzmann constant and $T$ the absolute temperature. The **density of modes** $g(\omega)$ is defined so that $g(\omega)\,\dd\omega$ is the number of modes with frequency between $\omega$ and $\omega+\dd\omega$, over all branches. Its integral is $3N$. In the harmonic approximation the heat capacity at constant volume, in $\mathrm{J/K}$, is

$$
C_V(T) = k_\text{B}\int_0^\infty g(\omega)\,\frac{x^2e^x}{(e^x-1)^2}\,\dd\omega,\qquad x = \frac{\hbar\omega}{k_\text{B}T} .
$$

Two limits hold for any harmonic three-dimensional crystal:

$$
C_V\to\frac{2\pi^2}5\,k_\text{B}V\left(\frac{k_\text{B}T}{\hbar v_\text{D}}\right)^3\quad(T\to0),\qquad
C_V\simeq3Nk_\text{B}\left[1-\frac1{12}\left(\frac\hbar{k_\text{B}T}\right)^2\overline{\omega^2}\right]\quad(T\text{ large}).
$$

Here $\overline{\omega^2}$ is the average of $\omega^2$ over all modes, and $v_\text{D}$ is an average speed of sound, defined by $1/v_\text{D}^3 = \tfrac13\sum_s\langle1/v_s^3\rangle$. The sum runs over the three acoustic branches, and $\langle\cdot\rangle$ is the average over directions of $\vec k$.

## Derivation

**One mode.** The mean number of phonons in a mode is $1/(e^x-1)$, so its mean energy above the ground state is $\hbar\omega/(e^x-1)$. Since $\dd x/\dd T = -x/T$, the derivative with respect to $T$ is $k_\text{B}x^2e^x/(e^x-1)^2$. Summing over modes gives the general formula.

**Low temperature.** Only modes with small $\omega$ contribute, that is, acoustic waves near $\vec k = 0$, where $\omega = v_s(\vec n)\,k$. The speed may depend on the direction $\vec n$ of $\vec k$. Allowed wave vectors have density $V/8\pi^3$, so the thermal energy is

$$
U = \sum_s\frac V{8\pi^3}\int\dd\Omega\int_0^\infty\frac{\hbar v_sk}{e^{\hbar v_sk/k_\text{B}T}-1}\,k^2\,\dd k ,
$$

where $\dd\Omega$ is the element of solid angle. Extending the integral to infinity is harmless, because the exponential cuts it off well inside the Brillouin zone. With $x = \hbar v_sk/k_\text{B}T$ the inner integral is

$$
\frac{(k_\text{B}T)^4}{(\hbar v_s)^3}\int_0^\infty\frac{x^3}{e^x-1}\,\dd x = \frac{(k_\text{B}T)^4}{(\hbar v_s)^3}\,\frac{\pi^4}{15} .
$$

The integral over angles gives $4\pi\langle1/v_s^3\rangle$, and the sum over branches $3/v_\text{D}^3$. Hence $U = \tfrac{\pi^2}{10}V(k_\text{B}T)^4/(\hbar v_\text{D})^3$, whose derivative is the $T^3$ law. Optical branches do not appear: their smallest frequency is finite, and they contribute only terms of order $e^{-\hbar\omega/k_\text{B}T}$.

**High temperature.** For small $x$, $x^2e^x/(e^x-1)^2 = 1-x^2/12+\dots$ Integrating against $g(\omega)$ gives the second limit.

## The two models as simplified spectra

The [dispersion relations](phonon-dispersion-relations.md) must be computed or measured over the whole Brillouin zone to obtain $g(\omega)$. The classic models replace $g$ by a simple function.

- **Einstein (1907):** all modes have one frequency $\omega_\text{E}$. This suits *optical* branches, which are often nearly flat. As a model of the whole crystal it fails in the cold, since it gives an exponential fall.
- **Debye (1912):** $g = 9N\omega^2/\omega_\text{D}^3$ up to a cut-off $\omega_\text{D}$, chosen so that there are $3N$ modes. This is the correct low-frequency form, continued beyond its range. With the **Debye temperature** $\theta_\text{D} = \hbar\omega_\text{D}/k_\text{B}$, the low-temperature limit reads

$$
C_V = \frac{12\pi^4}5Nk_\text{B}\left(\frac T{\theta_\text{D}}\right)^3,\qquad \theta_\text{D} = \frac{\hbar v_\text{D}}{k_\text{B}}\left(\frac{6\pi^2N}V\right)^{1/3} .
$$

The full formulas are derived on the page on the *Einstein and Debye models of solids* in statistical mechanics.

For a crystal with $r$ atoms per primitive cell, a sensible compromise is a Debye spectrum for the three acoustic branches, which hold $3N/r$ modes, plus one Einstein term for each optical branch. The cut-off of the acoustic part is then lower than the tabulated $\theta_\text{D}$, which counts all atoms, by a factor $r^{1/3}$. For NaCl, with $\theta_\text{D}\approx322\unit K$ and $r = 2$, it is $256\unit K$.

## Worked example: a crystal whose spectrum we know

How good is the Debye model? We can test it on a crystal simple enough to solve. Take a face-centred cubic lattice with the mass and cube edge of copper ($a = 0.3615\unit{nm}$, $m = 1.055\times10^{-25}\unit{kg}$), and springs of stiffness $K = 30.4\unit{N/m}$ between nearest neighbours only. This $K$ reproduces the speed $4340\unit{m/s}$ of longitudinal waves along the cube edge. A computer diagonalizes the dynamical matrix at $1.7$ million wave vectors and collects the frequencies.

![Left: the fraction of modes per unit frequency of the crystal with springs, solid, has two peaks and ends at 7.6 THz; the Debye spectrum with the same speeds of sound, dashed, agrees only at low frequency. Right: the Debye temperature that reproduces the heat capacity of the same crystal falls from 385 K in the cold to about 330 K near 50 K, and tends to 335 K when hot](../../../figures/condensed-matter-physics/lattice-dynamics/exact-and-debye-spectrum.svg)

**Cold limit by hand.** Averaging over directions gives $v_\text{D} = 2942\unit{m/s}$. With $N/V = 4/a^3 = 8.47\times10^{28}\unit{m^{-3}}$ we find $\theta_\text{D} = 385\unit K$.

**Hot limit by hand.** The trace of the dynamical matrix is $\tfrac Km\sum(1-\cos\vec k\cdot\vec R)$ over the 12 neighbours. The cosine averages to zero over the zone, so the mean of the three eigenvalues is $\overline{\omega^2} = 4K/m$. In the Debye model $\overline{\omega^2} = \tfrac35\omega_\text{D}^2$. The Debye temperature that fits the hot side is therefore $\tfrac\hbar{k_\text{B}}\sqrt{\tfrac53\cdot\tfrac{4K}m} = 335\unit K$.

The two limits ask for different values, so no single $\theta_\text{D}$ is right. Heat capacities per mole, in $\mathrm{J/(mol\,K)}$:

| $T$ | full spectrum | Debye, $385\unit K$ | Debye, $335\unit K$ |
|---|---|---|---|
| $10\unit K$ | $0.0356$ | $0.0342$ | $0.0518$ |
| $50\unit K$ | $5.42$ | $3.80$ | $5.26$ |
| $100\unit K$ | $15.2$ | $13.1$ | $15.1$ |
| $300\unit K$ | $23.5$ | $23.0$ | $23.5$ |

The value from sound is accurate only below about $10\unit K$. Real copper has $\theta_\text{D} = 343\unit K$ in tables: its shear waves are softer than those of this model.

## Separating lattice and electrons in a metal

In a metal the conduction electrons of the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md) add a term $\gamma T$. At low temperature $C = \gamma T+AT^3$, or

$$
\frac CT = \gamma+AT^2 .
$$

Plotted against $T^2$, the measured $C/T$ is a straight line. The intercept gives the electrons and the slope the lattice. For copper $\theta_\text{D} = 343\unit K$ corresponds to $A = 0.0482\unit{mJ/(mol\,K^4)}$, and $\gamma\approx0.69\unit{mJ/(mol\,K^2)}$. The two terms are equal at $T = \sqrt{\gamma/A} = 3.8\unit K$. At $10\unit K$ the lattice already contributes seven times as much as the electrons.

## Checks

**Dimensions.** $k_\text{B}T/\hbar v_\text{D}$ is an inverse length, so $V(k_\text{B}T/\hbar v_\text{D})^3$ is a number and $C_V$ has the units of $k_\text{B}$.

**Classical limit.** For $T\to\infty$, $C_V\to3Nk_\text{B}$, or $24.9\unit{J/(mol\,K)}$ per mole of atoms: the Dulong-Petit value. Masses and springs drop out.

**Other dimensions.** The factor $k^2\dd k$ becomes $k^{d-1}\dd k$ in $d$ dimensions, so waves with $\omega\propto k$ give $C\propto T^d$. The cube in the law is the dimension of space.

## Common mistakes and limits

- **Using the $T^3$ law too high.** It needs $T$ well below $\theta_\text{D}$; in the example the error at $20\unit K$, one nineteenth of $\theta_\text{D}$, is already $19\%$.
- **Comparing tabulated Debye temperatures without asking how they were fitted.** Values from sound, from low-temperature data and from room-temperature data differ.
- **Mixing moles of atoms and moles of formula units.** One mole of NaCl has two moles of atoms, and its classical limit is $6R$, with $R$ the gas constant.
- **Identifying $C_V$ with the measured $C_p$.** They differ by thermal expansion; for copper at $300\unit K$ by about $0.7\unit{J/(mol\,K)}$. This and other effects of *Anharmonicity* are absent here.
- **Expecting the law in glasses.** The derivation needs sound waves to be the only slow excitations. This holds for ordered, non-magnetic insulators, but glasses have other slow motions besides sound.

## Connections

The page combines the [phonons](phonons.md) of a crystal with their [dispersion relations](phonon-dispersion-relations.md). The *phonon gas* page looks at the same system as a gas of bosons. Multiplied by the speed and mean free path of the phonons, the heat capacity gives the *Lattice thermal conductivity*.
