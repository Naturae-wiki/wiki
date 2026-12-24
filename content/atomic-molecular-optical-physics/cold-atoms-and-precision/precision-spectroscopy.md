---
id: atomic-molecular-optical-physics/cold-atoms-and-precision/precision-spectroscopy
title: Precision spectroscopy
summary: High-resolution spectroscopy techniques used to test fundamental physics and measure constants.
prerequisites: [atomic-molecular-optical-physics/radiation-matter-interaction/spectral-linewidths]
tags: [precision-spectroscopy, doppler-free, two-photon-spectroscopy, frequency-comb, proton-radius]
aliases: [spettroscopia di precisione, spettroscopia ad alta risoluzione]
references:
  - title: Sub-part-per-trillion test of the Standard Model with atomic hydrogen
    author: L. Maisenbacher et al.
    url: https://arxiv.org/abs/2602.14980
    license: CC-BY-4.0
    note: Source of the 2S-6P frequency, the proton radius 0.8406(15) fm, the 2014 and muonic values, the 122 ms lifetime and the energy formula.
  - title: Saturated absorption spectroscopy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Saturated_absorption_spectroscopy
    license: CC-BY-SA-4.0
    note: Checked the pump and probe arrangement, the selection of atoms by velocity, the dip approaching the natural width and crossover resonances.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The frequency of one line of hydrogen is known to about fifteen digits. **Precision spectroscopy** is the set of methods that make this possible, and the use of the results. It asks two kinds of question: what are the values of the constants of nature, and does the theory that connects them to the lines still hold in the last digit?

## The idea in words

To place the centre of a line accurately, three things are needed.

First, the line must be *narrow*. In a gas the Doppler effect smears it, so one arranges that the motion of the atoms does not matter. Second, its centre must be found to a small *fraction of its width*, which needs a strong signal and a well understood shape. Third, the frequency must be *counted*, not deduced from a wavelength, because frequency is the quantity that we can measure most accurately.

The result is then compared with theory. One measured line cannot test anything if the theory contains constants that are themselves unknown. The first lines fix the constants. Each further line is a test.

## Precise statement

A line of width $\Delta\nu$ (full width at half maximum) recorded with signal-to-noise ratio $S$ gives its centre $\nu_0$ with a statistical uncertainty of order

$$
\delta\nu\sim\frac{\Delta\nu}{S},\qquad \frac{\delta\nu}{\nu_0}\sim\frac{1}{QS},\qquad Q=\frac{\nu_0}{\Delta\nu}.
$$

The number $Q$ is the quality factor from the page on [spectral linewidths](../radiation-matter-interaction/spectral-linewidths.md). The smallest possible $\Delta\nu$ is the natural width $\Gamma/2\pi$, with $\Gamma$ the decay rate in $\mathrm{s^{-1}}$.

An atom that moves with velocity $v$ towards a light source sees, by the [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md), the frequency

$$
\nu'=\nu\left(1+\frac vc\right)
$$

to first order in $v/c$, with $\nu$ the frequency in the laboratory. Relativity adds a much smaller effect of second order: moving clocks run slow. Even if the linear term is removed, a moving atom is resonant at a laboratory frequency shifted by $-\nu_0v^2/2c^2$.

## Removing the Doppler effect

**Saturated absorption.** Send a strong *pump* beam and a weak *probe* beam from the same laser through a gas in opposite directions. If the laser is detuned by $\delta=\nu-\nu_0$, the pump is resonant with atoms of velocity $v=-c\delta/\nu_0$, counted as positive towards the source of the pump, and the probe with atoms of velocity $+c\delta/\nu_0$. These are different atoms, and the probe is absorbed as if the pump were not there. Only for $\delta=0$, within about a natural width, do both beams address the same atoms, those with $v\approx0$. The pump has already lifted many of them out of the lower level. The probe is absorbed less, and a narrow dip appears at the centre of the broad line. For a weak pump its width is the natural width $\Gamma/2\pi$. The broad Doppler profile is still there, but it no longer hides the centre.

**Two-photon absorption.** An atom can absorb two photons together if their energies add up to the interval, $2\nu\approx\nu_0$. Take one photon from each of two opposite beams. For an atom moving with velocity $v$,

