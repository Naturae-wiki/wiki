---
id: medical-physics/medical-physics/magnetic-resonance-imaging
title: Magnetic resonance imaging
summary: Imaging using nuclear magnetic resonance of hydrogen nuclei to produce detailed soft-tissue images.
prerequisites: []
tags: [medical-imaging, nmr, relaxation, fourier-transform, spin]
aliases: [risonanza magnetica, risonanza magnetica nucleare, imaging a risonanza magnetica]
references:
  - title: Magnetic resonance imaging
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magnetic_resonance_imaging
    license: CC-BY-SA-4.0
    note: Checked the field strengths, T1 and T2 weighting by TR and TE, gradient noise, safety points, gadolinium agents and the history (Lauterbur 1973, Nobel Prize 2003).
  - title: Physics of magnetic resonance imaging
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Physics_of_magnetic_resonance_imaging
    license: CC-BY-SA-4.0
    note: Checked 42.58 MHz per tesla for hydrogen, gradient strengths, typical TR and TE, T2*, the spin echo, and k-space with Fourier reconstruction and its field-of-view rules.
  - title: Relaxation (NMR)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Relaxation_(NMR)
    license: CC-BY-SA-4.0
    note: Took the approximate T1 and T2 values of brain tissues and fat at 1.5 T from its table, and the exponential recovery and decay with time constants T1 and T2.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The human body is roughly 60 percent water, and every water molecule carries two hydrogen nuclei, single protons that behave like tiny spinning magnets. Magnetic resonance imaging (MRI) turns those protons into a radio source. A strong magnet lines a small fraction of them up, a pulse of radio waves tips them over, and as they swing back they broadcast a faint radio signal whose strength and fading depend on the chemical surroundings of the water. Magnetic field gradients make the frequency of that signal depend on position, and a Fourier transform turns the recorded signal into a picture. The result shows soft tissue, such as brain, spinal cord, muscle and cartilage, in far more detail than X-rays can, and without any ionizing radiation.

## The idea in words

A proton has spin and a magnetic moment along it. In a magnetic field the moment does not simply line up like a compass needle; like a spinning top in gravity, it *precesses* around the field direction at a rate proportional to the field. Add up the moments in a drop of water and the precessions average out sideways, leaving a small net magnetization $M_0$ along the field.

Now apply a radio-frequency pulse whose frequency matches the precession: this is the *resonance*. The pulse tips the net magnetization away from the field, for instance by $90^\circ$ into the transverse plane. The tipped magnetization keeps precessing, and a rotating magnetization induces an oscillating voltage in a nearby receiver coil. That voltage is the MRI signal. It does not last. The transverse part fades as the protons get out of step with one another, with time constant $T_2$, and the longitudinal part regrows towards $M_0$, with time constant $T_1$. Different tissues have different $T_1$ and $T_2$, and choosing when to apply pulses and when to listen makes one tissue bright and another dark: that is where MRI's contrast comes from.

## Precise statement

**Larmor frequency.** A nucleus with gyromagnetic ratio $\gamma$ in a field $B_0$ precesses at angular frequency

$$
\omega_0 = \gamma B_0,\qquad f_0 = \bar\gamma B_0,\qquad \bar\gamma = \frac{\gamma}{2\pi} = 42.58\unit{MHz/T}\ \text{for}\ {}^1\mathrm{H}.
$$

**Relaxation.** After a $90^\circ$ pulse at $t = 0$, the longitudinal and transverse magnetizations evolve as

$$
M_z(t) = M_0\left(1 - e^{-t/T_1}\right),\qquad M_{xy}(t) = M_0\,e^{-t/T_2},
$$

with $T_2 \le T_1$ in tissue. In practice the free signal decays faster, with a time $T_2^* < T_2$, because small static field differences across the tissue also dephase the protons; a second, $180^\circ$ pulse undoes that static part and forms a *spin echo*.

**Contrast.** For a spin-echo sequence repeated every *repetition time* $T_R$, with the echo recorded at the *echo time* $T_E$, the signal from a tissue with proton density $\rho$ is approximately

