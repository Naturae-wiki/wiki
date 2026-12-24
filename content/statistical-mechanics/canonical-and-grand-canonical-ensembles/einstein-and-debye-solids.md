---
id: statistical-mechanics/canonical-and-grand-canonical-ensembles/einstein-and-debye-solids
title: Einstein and Debye models of solids
summary: Models of the heat capacity of crystals as independent oscillators or as a spectrum of lattice waves.
prerequisites:
- statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function
tags: [statistical-mechanics, heat-capacity, debye-model, einstein-model, lattice-vibrations]
aliases: [modello di Einstein, modello di Debye, calore specifico dei solidi]
references:
  - title: Debye model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Debye_model
    license: CC-BY-SA-4.0
    note: Checked the 1912 date, the average over polarizations, both temperature limits, the Debye temperature 343 K of copper and the stated limitations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Near room temperature many solid elements have nearly the same heat capacity per mole, about $25\unit{J/(mol\,K)}$. This is the Dulong–Petit law, and classical physics explains it. But diamond falls far below the value, and every solid does so when it is cooled. The Einstein and Debye models explain the fall with one idea, that vibrations have discrete energy levels. They differ in how they describe the vibrations, and the comparison shows why the low-frequency ones matter most in the cold.

## The idea in words

The atoms of a crystal are held near fixed positions by their neighbours. Each can vibrate in three directions, so a crystal of $N$ atoms stores its heat in $3N$ vibrations. A quantum vibration of angular frequency $\omega$ can take up energy only in steps of $\hbar\omega$, where $\hbar$ is the reduced Planck constant. If the thermal energy $k_\text{B}T$, with $k_\text{B}$ the Boltzmann constant and $T$ the absolute temperature, is much larger than the step, the steps are not noticed and the classical result holds. If it is much smaller, the vibration is almost always in its lowest state and absorbs almost no heat: it is frozen.

**Einstein's model** (1907) gives all $3N$ vibrations the same frequency, as if each atom moved alone in a rigid cage. All of them freeze together.

**Debye's model** (1912) recognizes that neighbouring atoms move together. The vibrations are sound waves, with frequencies from nearly zero up to a maximum set by the spacing between atoms. However cold the crystal is, some long waves have steps smaller than $k_\text{B}T$ and are still active. The heat capacity falls gradually, as a power of $T$.

## Precise statement

Let $C$ be the heat capacity at constant volume of a crystal of $N$ atoms. The **Einstein temperature** is $\theta_\text{E} = \hbar\omega_\text{E}/k_\text{B}$, with $\omega_\text{E}$ the common frequency. Then

$$
C_\text{E} = 3Nk_\text{B}\left(\frac{\theta_\text{E}}{T}\right)^2\frac{e^{\theta_\text{E}/T}}{(e^{\theta_\text{E}/T}-1)^2}
$$

The **Debye temperature** is $\theta_\text{D} = \hbar\omega_\text{D}/k_\text{B}$, with $\omega_\text{D}$ the highest frequency. Then

$$
C_\text{D} = 9Nk_\text{B}\left(\frac{T}{\theta_\text{D}}\right)^3\int_0^{\theta_\text{D}/T}\frac{x^4e^x}{(e^x-1)^2}\,\dd x
$$

Here $x = \hbar\omega/k_\text{B}T$ is a pure number. The maximum frequency is tied to the number density of atoms $n = N/V$, with $V$ the volume, and to an average speed of sound $v_\text{D}$:

$$
\omega_\text{D} = v_\text{D}(6\pi^2n)^{1/3},\qquad \frac{3}{v_\text{D}^3} = \frac{1}{v_\text{L}^3}+\frac{2}{v_\text{T}^3}
$$

where $v_\text{L}$ and $v_\text{T}$ are the speeds of longitudinal and transverse sound, in $\mathrm{m/s}$. For $T\ll\theta_\text{D}$ the model gives the **Debye $T^3$ law**

$$
C_\text{D}\simeq\frac{12\pi^4}{5}Nk_\text{B}\left(\frac{T}{\theta_\text{D}}\right)^3
$$

## Derivation

