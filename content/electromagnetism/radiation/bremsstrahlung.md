---
id: electromagnetism/radiation/bremsstrahlung
title: Bremsstrahlung
summary: Radiation emitted when a charge is decelerated, for example in the field of a nucleus.
prerequisites:
- electromagnetism/radiation/larmor-formula
tags: [electromagnetism, radiation, x-rays, electron, stopping-of-charges, x-ray-tube]
aliases: [radiazione di frenamento, bremsstrahlung]
references:
  - title: "Bremsstrahlung"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bremsstrahlung"
    license: "CC-BY-SA-4.0"
    note: "Definition, Larmor radiation, impact parameter limits, Kramers' law proportional to Z, characteristic lines, weaker loss for heavy particles. Formulas not compared."
  - title: "Duane–Hunt law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Duane%E2%80%93Hunt_law"
    license: "CC-BY-SA-4.0"
    note: "Shortest wavelength from eV = hc/λ; its example, 60 keV and 21 pm, agrees with the formula on the page."
  - title: "Radiation length"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radiation_length"
    license: "CC-BY-SA-4.0"
    note: "Fall of the electron energy by 1/e per radiation length; bremsstrahlung dominant at high energy. Values for lead and water not given there."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Fire fast electrons at a block of metal and X-rays come out. The electrons are slowed down and turned aside by the atoms, and an accelerated charge radiates. The German name *Bremsstrahlung*, "braking radiation", says just this. It is how the X-ray tube of a hospital works.

Slowing gently over the whole path would give almost nothing: the [Larmor formula](larmor-formula.md) contains the *square* of the acceleration, so a brief violent push counts far more than a long mild one. The violent pushes come from atomic nuclei. An electron that passes very close to one is swung round in less than $10^{-18}\unit s$, and that sharp kink in its motion sends out a sharp pulse of radiation. The picture to keep is a series of rare kicks, not a steady brake.

## One passage by a nucleus

An electron of mass $m$, charge $-e$ and speed $v$ flies past a nucleus of charge $Ze$ at rest. The distance of its original straight line from the nucleus is the **impact parameter** $b$. Write $\kappa = e^2/4\pi\varepsilon_0 = 2.307\times10^{-28}\unit{J\,m}$. We assume $v \ll c$, a deflection so small that the path may be taken as straight in computing the force, and a nucleus not hidden by its own electrons.

With $t = 0$ at the closest approach the distance is $\sqrt{b^2 + v^2t^2}$, so the size of the acceleration is

$$
a(t) = \frac{Z\kappa}{m}\,\frac{1}{b^2 + v^2t^2}
$$

It is large for a time of about $b/v$. In terms of $\kappa$, Larmor's formula reads $P = 2\kappa a^2/3c^3$. The energy radiated in the whole passage, in joules, is

$$
W = \frac{2\kappa}{3c^3}\int_{-\infty}^\infty a^2\,\dd t = \frac{2Z^2\kappa^3}{3m^2c^3}\int_{-\infty}^\infty\frac{\dd t}{(b^2 + v^2t^2)^2} = \frac{\pi Z^2\kappa^3}{3m^2c^3\,b^3v}
$$

where the substitution $vt = b\tan u$ turns the last integral into $\frac{1}{b^3v}\int_{-\pi/2}^{\pi/2}\cos^2u\,\dd u = \frac{\pi}{2b^3v}$.

The formula already shows the main facts. The energy grows as $Z^2$: heavy nuclei radiate best. At given $b$ and $v$ it falls as $1/m^2$: electrons radiate, protons hardly. It falls as $1/b^3$: only close passages matter.

## The spectrum: flat up to a limit

Which frequencies does the pulse contain? Resolve the acceleration vector into frequencies, $\tilde a(\omega) = \int\vec a\,e^{i\omega t}\,\dd t$. Parseval's theorem states that $\int a^2\,\dd t = \frac1\pi\int_0^\infty|\tilde a|^2\,\dd\omega$, so the energy per unit angular frequency is

$$
\frac{\dd W}{\dd\omega} = \frac{2\kappa}{3\pi c^3}\,|\tilde a(\omega)|^2
$$

If $\omega \ll v/b$, the exponential stays close to 1 during the pulse, and $\tilde a$ is the total change of velocity $\Delta\vec v$. So the spectrum is *flat*, and depends only on how much the velocity changed, not on how. If $\omega \gg v/b$, the integral averages to almost nothing. For small deflections the component along the path cancels, and across it