$$
S \propto \rho\left(1 - e^{-T_R/T_1}\right)e^{-T_E/T_2}.
$$

Short $T_R$ and short $T_E$ give a $T_1$-weighted image, long $T_R$ and long $T_E$ a $T_2$-weighted one, and long $T_R$ with short $T_E$ a proton-density image.

**Spatial encoding.** A gradient coil adds a field that changes linearly with position, $B = B_0 + G x$, so the local frequency $f(x) = \bar\gamma(B_0 + G x)$ labels position. The recorded signal is a sample of the Fourier transform of the image at spatial frequency $k = \bar\gamma\int G\,\dd t$, in cycles per metre.

## The mechanism, step by step

**1. Precession.** A magnetic moment $\vec\mu = \gamma\vec L$ in a field feels a torque $\vec\mu\times\vec B$, which changes the angular momentum $\vec L$ at right angles to itself. As in the [precession of a top](../../mechanics/rigid-body/precession-and-nutation.md), $\vec L$ sweeps a cone around $\vec B$ at the rate $\omega_0 = \gamma B_0$. In quantum terms a proton has two energy levels in the field, separated by $\Delta E = \hbar\gamma B_0$, and a photon of frequency $f_0$ has exactly that energy.

**2. Polarization.** At body temperature the two levels are almost equally filled. The fractional excess in the lower level is about $\hbar\gamma B_0/(2k_B T)$, which at $1.5\unit{T}$ and $310\unit{K}$ is $4.9\times10^{-6}$, about five protons in a million. Only those few produce a signal; MRI works because a millilitre of water contains about $7\times10^{22}$ protons.

**3. Excitation.** A radio-frequency field $B_1$ rotating at $f_0$ looks static to the precessing protons, so it tilts the magnetization steadily, a textbook case of [resonance](../../mechanics/oscillations/resonance.md). A pulse of the right length and strength gives $90^\circ$; twice that gives $180^\circ$.

**4. Signal and relaxation.** The transverse magnetization rotating at $f_0$ induces an electromotive force in the receiver coil. $T_2$ relaxation is caused by protons exchanging energy and phase with each other through their fluctuating magnetic fields, so their precession drifts out of step. $T_1$ relaxation requires giving energy to the surroundings, the *lattice*, and is slower. Free water, as in cerebrospinal fluid, has long $T_1$ and $T_2$; protons in fat and in large molecules relax fast.

**5. Slice selection.** With a gradient $G_z$ switched on, an RF pulse containing frequencies within a band $\Delta f$ excites only the protons whose Larmor frequency lies in that band, a slab of thickness $\Delta z = \Delta f/(\bar\gamma G_z)$.

**6. Frequency and phase encoding.** During the read-out a gradient $G_x$ makes each column of the slice broadcast at its own frequency, so one Fourier transform of the recorded signal separates the columns. The second direction is encoded by a short gradient $G_y$ applied before each read-out, which twists the phase of each row by an amount proportional to $y$; the sequence is repeated with a different $G_y$ step each time. Each repetition fills one line of *k-space*, and a two-dimensional [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md), computed with the [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md), gives the image. By the [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md) the spacing of the samples in $k$ sets the field of view, $\text{FOV} = 1/\Delta k$, and the largest $k$ reached sets the pixel size.

## Worked example: brain contrast at 1.5 T

**Frequency.** At $B_0 = 1.5\unit{T}$ protons resonate at $42.58\times1.5 = 63.9\unit{MHz}$; at $3\unit{T}$, at $127.7\unit{MHz}$. Both are in the VHF radio band.

**Slice.** With $G_z = 10\unit{mT/m}$ the frequency changes by $42.58\times10^{6}\times0.010 = 426\unit{kHz}$ per metre. A pulse of bandwidth $\Delta f = 1\unit{kHz}$ therefore excites a slice $\Delta z = 1000/(4.26\times10^{5})\unit{m} = 2.3\unit{mm}$ thick.

