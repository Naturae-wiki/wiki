---
id: experimental-methods/modern-physics-laboratory/franck-hertz-experiment
title: Franck-Hertz experiment
summary: Electron collisions with atoms demonstrating quantized atomic energy levels.
prerequisites: []
tags: [modern-physics-laboratory, atomic-energy-levels, inelastic-collisions, mercury, quantization]
aliases: [esperimento di Franck-Hertz, esperienza di Franck e Hertz]
references:
  - title: Franck–Hertz experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Franck%E2%80%93Hertz_experiment
    license: CC-BY-SA-4.0
    note: Checked the 1914 papers, the tube at 115 °C and 100 Pa, the dips every 4.9 V, the 254 nm light, the neon values, Bohr's reading and the growth of the spacing (Rapior et al. 2006).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Atoms emit light of sharp colours, which suggests that their energy can take only certain values. But light might have been a special case. Is an atom equally choosy when it is struck by a particle? In 1914 James Franck and Gustav Hertz answered the question by firing slow electrons through mercury vapour and asking how much energy each electron had left. Below a certain energy the electrons bounced off the atoms and lost practically nothing. When they reached $4.9\unit{eV}$, they could suddenly lose all of it at one blow. Smaller amounts were, as far as the experiment could tell, refused.

The picture to keep in mind is a staircase whose first step is $4.9\unit{eV}$ high. An electron that brings less cannot lift the atom onto the step, so it keeps what it has. (Mercury in fact has a group of close levels here, the lowest at $4.67\unit{eV}$ and the next at $4.89\unit{eV}$. We treat them as one step until the section on the spacing.)

## The tube and the measurement

A glass tube contains a drop of mercury and is heated, in the original experiment to about $115\unit{^\circ C}$, which gives a vapour pressure near $100\unit{Pa}$. Inside are three electrodes.

- A hot **cathode** releases electrons with little kinetic energy.
- A wire-mesh **grid** is at a voltage $V$ above the cathode and accelerates them.
- A **collector** behind the grid is slightly negative with respect to it, by a retarding voltage $V_\text{r}$ of the order of $1\unit{V}$.

Between cathode and grid the electrons pick up energy and collide with many atoms. Only those that pass the grid with more than $eV_\text{r}$ of kinetic energy (counting the motion towards the collector) can climb the last step and be counted. One slowly raises $V$ and records the collector current $I$.

The energy unit suits the experiment: $1\unit{eV} = 1.602\times10^{-19}\unit{J}$ is the energy an electron gains when it crosses $1\unit{V}$.

![Left: electrodes, and the kinetic energy of one electron along the tube at 12 V. The energy rises, drops by 4.9 eV at each of two excitations, and the remaining 2.2 eV are enough to pass the retarding step. Right: collector current computed with a simple model without contact potential. It falls each time the voltage passes a multiple of 4.9 V, marked by the dashed lines](../../../figures/experimental-methods/modern-physics-laboratory/franck-hertz-curve.svg)

## Reading the curve

The current first grows with $V$, since more electrons are drawn from the cathode and pass the retarding step. When $V$ reaches $4.9\unit{V}$, electrons arrive at the grid with just enough energy to excite an atom. Those that do so are left with almost nothing, cannot reach the collector, and the current drops steeply.

As $V$ is raised further, the place where electrons reach $4.9\unit{eV}$ moves from the grid towards the cathode. After the collision they are accelerated again over the rest of the way, and the current recovers. At $V = 9.8\unit{V}$ they reach $4.9\unit{eV}$ a second time, right at the grid, and the current drops again. In general a drop appears when

$$
eV = nE_1,\qquad n = 1, 2, 3, \dots
$$

where $E_1$ is the excitation energy. The spacing of the maxima is therefore

$$
\Delta V = \frac{E_1}{e},
$$

and it measures $E_1$ directly in electronvolts. In a real tube the current usually does not fall quite to zero and the drops are not vertical, because the electrons start with a spread of thermal energies and do not all collide at the same place.

## Why elastic collisions cost almost nothing

The argument needs electrons to keep their energy through many ordinary bounces. Consider a head-on [elastic collision](../../mechanics/newtonian-dynamics/elastic-collisions.md) of an electron of mass $m$ and speed $v$ with an atom of mass $M$ at rest. Conservation of momentum and energy gives the atom the speed $u = 2mv/(m+M)$. The fraction of the electron's energy that is handed over is

$$
\frac{\tfrac12Mu^2}{\tfrac12mv^2} = \frac{4mM}{(m+M)^2}\approx\frac{4m}{M}.
$$

This is the largest possible loss. If all directions of rebound are equally likely, the average is half of it, $2m/M$. For mercury $M/m = 3.66\times10^5$, so the average loss is $5.5\times10^{-6}$ of the energy. A thousand elastic collisions take away about half a percent.

**How much energy can go into the atom?** In an [inelastic collision](../../mechanics/newtonian-dynamics/inelastic-collisions.md) momentum is still conserved, so some kinetic energy must remain. The most is converted when electron and atom move on together with speed $w = mv/(m+M)$:

$$
\tfrac12mv^2-\tfrac12(m+M)w^2 = \tfrac12mv^2\left(1-\frac{m}{m+M}\right) = \tfrac12mv^2\,\frac{M}{m+M}.
$$

For an electron on mercury this is all but three parts in a million of its energy. Hence the threshold for excitation is, for all practical purposes, $\tfrac12mv^2 = E_1$. Slow, light electrons are ideal probes: they can deliver everything or nothing.