$$
\Delta v = \frac{Z\kappa}{m}\int_{-\infty}^\infty\frac{b\,\dd t}{(b^2 + v^2t^2)^{3/2}} = \frac{2Z\kappa}{mbv}
$$

**All impact parameters.** Nuclei are hit at random. Each ring of radius $b$ and width $\dd b$ around a nucleus has area $2\pi b\,\dd b$. Weighting the energy with the area gives an average that does not depend on the beam:

$$
\int\frac{\dd W}{\dd\omega}\,2\pi b\,\dd b = \frac{2\kappa}{3\pi c^3}\cdot\frac{4Z^2\kappa^2}{m^2v^2}\int\frac{2\pi\,\dd b}{b} = \frac{16Z^2\kappa^3}{3m^2c^3v^2}\,\ln\frac{b_\text{max}}{b_\text{min}}
$$

The upper limit is $b_\text{max} \approx v/\omega$, as just seen. The lower one, for fast electrons, is set by quantum mechanics: an electron of momentum $mv$ cannot be located better than about $\hbar/mv$. The logarithm is then about $\ln(mv^2/\hbar\omega)$, a number of order 1 that changes slowly.

**The quantum limit.** Classical physics allows any $\omega$. But radiation of angular frequency $\omega$ leaves in photons of energy $\varepsilon = \hbar\omega$, and an electron of kinetic energy $K = \tfrac12mv^2$ cannot give more than it has:

$$
\varepsilon \le K
$$

Dividing the previous result by $\hbar$ gives the radiated energy per unit *photon* energy. With $\alpha = \kappa/\hbar c \approx 1/137$ and the classical electron radius $r_e = \kappa/mc^2$, it is

$$
\chi = \frac{16}{3}\,\alpha Z^2r_e^2\,\frac{c^2}{v^2}\,\ln\Lambda\qquad(\varepsilon \le K)
$$

an area. The quantum calculation at low speed, for a weak nuclear field, has the same form, and there the logarithm averaged over $\varepsilon$ is exactly 2.

## A thick target

In an X-ray tube the electrons enter with kinetic energy $K_0 = eV$, where $V$ is the voltage, and stop inside the metal. The shape of the spectrum follows in three steps, if we treat the logarithms as constants.

1. In a thin slice, an electron of energy $K$ gives a flat spectrum up to $\varepsilon = K$, of height proportional to $\chi \propto 1/v^2 \propto 1/K$.
2. It loses its energy almost entirely in collisions with atomic *electrons*, at a rate $-\dd K/\dd x$ also proportional to $1/v^2 \propto 1/K$, as the [Bethe-Bloch formula](../../nuclear-physics/radiation-matter-interaction/energy-loss-bethe-bloch.md) shows for non-relativistic charges.
3. So the height of the spectrum contributed *per unit energy lost*, $\chi/(-\dd K/\dd x)$, is the same at every depth. Photons of energy $\varepsilon$ are made only while $K > \varepsilon$, that is, during the loss of $K_0 - \varepsilon$.

Adding up the slices gives a straight line falling to zero at the maximum energy, a result known as **Kramers' law**:

$$
\frac{\dd W}{\dd\varepsilon} \propto Z\,(K_0 - \varepsilon),\qquad \varepsilon_\text{max} = eV
$$

One factor $Z$ remains from $Z^2$, because the collision losses are proportional to $Z$. The end point, the *Duane-Hunt limit*, corresponds to the shortest wavelength

$$
\lambda_\text{min} = \frac{hc}{eV} = \frac{1.240\times10^{-6}\unit{V\,m}}{V}
$$

which for $100\unit{kV}$ is $0.0124\unit{nm}$.

![Left: an electron passes a nucleus at two impact parameters, b (solid) and 2b (dashed); the curves show the square of its acceleration, that is the radiated power, against time in units of b/v. The closer passage gives a pulse sixteen times higher and half as long. Right: spectrum of a thick target as a stack of flat spectra from successive slices, in which the electron has less and less energy; the straight line is their limit for very thin slices](../../../figures/electromagnetism/radiation/bremsstrahlung-pulses-and-thick-target.svg)

**Efficiency.** The area under the triangle is proportional to $ZK_0^2$, so the fraction of the energy that becomes X-rays is proportional to $ZK_0$. Its size follows from the ratio of the two losses. Radiation takes $N\chi K$ per unit length, with $N$ nuclei per unit volume. Collisions take $4\pi NZ\kappa^2L/mv^2$, with a logarithm $L$. With $\ln\Lambda = 2$ the ratio is

