---
id: thermodynamics/temperature-and-heat/ideal-gas-law
title: "Ideal gas law"
summary: "The equation of state pV = nRT, its experimental basis (Boyle, Charles, Gay-Lussac) and the gas constant."
prerequisites: [thermodynamics/temperature-and-heat/thermometry]
tags: [thermodynamics, ideal-gas, equation-of-state]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Pressure, volume, and temperature\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\": the ideal gas law."
  - title: "Ideal gas law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ideal_gas_law"
    license: "CC-BY-SA-4.0"
    note: "Clapeyron's 1834 combination of the empirical laws; R = N_A k_B."
  - title: "Gas laws"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gas_laws"
    license: "CC-BY-SA-4.0"
    note: "Boyle 1662, Avogadro 1811; pressure law also called Amontons's law."
  - title: "Molar volume"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Molar_volume"
    license: "CC-BY-SA-4.0"
    note: "Molar volume of an ideal gas at 273.15 K and 101.325 kPa or 100 kPa; value of R."
  - title: "Compressibility factor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Compressibility_factor"
    license: "CC-BY-SA-4.0"
    note: "Z of air at 300 K and 1 bar."
aliases: [legge dei gas perfetti, equazione di stato dei gas perfetti, equazione di Clapeyron]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Squeeze a gas and its pressure rises; heat it in a closed bottle and the pressure rises again; let it out into a larger space and it cools or spreads. At low density, all gases do this in the same way, whatever they are made of: helium, air and steam far from condensing obey one simple relation between pressure, volume, temperature and the amount of gas. This relation, the **ideal gas law**, is the first and most used [equation of state](equations-of-state.md). The picture behind it is a crowd of tiny molecules flying freely and bouncing off the walls, so far apart that their size and their mutual attraction do not matter.

## Statement

$$
pV = nRT = Nk_\text{B}T
$$

The symbols, with their SI units:

- $p$, the absolute pressure of the gas, in pascals ($1\unit{Pa} = 1\unit{N/m^2}$);
- $V$, the volume of the container, in cubic metres;
- $n$, the amount of gas, in moles, and $N = nN_\text{A}$ the number of molecules, with $N_\text{A} = 6.022\,140\,76\times10^{23}\unit{mol^{-1}}$ the Avogadro constant;
- $T$, the absolute temperature, in kelvins;
- $R = 8.314\unit{J/(mol\,K)}$, the molar gas constant, and $k_\text{B} = R/N_\text{A} = 1.380\,649\times10^{-23}\unit{J/K}$, the Boltzmann constant.

Since the 2019 redefinition of the SI, $N_\text{A}$ and $k_\text{B}$ are exact by definition, so $R = N_\text{A}k_\text{B} = 8.314\,462\,618\ldots\unit{J/(mol\,K)}$ is exact too. The two forms say the same thing: $R$ is the constant per mole, $k_\text{B}$ the same constant per molecule.

**Dimensional check.** A pascal times a cubic metre is $\mathrm{N/m^2}\cdot\mathrm{m^3} = \mathrm{N\,m} = \mathrm{J}$, and $nRT$ is $\mathrm{mol}\cdot\mathrm{J/(mol\,K)}\cdot\mathrm{K} = \mathrm{J}$. The product $pV$ is an energy, a hint of its molecular meaning below.

## The empirical laws behind it

The law combines older observations, each holding two of the variables fixed:

- **Boyle's law** (Robert Boyle, 1662): at constant $T$ and fixed amount, $pV = \text{const}$;
- **Charles's law**: at constant $p$, $V \propto T$;
- **Gay-Lussac's law** (also called Amontons's law, or the pressure law): at constant $V$, $p \propto T$;
- **Avogadro's law** (1811): equal volumes of different gases at the same $p$ and $T$ contain the same number of molecules.

