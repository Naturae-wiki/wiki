---
id: quantum-mechanics/origins/davisson-germer-experiment
title: Davisson-Germer experiment
summary: Electron diffraction from a nickel crystal, the first direct confirmation of the wave nature of matter.
prerequisites:
- quantum-mechanics/origins/de-broglie-hypothesis
tags: [quantum-mechanics, electron-diffraction, matter-waves, crystals]
aliases: [esperimento di Davisson e Germer, esperimento di Davisson-Germer]
references:
  - title: Davisson–Germer experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Davisson%E2%80%93Germer_experiment
    license: CC-BY-SA-4.0
    note: Checked the history (oxidised target, 1926 Oxford meeting, 1927 and 1928 papers, 1937 Nobel Prize), the normal incidence and the mismatch with the plain Bragg law.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

If an electron is accompanied by a wave, as the [de Broglie hypothesis](de-broglie-hypothesis.md) says, then a beam of electrons should show interference. The difficulty is the size of the wavelength. For electrons accelerated through some tens of volts it is a fraction of a nanometre, far smaller than any slit that could be cut in the 1920s. Nature supplies suitable gratings, however: in a crystal the atoms are arranged in regular rows a few tenths of a nanometre apart. In 1927 Clinton Davisson and Lester Germer reported that electrons reflected from a crystal of nickel come off in sharp beams at particular angles, and that the angles give the wavelength predicted by de Broglie.

## The idea in words

Send electrons straight down onto the flat face of a crystal and count how many bounce off in each direction. If electrons were only small particles hitting a rough surface, the number would vary smoothly with angle and would hardly care about the exact speed. If they behave as waves, each row of atoms sends out a scattered wavelet. In most directions the wavelets from different rows are out of step and cancel. In a few directions neighbouring wavelets differ by a whole wavelength, they add up, and a strong beam appears. Changing the voltage changes the wavelength, so the beam must move to a new angle. That is the signature to look for.

![Left: electrons arrive along the normal to the surface; waves scattered at angle θ by neighbouring rows a distance D apart differ in path by D sin θ, the thick segment. Right: predicted angle of the first maximum against voltage, with the observed maxima at 54 V, 50° (circle) and 65 V, 44° (square) close to the curve](../../../figures/quantum-mechanics/origins/davisson-germer-geometry.svg)

## The experiment

Davisson had been studying how electrons scatter from metals since the early 1920s, for reasons unrelated to de Broglie. During the work with Germer, air entered the vacuum chamber and oxidised the nickel target. They heated it strongly to remove the oxide, and the heating turned the metal, previously made of many tiny crystals, into a few large ones. When the measurements resumed, the scattering pattern had changed completely.

The meaning became clear after the summer of 1926, when Davisson attended a scientific meeting in Oxford and learned that Max Born was citing Davisson's earlier data as possible evidence for de Broglie's waves. Walter Elsasser, in Göttingen, had already suggested crystals as a test. Davisson and Germer then searched for the predicted beams with a single crystal, and published in 1927.

The apparatus has three essential parts, all in vacuum:

- an **electron gun**, in which electrons from a hot filament are accelerated through an adjustable voltage $V$ (in volts, $\mathrm V$);
- a **nickel crystal**, cut to expose a face in which the atoms form a triangular pattern, called the (111) face, struck at right angles by the beam;
- a movable **collector**, which measures the current of electrons leaving at an angle $\theta$ from the incoming beam. A retarding voltage rejects electrons that have lost much energy, so that mainly elastically scattered electrons are counted.

Turning the crystal about the beam selects which set of atomic rows lies across the plane of the detector.

## Precise statement

Let $D$ be the distance between neighbouring rows of atoms on the surface (in $\mathrm m$), and $\lambda$ the wavelength of the electrons outside the crystal (in $\mathrm m$). For a beam at normal incidence the maxima lie at angles $\theta$ given by

$$
D\sin\theta = n\lambda, \qquad n = 1, 2, 3, \dots
$$

where the integer $n$ is the order of diffraction. The de Broglie relation for a slow electron of mass $m$ and charge $-e$ gives

$$
\lambda = \frac{h}{p} = \frac{h}{\sqrt{2meV}}
$$

with $h$ Planck's constant and $p$ the momentum. The experiment measures $\theta$ and $V$ separately, so it tests one formula against the other.

## Derivation

**Grating condition.** Take two neighbouring rows, $A$ and $B$. The incoming wave travels along the normal to the surface, so it reaches both rows with the same phase. The waves scattered towards a distant detector at angle $\theta$ leave along parallel lines. Draw from $B$ the perpendicular to the line leaving $A$. It cuts off, on that line, the extra distance that the wave from $A$ must travel. The right triangle has hypotenuse $AB = D$, and the angle at $B$ equals $\theta$, so the extra path is $D\sin\theta$. The wavelets are in step when this is a whole number of wavelengths, which is the condition above. With many rows, any other direction leads to nearly complete cancellation, so the beams are narrow.

**Wavelength from the voltage.** An electron that starts nearly at rest and crosses a potential difference $V$ gains kinetic energy $eV$. For speeds small compared with that of light, $p^2/2m = eV$, hence $p = \sqrt{2meV}$ and $\lambda = h/\sqrt{2meV}$. Inserting the constants,

$$
\lambda \approx \frac{1.226\unit{nm}}{\sqrt{V/(1\unit{V})}}
$$

