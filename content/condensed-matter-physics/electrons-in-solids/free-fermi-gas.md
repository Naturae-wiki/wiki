---
id: condensed-matter-physics/electrons-in-solids/free-fermi-gas
title: Free Fermi gas
summary: Non-interacting electrons filling states up to the Fermi energy, giving the density of states and electronic specific heat of metals.
prerequisites: []
tags: [condensed-matter, metals, fermions, density-of-states, heat-capacity]
aliases: [gas di Fermi, gas di elettroni liberi, modello a elettroni liberi]
references:
  - title: Fermi gas
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fermi_gas
    license: CC-BY-SA-4.0
    note: Checked Fermi's 1926 paper, the Fermi sphere and wave vector, the definition of the Fermi temperature, degeneracy pressure and conduction-electron densities of 1e28 to 1e29 per cubic metre.
  - title: Free electron model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Free_electron_model
    license: CC-BY-SA-4.0
    note: Checked Sommerfeld's 1927-28 model, the linear electronic heat capacity, the factor of about 100 against the classical value, and the model's successes and failures.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The free Fermi gas is the simplest model of the conduction electrons in a metal: a box full of electrons that do not interact with each other or with the ions, obeying only the Pauli exclusion principle. It sounds too crude to be useful, yet it explains why metals have electrons moving at a thousand kilometres per second even at absolute zero, why their electrons contribute almost nothing to the heat capacity at room temperature, and why that small contribution grows linearly with temperature. Arnold Sommerfeld built the model in 1927–28 by applying the statistics that Enrico Fermi had introduced in 1926 to the older classical electron gas of Drude.

## The idea in words

Classical particles in a box can all sit in the lowest-energy state when the gas is cold. Electrons cannot: no two of them may occupy the same quantum state, and each state of motion can hold at most two electrons, one of each spin. To place $N$ electrons in a cold metal, we must fill the states one by one, starting from the bottom, until all electrons are placed. The energy of the last filled state is the **Fermi energy** $E_F$.

In momentum space the filled states form a ball, the **Fermi sphere**, whose surface is the Fermi surface. Because a metal has about $10^{29}$ electrons per cubic metre, the ball is large: $E_F$ is several electronvolts, a hundred times larger than the thermal energy $k_BT$ at room temperature. Warming the metal can therefore only disturb electrons in a thin shell near the Fermi surface. Deeper electrons have no empty state within reach, so they cannot absorb thermal energy at all. This one picture, sketched in the figure, explains the thermal behaviour of the gas.

## Precise statement

Put $N$ electrons of mass $m_e$ in a cube of volume $V$, with number density $n = N/V$. Each electron has energy $E = \hbar^2k^2/2m_e$, where $\vec k$ is its wave vector. At $T = 0$ the occupied states fill a sphere of radius $k_F$, the **Fermi wave vector**:

$$
k_F = (3\pi^2 n)^{1/3},\qquad E_F = \frac{\hbar^2 k_F^2}{2m_e} = \frac{\hbar^2}{2m_e}(3\pi^2 n)^{2/3}
$$

The Fermi velocity is $v_F = \hbar k_F/m_e$ and the Fermi temperature $T_F = E_F/k_B$. The **density of states**, the number of states per unit energy and unit volume, is

$$
g(E) = \frac{1}{2\pi^2}\left(\frac{2m_e}{\hbar^2}\right)^{3/2}\sqrt E = \frac{3n}{2E_F}\sqrt{\frac{E}{E_F}}
$$

in $\mathrm{J^{-1}\,m^{-3}}$. At $T = 0$ the mean energy per electron is $\tfrac35E_F$. At temperature $T \ll T_F$ the electronic heat capacity per electron is

$$
c_\text{el} = \frac{\pi^2}{2}\,k_B\,\frac{T}{T_F}
$$

linear in $T$ and far below the classical value $\tfrac32k_B$.

## Where it comes from

**Counting states.** Impose periodic boundary conditions on a cube of side $L$, so the wave functions are plane waves $e^{i\vec k\cdot\vec r}$ with $k_x, k_y, k_z$ each an integer multiple of $2\pi/L$. Each allowed $\vec k$ occupies a volume $(2\pi/L)^3 = 8\pi^3/V$ of $k$-space. A sphere of radius $k$ therefore holds $\tfrac43\pi k^3 \cdot V/8\pi^3$ allowed wave vectors, and twice as many states once spin is counted:

$$
N(k) = 2\cdot\frac{4\pi k^3/3}{8\pi^3/V} = \frac{Vk^3}{3\pi^2}
$$

Setting $N(k_F) = N$ gives $k_F^3 = 3\pi^2 n$, the first result.

**Density of states.** Write the number of states below energy $E$ per unit volume, $N(E)/V = (2m_eE/\hbar^2)^{3/2}/3\pi^2$, and differentiate with respect to $E$: the derivative is the $\sqrt E$ formula above. Comparing with $n = (2m_eE_F/\hbar^2)^{3/2}/3\pi^2$ gives the compact form $g(E_F) = 3n/2E_F$.

**Ground-state energy.** The total energy per unit volume is $\int_0^{E_F} E\,g(E)\,\dd E$, and with $g \propto \sqrt E$,

$$
\frac{\int_0^{E_F}E^{3/2}\,\dd E}{\int_0^{E_F}E^{1/2}\,\dd E} = \frac{\tfrac25E_F^{5/2}}{\tfrac23E_F^{3/2}} = \frac35E_F
$$

Because this energy grows as $n^{2/3}$, squeezing the gas costs energy even at $T = 0$: the gas exerts a **degeneracy pressure** $P = \tfrac25nE_F$.