Clapeyron first wrote them as a single law in 1834. The combination takes two steps. Take a fixed amount of gas from a state $(p_1, V_1, T_1)$ to a state $(p_2, V_2, T_2)$ along a detour: first change the pressure to $p_2$ at constant temperature $T_1$, reaching a volume $V'$; then change the temperature to $T_2$ at constant pressure $p_2$. Boyle's law for the first leg gives $p_1V_1 = p_2V'$; Charles's law for the second gives $V'/T_1 = V_2/T_2$. Eliminating $V'$:

$$
\frac{p_1V_1}{T_1} = \frac{p_2V_2}{T_2}
$$

So $pV/T$ is the same in every state of a given sample. Avogadro's law says that this constant, for given $p$ and $T$, is proportional to the number of molecules, so $pV/T = nR$ with one constant $R$ for every gas. That universality is the remarkable part. Gay-Lussac's law then follows as a consequence rather than an extra input.

Charles's and Gay-Lussac's laws need a temperature scale on which $V$ or $p$ is proportional to $T$; this is the absolute scale, which the gas thermometer realizes. In fact the ideal gas law and the kelvin scale were built together: the constant-volume [gas thermometer](thermometry.md) defines temperature by the pressure of a gas in the limit of zero density, where the law is exact.

![Isotherms of an ideal gas in the $p$–$V$ plane: hyperbolas $pV = nRT$, higher for higher temperatures.](../../../figures/thermodynamics/temperature-and-heat/ideal-gas-isotherms.svg)

Each curve in the figure is Boyle's law at one temperature: $p = nRT/V$ is a hyperbola, and doubling $T$ doubles the pressure at every volume.

## Molar volume and other forms

Dividing by $n$ gives the **molar volume** $V_m = V/n = RT/p$, the same for every ideal gas. At $0^\circ\mathrm{C}$ and $101.325\unit{kPa}$ (one standard atmosphere) it is $22.414\unit{L}$; at $0^\circ\mathrm{C}$ and the IUPAC standard pressure of $100\unit{kPa}$ it is $22.711\unit{L}$; at $20^\circ\mathrm{C}$ and $101.325\unit{kPa}$ about $24.06\unit{L}$. The number of molecules per unit volume at $0^\circ\mathrm{C}$ and one atmosphere is $N/V = p/(k_\text{B}T) \approx 2.687\times10^{25}\unit{m^{-3}}$.

With the mass density $\rho = nM/V$, where $M$ is the molar mass in $\mathrm{kg/mol}$, the law becomes

$$
p = \frac{\rho RT}{M}
$$

