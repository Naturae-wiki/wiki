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
aliases: [legge dei gas perfetti, equazione di stato dei gas perfetti]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
At low density all gases obey, to a good approximation, a single equation of state, the **ideal gas law**:

$$
pV = nRT = Nk_\text{B}T
$$

where $n$ is the amount of gas in moles, $N = nN_\text{A}$ the number of molecules, $R = 8.314\unit{J/(mol\,K)}$ the gas constant, $k_\text{B} = R/N_\text{A} = 1.381\times10^{-23}\unit{J/K}$ Boltzmann's constant and $T$ the absolute temperature.

## Empirical laws

The law summarizes three older observations, each holding two variables fixed:

- **Boyle's law** (1662): at constant $T$, $pV = \text{const}$;
- **Charles's law**: at constant $p$, $V \propto T$;
- **Gay-Lussac's law**: at constant $V$, $p \propto T$;

together with **Avogadro's principle**: equal volumes of gases at the same $p$ and $T$ contain equal numbers of molecules.

![Isotherms of an ideal gas in the $p$–$V$ plane: hyperbolas $pV = nRT$, higher for higher temperatures.](../../../figures/thermodynamics/temperature-and-heat/ideal-gas-isotherms.svg)

## Molar volume

At standard conditions ($0^\circ\mathrm{C}$, $101.325\unit{kPa}$) one mole of ideal gas occupies $V_m = RT/p \approx 22.4\unit{L}$. At $20^\circ\mathrm{C}$ and the same pressure, about $24.0\unit{L}$.

**Example.** A car tyre holds $25\unit{L}$ of air at gauge pressure $2.2\unit{bar}$ (absolute $3.2\unit{bar}$) at $10^\circ\mathrm{C}$. After a fast drive the air is at $40^\circ\mathrm{C}$. At constant volume, $p_2 = p_1T_2/T_1 = 3.2\cdot313/283 \approx 3.54\unit{bar}$ absolute: the gauge reading rises to about $2.5\unit{bar}$. Temperatures must be in kelvins.

## Other forms

With density $\rho = nM/V$ ($M$ the molar mass):

$$
p = \frac{\rho RT}{M}
$$

For a mixture, each component contributes its **partial pressure** $p_i = n_iRT/V$, and $p = \sum_i p_i$ (Dalton's law).

## Microscopic meaning and limits

[Kinetic theory](../kinetic-theory-of-gases/pressure-from-molecular-motion.md) derives the law from point molecules that collide elastically and do not otherwise interact. It fails when the gas is dense or cold, where the finite size of molecules and their attractions matter: then [real-gas](../thermodynamic-phase-transitions/real-gases.md) equations such as [van der Waals'](../thermodynamic-phase-transitions/van-der-waals-equation.md) are needed. Air at room conditions deviates from it by less than $0.1\,\%$.