$$
\nu\left(1+\frac vc\right)+\nu\left(1-\frac vc\right)=2\nu .
$$

The linear shifts cancel for *every* velocity, so all atoms contribute to the narrow line. The method also reaches levels that a single photon cannot, such as $1S\to2S$ in hydrogen, where the [dipole selection rules](../radiation-matter-interaction/electric-dipole-transitions.md) forbid the direct transition. For the same reason the $2S$ level lives long, $0.122\unit{s}$, and the line is very narrow.

![Left: absorption of a probe beam in a gas whose Doppler width is 20 natural widths, alone, dashed, and with an opposite pump beam, solid, which cuts a narrow dip at the centre. Right: change of the Rydberg constant that keeps each hydrogen line at its measured place, against the proton radius; the 1S–2S line, solid, and the 2S–6P line, dashed with its error band, cross at 0.8406 fm](../../../figures/atomic-molecular-optical-physics/cold-atoms-and-precision/lamb-dip-and-proton-radius.svg)

## Counting the cycles of light

Visible light oscillates about $5\times10^{14}$ times per second, too fast for electronics. A **frequency comb** bridges the gap. It comes from a laser that emits a regular train of short pulses, $f_\text{r}$ per second. Let the phase of the wave under the pulse envelope advance by $\varphi$ from one pulse to the next. The $m$-th pulse contributes to the frequency $\nu$ with the phase $m(2\pi\nu/f_\text{r}-\varphi)$. All pulses add up only if the bracket is a multiple of $2\pi$, that is at

$$
\nu_n=n f_\text{r}+f_0,\qquad f_0=\frac{\varphi}{2\pi}f_\text{r},
$$

with $n$ an integer. The spectrum is a ruler with equally spaced teeth. Both $f_\text{r}$ and $f_0$ are radio frequencies. The first is counted directly. The second is found, if the comb spans a factor of two in frequency, by doubling tooth $n$ and comparing it with tooth $2n$:

$$
2\nu_n-\nu_{2n}=2(nf_\text{r}+f_0)-(2nf_\text{r}+f_0)=f_0 .
$$

An unknown laser is compared with the nearest tooth, and its frequency follows in terms of the clock that times $f_\text{r}$. For the $243\unit{nm}$ light that excites $1S\to2S$ and $f_\text{r}=250\unit{MHz}$, the tooth number would be about $4.9$ million.

## Worked example: hydrogen and the size of the proton

**The narrow line.** The $1S$–$2S$ interval was measured in Garching in 2011:

$$
\nu_{1S2S}=2\,466\,061\,413\,187\,035(10)\unit{Hz},
$$

a relative uncertainty of $4.2\times10^{-15}$. The natural width is $1/(2\pi\times0.122\unit{s})=1.3\unit{Hz}$. At the $5.8\unit{K}$ of the atomic beam the linear Doppler effect would spread a one-photon line of this frequency over $4.2\unit{GHz}$. The second-order shift does not cancel. For the mean thermal speed of $349\unit{m/s}$ it is $-1.7\unit{kHz}$, $170$ times the final uncertainty, so slow atoms are selected and the rest is corrected.

**Two unknowns.** In leading order the levels are $-chR_\infty/n^2$, with $R_\infty$ the Rydberg constant, $h$ Planck's constant, and a reduced-mass factor. Relativity and quantum electrodynamics (QED) add calculated corrections. The finite proton raises $S$ levels, because there the electron can be inside it:

$$
\Delta E_{nS}=\frac{K}{n^3},\qquad \frac Kh=\frac{2}{3}\,\frac{\alpha^4m_\text{r}^3c^4}{h\hbar^2}\,r_p^2=1.105\unit{MHz}\ \text{ for } r_p=0.8406\unit{fm},
$$

where $\alpha$ is the fine-structure constant, $m_\text{r}$ the reduced mass and $r_p$ the root-mean-square charge radius of the [proton](../../nuclear-physics/nuclear-properties/nuclear-size.md). A larger proton lowers $\nu_{1S2S}$ by $\tfrac78K/h$ and any line from $2S$ to a $P$ level by $\tfrac18K/h$. One line cannot separate $R_\infty$ from $r_p$. Two can.