which is the form used for the atmosphere, where volume is not a natural variable. For a mixture of ideal gases, each component behaves as if it were alone and contributes a **partial pressure** $p_i = n_iRT/V$; the total pressure is $p = \sum_i p_i$ (Dalton's law), and $p_i/p = n_i/n$ is the mole fraction.

## Worked examples

**Example 1: a tyre after a drive.** A car tyre holds air at a gauge pressure of $2.2\unit{bar}$ at $10^\circ\mathrm{C}$. Tyre gauges read the excess over atmospheric pressure, so the absolute pressure is about $3.2\unit{bar}$. After a fast drive the air is at $40^\circ\mathrm{C}$. Treating the volume as fixed, $p_2 = p_1T_2/T_1 = 3.2\unit{bar}\cdot 313.15/283.15 \approx 3.54\unit{bar}$ absolute, so the gauge reading rises to about $2.5\unit{bar}$. Using Celsius temperatures instead would give $3.2\cdot40/10 = 12.8\unit{bar}$, an absurd result.

**Example 2: the air in a room.** A room measures $5\unit{m}\times4\unit{m}\times2.5\unit{m}$, so $V = 50\unit{m^3}$, at $20^\circ\mathrm{C}$ and $101.325\unit{kPa}$. The amount of air is

$$
n = \frac{pV}{RT} = \frac{101\,325\unit{Pa}\cdot50\unit{m^3}}{8.314\unit{J/(mol\,K)}\cdot293.15\unit{K}} \approx 2.08\times10^3\unit{mol}
$$

With the molar mass of dry air, $M \approx 0.0290\unit{kg/mol}$, the mass is about $60\unit{kg}$, and the density $\rho = pM/(RT) \approx 1.20\unit{kg/m^3}$. The room holds about $1.25\times10^{27}$ molecules.

**Example 3: a diving cylinder.** A $12\unit{L}$ cylinder is filled to $200\unit{bar}$ at $15^\circ\mathrm{C}$. It holds $n = (2.00\times10^7\unit{Pa})(0.012\unit{m^3})/(8.314\cdot288.15\unit{J/mol}) \approx 100\unit{mol}$ of gas, which at $1\unit{bar}$ and the same temperature would fill $12\unit{L}\cdot200 = 2400\unit{L}$ by Boyle's law. At such pressures air is no longer quite ideal (see below), so the true figure differs by a few per cent; the ideal law is the first estimate.

## Microscopic meaning and limits

[Kinetic theory](../kinetic-theory-of-gases/molecular-model-of-an-ideal-gas.md) derives the law from point molecules that collide elastically with the walls and do not otherwise interact. Computing the momentum they deliver to the walls gives $pV = \tfrac13 Nm\langle v^2\rangle$ ([pressure from molecular motion](../kinetic-theory-of-gases/pressure-from-molecular-motion.md)); comparing with $pV = Nk_\text{B}T$ shows that the mean translational kinetic energy of a molecule is $\tfrac32 k_\text{B}T$ ([temperature and molecular kinetic energy](../kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy.md)). This is why the law does not care what the gas is made of: only the number of molecules counts, not their mass or shape.

The two assumptions, negligible molecular volume and no forces between molecules, fail when the gas is dense or cold. Molecular size raises the pressure above the ideal value and attractions lower it. The deviation is measured by the [compressibility factor](../thermodynamic-phase-transitions/real-gases.md) $Z = pV/(nRT)$, equal to $1$ for an ideal gas: for air at $300\unit{K}$ and $1\unit{bar}$, $Z \approx 0.9999$, so the law is excellent at room conditions. Near condensation, or at hundreds of bar, corrections are needed, through the [virial expansion](../thermodynamic-phase-transitions/virial-equation-of-state.md) or a model such as the [van der Waals equation](../thermodynamic-phase-transitions/van-der-waals-equation.md). Every real gas approaches the ideal law as $p \to 0$, which is the limiting case that defines it.

## Common mistakes

- **Temperatures in Celsius.** $T$ must be absolute, in kelvins; ratios of Celsius temperatures are meaningless.
- **Gauge instead of absolute pressure.** Tyre and cylinder gauges read the excess over the atmosphere; add about $1\unit{bar}$ before using the law.
- **Mixed units.** With $R = 8.314\unit{J/(mol\,K)}$, pressure must be in pascals and volume in cubic metres; $1\unit{L} = 10^{-3}\unit{m^3}$. Litres with atmospheres need $R \approx 0.08206\unit{L\,atm/(mol\,K)}$.
- **Mixing $n$ with $R$ and $N$ with $k_\text{B}$.** Moles go with $R$, molecule numbers with $k_\text{B}$.
- **Applying it to liquids or to vapour about to condense**, where molecules are close together and attractions dominate.
- **Taking $V$ to be the molecules' own volume.** $V$ is the volume available to the gas, the container's volume.

## Where it is used

The ideal gas law is the working equation of state for most of thermodynamics. It gives the work in [isothermal](../first-law/isothermal-process.md) and other [ideal-gas processes](../first-law/ideal-gas-processes.md), enters the [specific heats of gases](../first-law/specific-heats-of-gases.md) through $C_p - C_V = R$, and underlies engine cycles. It is the starting point of the [kinetic theory of gases](../kinetic-theory-of-gases/pressure-from-molecular-motion.md) and the reference against which [real gases](../thermodynamic-phase-transitions/real-gases.md) are measured.