**Row spacing.** Nickel is a face-centred cubic [crystal](../../condensed-matter-physics/crystal-structure/crystal-lattices.md) with cube edge $a = 0.3524\unit{nm}$. The nearest-neighbour distance is $a/\sqrt2$. On the (111) face the atoms form equilateral triangles with this side, and the distance between adjacent close-packed rows is the height of the triangle:

$$
D = \frac{\sqrt3}{2}\,\frac{a}{\sqrt2} = a\sqrt{\frac38} = 0.2158\unit{nm}
$$

This number comes from X-ray measurements of nickel, so it is independent of the electron data.

## Worked example: 54 volts, 50 degrees

The most famous beam was strongest at $V = 54\unit{V}$, at $\theta = 50^\circ$.

**From diffraction** ($n=1$):

$$
\lambda = D\sin\theta = 0.2158\times\sin50^\circ = 0.2158\times0.7660 = 0.165\unit{nm}
$$

**From de Broglie.** The momentum is $p = \sqrt{2(9.109\times10^{-31})(1.602\times10^{-19})(54)} = 3.970\times10^{-24}\unit{kg\,m/s}$, so

$$
\lambda = \frac{6.626\times10^{-34}}{3.970\times10^{-24}} = 1.67\times10^{-10}\unit{m} = 0.167\unit{nm}
$$

The two values differ by 1%. An error of one degree in $\theta$ changes $D\sin\theta$ by $0.0024\unit{nm}$, or 1.5%, so the agreement is as good as the angle allows.

**A second voltage.** With the crystal turned by $60^\circ$ about the incoming beam, which leaves the row spacing $D$ the same but changes how the deeper layers lie, a beam was seen at $65\unit{V}$ and $44^\circ$. Diffraction gives $0.150\unit{nm}$, de Broglie $0.152\unit{nm}$. The higher voltage gives a shorter wavelength and a smaller angle, as expected.

## Why the beam is strongest near 54 volts

The surface condition allows a beam at every voltage above a minimum, yet the observed beam grows and fades as $V$ changes. The reason is that electrons penetrate a few atomic layers. Waves from successive layers must also be in step, as in the Bragg reflection of X-rays. Davisson and Germer found that the plain Bragg law, with the outside wavelength, did not fit the positions of the maxima.

The missing ingredient is refraction. Inside the metal an electron has a lower potential energy, by an amount $U_0$ called the inner potential, so it moves faster and has a shorter wavelength. A simple estimate shows the size of the effect. The crystal planes labelled (331) are tilted by $22.0^\circ$ from the surface and reflect the beam by $44.0^\circ$ inside the metal. This needs an internal wavelength of $0.2158\times\sin44.0^\circ = 0.150\unit{nm}$, which is a kinetic energy of $66.9\unit{eV}$. Electrons arriving with $54\unit{eV}$ have that energy inside if $U_0 \approx 13\unit{eV}$, a reasonable value for a metal. On leaving, the beam bends away from the normal to $\sin\theta = 0.1669/0.2158$, or $\theta = 50.7^\circ$. The surface formula is not affected by refraction, because crossing a flat surface leaves the component of the wave vector along the surface unchanged.

## Checks

**Dimensions.** $\sqrt{2meV}$ has units $\sqrt{\mathrm{kg\cdot J}} = \mathrm{kg\,m/s}$, a momentum, and $h/p$ is in $\mathrm{J\,s/(kg\,m/s)} = \mathrm m$.

**Limiting cases.** Since $\sin\theta\le1$, there is no diffracted beam when $\lambda > D$. This happens below $V = (1.226/0.2158)^2 \approx 32\unit{V}$, where the curve in the figure ends at $90^\circ$. For very large $V$ the first beam closes up towards $\theta = 0$.

**Slow-electron formula.** The kinetic energy, $54\unit{eV}$, is about $10^{-4}$ of the rest energy $511\unit{keV}$, so relativistic corrections to $\lambda$ are of a few parts in $10^5$.

## Common mistakes

- **Mixing up two angles and two spacings.** In $D\sin\theta = n\lambda$, $D$ is the spacing of surface rows and $\theta$ is measured from the incoming beam. In Bragg's law, $2d\sin\varphi = n\lambda$, $d$ is the spacing of crystal planes and $\varphi$ is measured from those planes.
- **Thinking that electrons interfere with one another.** The condition involves one wave scattered by many rows. Each electron is still detected as a single particle, and the pattern is built up from many of them.
- **Using the photon formula $\lambda = hc/E$.** For $54\unit{eV}$ it gives $23\unit{nm}$, which is over a hundred times too large. It holds only for particles without mass.
- **Believing the accident was the whole discovery.** The large crystals made the effect visible, but the interpretation came from comparing planned measurements with de Broglie's relation.

## Connections

The experiment tests the [de Broglie hypothesis](de-broglie-hypothesis.md), with the same reasoning about path differences used for the [superposition of waves](../../mechanics/mechanical-waves/superposition-of-waves.md). George Paget Thomson independently observed electron diffraction in thin films, and he and Davisson shared the 1937 Nobel Prize in Physics. The three-dimensional theory belongs to *Bragg and Laue diffraction*. In quantum mechanics the matter wave becomes the wave function of the *Schrödinger equation*, and its squared modulus gives the probability of finding the electron at the collector. Low-energy electron diffraction is still a standard way of finding how atoms are arranged on a surface.