## The check with light

An excited atom returns to its ground state. If the energy leaves as a single photon, its wavelength follows from $E_1 = hc/\lambda$:

$$
\lambda = \frac{hc}{E_1} = \frac{1239.8\unit{eV\,nm}}{4.9\unit{eV}} = 253\unit{nm}.
$$

Mercury has a strong ultraviolet line at $254\unit{nm}$, and Franck and Hertz detected this light from their tube, in their second paper of 1914. The same quantity of energy goes in by collision and comes out as light. Collisions and spectra measure the same staircase. They had at first taken $4.9\unit{V}$ for the voltage that ionizes mercury; Niels Bohr argued in 1915 that it marks the excitation of an atom that keeps all its electrons, as in his model of 1913.

## Worked example: five maxima

A student finds maxima at $7.0$, $11.9$, $16.9$, $21.7$ and $26.7\unit{V}$ (illustrative data), each read to $\pm0.1\unit{V}$.

**Spacing.** A straight line $V_n = A+n\,\Delta V$ fitted by *least squares* gives $\Delta V = 4.92\pm0.03\unit{V}$ and $A = 2.1\pm0.1\unit{V}$. So $E_1 = 4.92\pm0.03\unit{eV}$, corresponding to $\lambda = 252\pm2\unit{nm}$, in agreement with the ultraviolet line.

**The offset.** The first maximum is at $7.0\unit{V}$ and not at $4.9\unit{V}$. Cathode and grid are made of different metals, and this creates a **contact potential difference** between their surfaces, which adds to or subtracts from the voltmeter reading. It shifts all the maxima by the same amount, here about $2\unit{V}$, and drops out of the spacing. Quoting the position of the first maximum as the excitation energy would be wrong by more than $40\,\%$.

**Electron speed.** At $4.9\unit{eV}$, $v = \sqrt{2E_1/m} = 1.3\times10^6\unit{m/s}$, far below the speed of light, so the classical formulas are safe.

## Why the spacing grows slightly

An electron that reaches $E_1$ does not collide at that very point. It travels on average a further distance $\ell$, comparable to its mean free path, and gains extra energy on the way. If the cathode-grid distance is $L$ and the field is uniform, the extra energy is $eV\ell/L$, and each cycle costs $E_1+eV\ell/L$. For $n$ cycles to fit,

$$
eV_n = n\left(E_1+eV_n\frac{\ell}{L}\right)\quad\Rightarrow\quad eV_n = \frac{nE_1}{1-n\ell/L}\approx nE_1\left(1+n\frac{\ell}{L}\right)\quad\text{for } n\ell\ll L.
$$

The spacing between neighbours $n-1$ and $n$ is then

$$
e(V_n-V_{n-1})\approx E_1\left[1+(2n-1)\frac{\ell}{L}\right].
$$

With $\ell/L = 0.01$ it grows from $4.95$ to $5.34\unit{V}$ over the first five. Careful measurements do show a spacing that increases with voltage and depends on temperature. The simple average then overestimates $E_1$, and one should extrapolate the spacing to $n = \tfrac12$, where the correction vanishes.

The difference matters. Rapior, Sengstock and Baev did this in 2006 and found $4.65\pm0.03\unit{eV}$, although the average of their spacings was $4.89\unit{eV}$. They concluded that the electrons mainly excite the *lowest* level, at $4.67\unit{eV}$. The ultraviolet line comes from the neighbouring level at $4.89\unit{eV}$, since an isolated atom hardly radiates from the lowest one. So the close match between the average spacing and the photon energy is partly a coincidence. The evidence for discrete levels does not depend on it.

## Checks

- **Dimensions.** $E_1/e$ is energy per charge, a voltage. The fractions $4m/M$ and $\ell/L$ are pure numbers.
- **Dense vapour.** As $\ell/L\to0$ the maxima become equally spaced.
- **No vapour.** Without collisions the current rises steadily with no dips. The same happens in a cold tube, where the vapour pressure is too low.
- **Equal masses.** For $m = M$ an elastic collision can hand over all the energy, and only half is available for excitation. Heavy projectiles would have ruined the experiment.

## Common mistakes and limits

- **"The electrons ionize the atoms."** At $4.9\unit{eV}$ the atom is excited and stays neutral. Ionizing mercury takes roughly twice that energy.
- **"The $9.8\unit{V}$ dip is a second level."** It is the same level excited twice by the same electron at two places. A tube of this kind mostly sees the lowest easily excited level, because few electrons survive to higher energies.
- **"Dips occur because electrons are absorbed."** They remain in the tube, too slow to reach the collector, and return through the grid circuit.
- **Heating too little, or raising $V$ too far.** At low vapour density and high voltage the gas ionizes and a discharge starts, which hides the structure and can damage the tube.

Many teaching laboratories use neon at room temperature. The dips are spaced by about $18.7\unit{V}$, and orange glowing layers show where the atoms are being excited; as the voltage rises, new layers appear at the grid and move towards the cathode. Several closely spaced neon levels contribute, so the interpretation is less clean than for mercury.

## Connections

The experiment uses the mechanics of [elastic](../../mechanics/newtonian-dynamics/elastic-collisions.md) and [inelastic collisions](../../mechanics/newtonian-dynamics/inelastic-collisions.md) to show something that mechanics cannot explain. The relation between energy steps and light is tested further in *spectroscopy experiments* and, from the side of light, in the *photoelectric effect experiment*. The levels themselves are the subject of the *Bohr model* and of quantum mechanics.