**Contrast.** Take approximate relaxation times at $1.5\unit{T}$: white matter $T_1 = 780\unit{ms}$, $T_2 = 90\unit{ms}$; grey matter $920$ and $100\unit{ms}$; cerebrospinal fluid (CSF) $4200$ and $2100\unit{ms}$; fat $250$ and $70\unit{ms}$. Ignoring differences in proton density, the signal formula gives:

- $T_1$-weighted, $T_R = 500\unit{ms}$, $T_E = 15\unit{ms}$: fat $0.70$, white matter $0.40$, grey matter $0.36$, CSF $0.11$. Fat is bright, white matter slightly brighter than grey, fluid dark.
- $T_2$-weighted, $T_R = 4000\unit{ms}$, $T_E = 100\unit{ms}$: CSF $0.59$, grey matter $0.36$, white matter $0.33$, fat $0.24$. Fluid is now the brightest thing in the image, and grey matter outshines white.

This reversal is why radiologists read both kinds of scan: oedema and many lesions contain extra water and stand out on $T_2$-weighted images.

![Left: regrowth of the longitudinal magnetization after a 90° pulse for white matter, grey matter, cerebrospinal fluid and fat at 1.5 T; the dotted line marks the 500 ms repetition time of a T1-weighted scan. Right: decay of the transverse magnetization for the same tissues; the dotted line marks the 100 ms echo time of a T2-weighted scan](../../../figures/medical-physics/medical-physics/tissue-relaxation-curves.svg)

**Scan time.** With 256 phase-encoding steps, one per repetition, the $T_1$-weighted slice needs $256\times0.5\unit{s} \approx 2\unit{min}$, and the $T_2$-weighted one $256\times4\unit{s} \approx 17\unit{min}$. Real scanners collect several lines per repetition or several slices in the gaps to cut this down.

## Checks

- **Units.** $\bar\gamma B_0$ is $(\mathrm{Hz/T})\times\mathrm{T} = \mathrm{Hz}$; $\Delta f/(\bar\gamma G)$ is $\mathrm{Hz}/(\mathrm{Hz\,T^{-1}}\times\mathrm{T\,m^{-1}}) = \mathrm{m}$.
- **Limits of the signal formula.** With $T_R \gg T_1$ the longitudinal magnetization fully recovers and the $T_1$ factor drops out; with $T_E \ll T_2$ the $T_2$ factor tends to one. Both limits together leave only $\rho$: the proton-density image, as stated.
- **Ordering.** The tissue with the shortest $T_1$ (fat) comes out brightest on the $T_1$-weighted image and the one with the longest $T_2$ (CSF) brightest on the $T_2$-weighted image, as the figure shows.

## Common mistakes and limits

- **"Nuclear" does not mean radioactive.** MRI uses the magnetic properties of stable nuclei and radio waves; unlike X-ray imaging it gives no [radiation dose](radiation-dosimetry.md) in the ionizing sense.
- **The signal is not from protons flipping one by one.** The classical picture of a precessing net magnetization is what the scanner measures; the two-level picture explains the frequency and the polarization.
- **$T_2^*$ is not $T_2$.** The fast decay of the free signal includes field inhomogeneity; only a spin echo reveals the tissue's $T_2$.
- **Brighter does not mean denser.** Image brightness depends on $T_1$, $T_2$, proton density and the chosen $T_R$ and $T_E$, so the same tissue can be bright on one scan and dark on another.
- **The magnet is always on.** Superconducting magnets stay energized; ferromagnetic objects can be pulled in as projectiles. Rapidly switched gradients make loud noise, above $100\unit{dB}$, and RF power heats tissue, so both are limited. Gadolinium-based contrast agents shorten $T_1$ of nearby water, but carry a risk in severe kidney failure.

## Connections

MRI rests on [precession](../../mechanics/rigid-body/precession-and-nutation.md) and [resonance](../../mechanics/oscillations/resonance.md) for its signal and on the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) and [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md) for its images. It complements X-ray techniques, whose doses are discussed under [radiation dosimetry](radiation-dosimetry.md). The physics of the nuclear spin itself belongs to *nuclear magnetic resonance*, which chemists use for spectroscopy, and *functional MRI* uses the different $T_2^*$ of oxygenated and deoxygenated blood to map brain activity.