**Step 1: one oscillator.** A [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) has energies $\hbar\omega(r+\tfrac12)$, with $r = 0,1,2,\dots$ With $\beta = 1/k_\text{B}T$, its [partition function](partition-function.md) is a geometric series:

$$
Z_\omega = e^{-\beta\hbar\omega/2}\sum_{r=0}^{\infty}e^{-r\beta\hbar\omega} = \frac{e^{-\beta\hbar\omega/2}}{1-e^{-\beta\hbar\omega}}
$$

The mean energy is $U_\omega = -\partial\ln Z_\omega/\partial\beta = \tfrac12\hbar\omega+\hbar\omega/(e^{\beta\hbar\omega}-1)$. Differentiating with respect to $T$ gives the heat capacity $c(\omega) = k_\text{B}\,x^2e^x/(e^x-1)^2$.

**Step 2: Einstein.** Multiply $c(\omega_\text{E})$ by the number of oscillators, $3N$.

**Step 3: counting waves.** For Debye we need the number of vibrations at each frequency. In a cube of side $L$ with periodic boundary conditions, each component of the wave vector $\vec k$ is a multiple of $2\pi/L$, so one allowed $\vec k$ occupies the volume $8\pi^3/V$. The number with magnitude below $k$ is $\tfrac43\pi k^3V/8\pi^3 = Vk^3/6\pi^2$. For sound of speed $v$, $k = \omega/v$, and differentiation gives $V\omega^2/(2\pi^2v^3)$ waves per unit frequency. Adding one longitudinal and two transverse polarizations,

$$
g(\omega) = \frac{V\omega^2}{2\pi^2}\left(\frac{1}{v_\text{L}^3}+\frac{2}{v_\text{T}^3}\right) = \frac{3V\omega^2}{2\pi^2v_\text{D}^3}
$$

**Step 4: the cut-off.** A crystal has $3N$ vibrations and no more. Debye ended the spectrum where the count is reached: $\int_0^{\omega_\text{D}}g\,\dd\omega = V\omega_\text{D}^3/(2\pi^2v_\text{D}^3) = 3N$. This gives $\omega_\text{D}$ as stated, and lets us write $g(\omega) = 9N\omega^2/\omega_\text{D}^3$.

**Step 5: the sum.** Integrating $c(\omega)g(\omega)$ from $0$ to $\omega_\text{D}$, with $\omega = xk_\text{B}T/\hbar$, gives $C_\text{D}$.

**Step 6: low temperature.** The upper limit $\theta_\text{D}/T$ can be replaced by infinity. Since $e^x/(e^x-1)^2 = -\frac{\dd}{\dd x}\frac1{e^x-1}$, integration by parts gives $4\int_0^\infty x^3/(e^x-1)\,\dd x$. Expanding $1/(e^x-1) = \sum_{j\ge1}e^{-jx}$, each term integrates to $6/j^4$, and $\sum_j1/j^4 = \pi^4/90$. The result is $4\pi^4/15$, and multiplying by $9$ gives $12\pi^4/5\approx234$.

![Heat capacity divided by 3Nk, with k the Boltzmann constant, against T/θ of the Debye model. Left, linear scales: the Debye curve (solid) and the Einstein curve (dashed), with its temperature chosen to agree when hot, almost coincide above T = 0.4 θ. Right, logarithmic scales: when cold the Debye curve follows the T cubed law (dotted), while the Einstein curve drops far below](../../../figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/einstein-debye-heat-capacity.svg)

## Worked example: copper and diamond

**Debye temperature of copper from sound.** Copper has $n = 8.49\times10^{28}\unit{m^{-3}}$. Taking $v_\text{L} = 4760\unit{m/s}$ and $v_\text{T} = 2325\unit{m/s}$, the average is $v_\text{D} = 2612\unit{m/s}$. The slower transverse waves dominate it. Then $(6\pi^2n)^{1/3} = 1.713\times10^{10}\unit{m^{-1}}$, $\omega_\text{D} = 4.47\times10^{13}\unit{rad/s}$ and $\theta_\text{D} = 342\unit K$. The tabulated value is $343\unit K$. Sound speeds thus predict a thermal property. The agreement is closer than the model deserves, since sound speeds and $\theta_\text{D}$ both vary somewhat with temperature.