$$
\frac{\text{radiation}}{\text{collisions}} = \frac{4\alpha Z}{3\pi L}\,\frac{v^2}{c^2}
$$

For tungsten ($Z = 74$) at $100\unit{keV}$, with $L \approx 6$ and $v^2/c^2 \approx 2K/mc^2$, this is $1.5\%$. The average over the whole slowing down is half, because the ratio is proportional to $K$. Less than one per cent of the energy leaves as X-rays, even before the metal absorbs part of them.

## Worked examples

**One passage.** A $10\unit{keV}$ electron, with $v = 0.198c$, passes a bare copper nucleus ($Z = 29$) at $b = 20\unit{pm}$. The greatest acceleration is $Z\kappa/mb^2 = 1.8\times10^{25}\unit{m/s^2}$, for a time of about $b/v = 3.4\times10^{-19}\unit s$. The deflection is $\Delta v/v = 0.21$. The radiated energy is $W = 1.0\times10^{-21}\unit J = 0.0064\unit{eV}$, yet the spectrum extends to photons of about $\hbar v/b \approx 2\unit{keV}$. No contradiction: $W$ is an average. Nearly all electrons pass without emitting an X-ray photon, and a rare one emits one of high energy.

**A hospital tube.** At $100\unit{kV}$ and $10\unit{mA}$ the beam carries $1.0\unit{kW}$. By the estimate above some $7\unit W$ become X-rays. The rest heats the target, which is why such targets are often made to rotate.

## High energies

When $v$ approaches $c$ three things change.

- **The loss grows with energy.** Collision losses level off, while the radiated energy per unit length becomes proportional to the electron's energy $E$: $-\dd E/\dd x = E/X_0$. While this loss dominates, the mean energy falls as $E = E_0e^{-x/X_0}$. The *radiation length* $X_0$ is about $5.6\unit{mm}$ in lead and $36\unit{cm}$ in water. Above some tens of MeV, or less in heavy elements, bremsstrahlung is the main way in which electrons lose energy.
- **The radiation goes forward,** into a cone of angle about $mc^2/E$ around the direction of motion. For $v \ll c$ the pattern is Larmor's $\sin^2\theta$ around the acceleration.
- **Mass still protects heavy particles.** At equal energy, far above $mc^2$, the loss goes roughly as $1/m^2$. A muon radiates about $207^2 \approx 43\,000$ times less than an electron of the same energy, and so can cross metres of iron.

## Checks

- **Dimensions.** $W$: $\kappa^3/(m^2c^3b^3v)$ is $\mathrm{J^3\,m^3}$ divided by $\mathrm{kg^2\,m^4\,s^{-4}\cdot m^3} = \mathrm{J^2\,m^3}$, that is joules.
- **Orders of magnitude agree.** $W$ is the flat height times the width: $\frac{2\kappa}{3\pi c^3}(\Delta v)^2\cdot\frac vb = \frac{8Z^2\kappa^3}{3\pi m^2c^3b^3v}$, which is $0.81$ times the exact $W$.
- **No charge, no kick.** $W \to 0$ for $Z \to 0$ and for $b \to \infty$.

## Common mistakes and limits

- **Confusing bremsstrahlung with characteristic lines.** The sharp peaks in the spectrum of a tube come from electrons falling into vacancies in inner shells. They depend on the element; the continuous part exists for all.
- **Expecting the straight line in a real beam.** The target and the window absorb low-energy photons, so the measured spectrum goes to zero at both ends.
- **Shielding beta rays with lead first.** A material of low $Z$ stops the electrons with less bremsstrahlung; lead may follow to absorb what is made.
- **Taking the classical spectrum up to its end.** Near $\varepsilon = K$ the electron loses almost all its energy in one act, and only quantum theory gives the height there.
- **Forgetting screening.** At impact parameters comparable with the atomic size, the atom's electrons hide the nucleus.

## Connections

The page applies the [Larmor formula](larmor-formula.md) to an electron deflected by a nucleus. When the deflecting force is a magnetic field and the electron is relativistic, the result is *synchrotron radiation*. Averaged over the thermal speeds of an ionized gas it becomes *thermal bremsstrahlung*, an important light source in astrophysics. The photons produced are then absorbed as described in [photon attenuation](../../nuclear-physics/radiation-matter-interaction/photon-attenuation.md). In *calorimeters*, bremsstrahlung alternates with the creation of electron-positron pairs to build up showers of particles.