**Heat capacity.** At temperature $T$ the occupation of a state is the Fermi–Dirac function $f(E) = 1/(e^{(E-\mu)/k_BT} + 1)$, with chemical potential $\mu \approx E_F$ when $T \ll T_F$. It differs from a step only within a few $k_BT$ of $E_F$. A rough estimate already gives the answer: about $g(E_F)k_BT$ electrons per unit volume are excited, each gaining about $k_BT$, so the energy rises by about $g(E_F)(k_BT)^2$ and the heat capacity is about $2g(E_F)k_B^2T$. The careful calculation (the Sommerfeld expansion) replaces the 2 by $\pi^2/3$:

$$
C_\text{el} = \frac{\pi^2}{3}g(E_F)\,k_B^2T = \frac{\pi^2}{2}\,n k_B\frac{T}{T_F}
$$

per unit volume, using $g(E_F) = 3n/2k_BT_F$.

![Number of electrons per unit energy in a free Fermi gas. The dotted curve is the density of states, rising as the square root of $E$. At $T = 0$ every state up to $E_F$ is filled (shaded). At $k_BT = 0.05E_F$ (dashed) only states within a few $k_BT$ of $E_F$ change occupation](../../../figures/condensed-matter-physics/electrons-in-solids/fermi-gas-occupied-states.svg)

## Worked example: copper

Copper has density $8.96\unit{g/cm^3}$ and molar mass $63.55\unit{g/mol}$, and gives one conduction electron per atom. So

$$
n = \frac{8960\unit{kg/m^3}}{0.06355\unit{kg/mol}}\times6.022\times10^{23}\unit{mol^{-1}} = 8.49\times10^{28}\unit{m^{-3}}
$$

Then $k_F = (3\pi^2 n)^{1/3} = 1.36\times10^{10}\unit{m^{-1}}$ and

$$
E_F = \frac{(1.055\times10^{-34})^2(1.36\times10^{10})^2}{2\times9.109\times10^{-31}}\unit{J} = 1.13\times10^{-18}\unit{J} = 7.04\unit{eV}
$$

The Fermi temperature is $T_F = 8.2\times10^4\unit{K}$, and the fastest electrons move at $v_F = 1.57\times10^6\unit{m/s}$, about half a per cent of the speed of light, even at absolute zero.

At room temperature the electronic heat capacity per electron, compared with the classical $\tfrac32k_B$, is $\tfrac{\pi^2}{3}T/T_F = 0.012$. For one mole the electronic term is $\gamma T$ with $\gamma = \tfrac{\pi^2}{2}R/T_F = 0.50\unit{mJ/(mol\,K^2)}$, so at $300\unit K$ it is only $0.15\unit{J/(mol\,K)}$, compared with the $25\unit{J/(mol\,K)}$ of the lattice vibrations. The measured $\gamma$ of copper is about $0.69\unit{mJ/(mol\,K^2)}$, larger by a factor of about $1.4$; the difference is absorbed into an *effective mass* that accounts for the lattice and the interactions. Below a few kelvin the lattice term falls as $T^3$, and the linear electronic term becomes the larger one, which is how $\gamma$ is measured.

## Checks

- **Dimensions.** $\hbar^2k^2/m_e$ has units $\mathrm{J^2s^2\,m^{-2}/kg} = \mathrm{J}$, since $1\unit J = 1\unit{kg\,m^2/s^2}$. The pressure $\tfrac25nE_F$ has units $\mathrm{J/m^3} = \mathrm{Pa}$.
- **Counting.** $\int_0^{E_F}g(E)\,\dd E = \tfrac{3n}{2E_F}\cdot\tfrac23E_F = n$: the density of states holds exactly the electrons we placed.
- **High-temperature limit.** When $T \gg T_F$ the occupations are all small, the exclusion principle no longer matters, and the gas becomes classical with $c = \tfrac32k_B$. The formula $c_\text{el} \propto T/T_F$ is valid only for $T \ll T_F$, which for metals holds up to their melting points.
- **Degeneracy pressure.** For copper $P = \tfrac25nE_F = 38\unit{GPa}$ and the bulk modulus $\tfrac23nE_F = 64\unit{GPa}$, the same order as copper's measured bulk modulus of about $140\unit{GPa}$. The pressure is balanced in a real metal by the attraction of the ions.

## Common mistakes

- **Thinking $E_F$ is a thermal energy.** The Fermi energy comes from the exclusion principle and density, not from temperature; $T_F$ is only a convenient scale and the gas is nowhere near that hot.
- **Forgetting the spin factor of 2**, which changes $k_F$ by $2^{1/3}$ and $E_F$ by $2^{2/3}$.
- **Using equipartition for electrons.** Giving each electron $\tfrac32k_B$ predicts a heat capacity of metals much larger than measured, the puzzle the Fermi gas solved.
- **Confusing $\mu$ and $E_F$.** The chemical potential equals $E_F$ only at $T = 0$; in a metal it differs by a fraction of order $(T/T_F)^2$, which is negligible at room temperature.
- **Taking the model too far.** Free electrons get the Hall coefficient wrong for many metals and cannot explain insulators or semiconductors at all; for those the periodic potential of the ions is essential.

## Connections

The gas obeys the same thermodynamics as any system with a [heat capacity](../../thermodynamics/temperature-and-heat/heat-capacity.md), and its failure of [equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md) is the quantum effect at its heart. *Bloch's theorem* adds the periodic potential of the ions, turning the parabola $E = \hbar^2k^2/2m_e$ into bands but keeping the idea of filling states up to a Fermi surface. *Pauli paramagnetism* uses the density of states at $E_F$ in the same way as the heat capacity does, and *BCS theory* and the *Kondo effect* both describe new physics of the electrons in the thin shell near the Fermi surface. The same model, with neutrons or relativistic electrons in place of conduction electrons, gives the degeneracy pressure of *white dwarfs* and *neutron stars*.