**The second line.** In 2026 the same laboratory published

$$
\nu_{2S6P}=730\,690\,248\,610.79(48)\unit{kHz}.
$$

Keep $\nu_{1S2S}$ at its measured value. If $K/h$ changes by $\delta$, $R_\infty$ must change by the fraction $\tfrac78\delta/\nu_{1S2S}$, and the predicted $\nu_{2S6P}$ changes by

$$
\tfrac78\,\delta\,\frac{\nu_{2S6P}}{\nu_{1S2S}}-\tfrac18\,\delta=(0.2593-0.1250)\,\delta=0.134\,\delta .
$$

An uncertainty of $0.48\unit{kHz}$ thus corresponds to $\delta=3.6\unit{kHz}$. Since $\delta/(K/h)=2\,\delta r_p/r_p$, the radius is uncertain by $0.0014\unit{fm}$. The published result is $r_p=0.8406(15)\unit{fm}$, with a small part of the error from theory.

**A puzzle settled.** The value recommended in 2014, $0.8751(61)\unit{fm}$, would put the line $12.4\unit{kHz}$ higher. The new result disagrees with it by $5.5$ standard deviations. It agrees with $0.84060(39)\unit{fm}$ from **muonic hydrogen**, in which a muon replaces the electron. The muon is about $207$ times heavier, and the size effect grows as $m_\text{r}^3$, by a factor of $6.4\times10^6$.

**A test.** With the muonic radius as input, QED predicts $\nu_{2S6P}$ with an uncertainty of $0.23\unit{kHz}$, and the prediction agrees with the measurement. This tests the theory to $0.7$ parts in $10^{12}$.

## Other questions asked of atoms

- **Antimatter.** The ALPHA experiment at CERN found the $1S$–$2S$ frequency of antihydrogen equal to that of hydrogen within about $2$ parts in $10^{12}$ (published in 2018), as CPT symmetry requires.
- **New sources of CP violation.** A permanent electric dipole moment of the electron would shift the levels of a molecule by an amount that changes sign when the electric field acting on the electron is reversed. A 2022 experiment with trapped molecular ions was sensitive to shifts of $10^{-19}\unit{eV}$ and saw none.
- **Changing constants.** Two transitions that depend differently on $\alpha$ are compared for years. A drift of their ratio would reveal a drift of $\alpha$.

## Checks

**Dimensions.** $\alpha^4m_\text{r}^3c^4r_p^2/\hbar^2$ is $(m_\text{r}c^2)\,(m_\text{r}cr_p/\hbar)^2$ times a number, an energy.

**Limits.** For $r_p\to0$, $K\to0$. If two lines had the same ratio of size shift to frequency, the lines in the right panel would be parallel and would fix nothing.

**Line centre.** The $6P$ level gives a natural width of $3.9\unit{MHz}$. An uncertainty of $0.48\unit{kHz}$ is one part in $8000$ of it, so any small asymmetry of the line must be understood.

## Common mistakes

- **Equating resolution with accuracy.** A line can be narrow and shifted by fields, collisions or the light itself.
- **Believing that two-photon spectroscopy removes all motional shifts.** The second-order shift remains.
- **Expecting saturated absorption to show each line once.** Two transitions that share a level give an extra *crossover* signal halfway between them.
- **Treating a constant from one line as a test of theory.** It is an input until a second measurement checks it.

## Limits and connections

The uncertainty $\Delta\nu/S$ is only statistical. In the best experiments the systematic shifts decide. The method needs a calculable atom for tests of theory, which is why hydrogen is preferred, while more complex atoms make better clocks.

The page builds on [spectral linewidths](../radiation-matter-interaction/spectral-linewidths.md). *Doppler and collisional broadening* describes the enemy, the [Lamb shift](../one-electron-atoms/lamb-shift.md) the QED corrections that are tested, and the [hyperfine structure](../one-electron-atoms/hyperfine-structure.md) another precisely known interval. *Atomic clocks* turn the same techniques into time.