**Heat capacity of copper.** With $\theta_\text{D} = 343\unit K$:

| $T$ | $C_\text{D}$ per mole | $T^3$ law |
|---|---|---|
| $300\unit K$ | $23.4\unit{J/(mol\,K)}$ | not valid |
| $100\unit K$ | $14.8\unit{J/(mol\,K)}$ | not valid |
| $20\unit K$ | $0.385\unit{J/(mol\,K)}$ | $0.385\unit{J/(mol\,K)}$ |
| $5\unit K$ | $0.00602\unit{J/(mol\,K)}$ | $0.00602\unit{J/(mol\,K)}$ |

At $20\unit K$ an Einstein model matched at high temperature gives only $0.0075\unit{J/(mol\,K)}$, about fifty times too little.

**Diamond.** Its atoms are light and its bonds stiff, so its frequencies are high. With $\theta_\text{E} = 1320\unit K$, Einstein's formula at $298\unit K$ gives $5.98\unit{J/(mol\,K)}$, a quarter of the classical value. At room temperature diamond is already a cold solid.

## Checks

**High temperature.** For small $x$, $x^2e^x/(e^x-1)^2 = 1-x^2/12+\dots$ Both models tend to $3Nk_\text{B}$, or $3R = 24.9\unit{J/(mol\,K)}$ per mole, with $R$ the gas constant. The first corrections are $-\tfrac1{12}(\theta_\text{E}/T)^2$ and, after averaging $\omega^2$ over $g(\omega)$, $-\tfrac1{20}(\theta_\text{D}/T)^2$. They agree if $\theta_\text{E} = \sqrt{3/5}\,\theta_\text{D} = 0.775\,\theta_\text{D}$, the choice made in the figure.

**Zero-point energy.** The terms $\tfrac12\hbar\omega$ do not depend on $T$ and drop out of $C$, but they are not small. Summed over the Debye spectrum they give $\tfrac98Nk_\text{B}\theta_\text{D}$, which for copper is $3.2\unit{kJ/mol}$, present even at $T = 0$.

**Low temperature.** Einstein's result tends to $3Nk_\text{B}(\theta_\text{E}/T)^2e^{-\theta_\text{E}/T}$, an exponential fall that is not observed. The $T^3$ law can be read off by counting: active waves have $\omega\lesssim k_\text{B}T/\hbar$, their number is proportional to $T^3$, and each contributes about $k_\text{B}$. The full Debye integral is within $1\%$ of the law for $T<\theta_\text{D}/12$.

**Dimensions.** $v_\text{D}n^{1/3}$ is $\mathrm{(m/s)\,m^{-1}} = \mathrm{s^{-1}}$. The shortest Debye wavelength, $2\pi/(6\pi^2n)^{1/3} = 0.37\unit{nm}$ in copper, is comparable with the atomic spacing, as it should be.

## Common mistakes and limits

- **Taking the Debye spectrum as the real one.** Real crystals have a spectrum with several peaks, because the wave speed changes at short wavelength. The model is reliable at both ends and approximate between them. Fitting data at each temperature gives a $\theta_\text{D}$ that drifts.
- **Forgetting the electrons.** In a metal the conduction electrons add a term proportional to $T$. In copper it exceeds the $T^3$ term below about $4\unit K$.
- **Thinking of $\theta_\text{D}$ as a phase transition.** Nothing sudden happens there; it marks a gradual crossover.
- **Comparing $C_V$ with $C_p$ directly.** Experiments work at constant pressure. The difference is small but grows with temperature.
- **Dividing by $N!$.** The oscillators are attached to sites or to waves and are distinguishable.
- **Neglecting anharmonicity.** With perfectly harmonic forces a crystal would not expand on heating. Near melting the deviations also affect $C$.

## Connections

The page applies the [partition function](partition-function.md) of an oscillator. The classical value is the [equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md) result, and the vanishing of $C$ when $T\to0$ is required by the [third law](../../thermodynamics/thermodynamic-potentials/third-law.md). Counting independent vibrations relies on [normal modes](../../mechanics/oscillations/normal-modes.md). The steps of energy $\hbar\omega$ can be treated as particles, which is the point of view of the *phonon gas*, and the same counting for light gives *blackbody radiation*.
