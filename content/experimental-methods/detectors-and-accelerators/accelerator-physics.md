---
id: experimental-methods/detectors-and-accelerators/accelerator-physics
title: "Accelerator physics"
summary: "Principles of particle acceleration and beam dynamics in linear and circular machines."
prerequisites: []
tags: [experimental-methods, particle-accelerators, synchrotron, beam-dynamics, strong-focusing, luminosity]
aliases: [fisica degli acceleratori, acceleratori di particelle, dinamica dei fasci]
references:
  - title: "Large Hadron Collider"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Large_Hadron_Collider"
    license: "CC-BY-SA-4.0"
    note: "Circumference 26 659 m, 1232 dipoles, 11 245 turns per second, 450 GeV injection, 6.8 TeV per beam, 1.15e11 protons per bunch, 2808 bunches, design luminosity 1e34 per cm2 per s."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A particle accelerator does two separate jobs with two separate fields. **Electric** fields push charged particles forward and give them energy. **Magnetic** fields give no energy at all: they steer the particles round a ring and squeeze them into a beam thinner than a hair. Everything else is about making both jobs work together for billions of particles, over millions of turns, without losing them.

The basic law is the *Lorentz force*, $\dd\vec p/\dd t = q(\vec E + \vec v\times\vec B)$, for a particle of charge $q$, velocity $\vec v$ and relativistic momentum $\vec p$. Since $\vec v\times\vec B$ is perpendicular to $\vec v$, only $\vec E$ changes the energy. A particle of charge $e$ crossing a potential difference of $1\unit{V}$ gains $1\unit{eV} = 1.602\times10^{-19}\unit{J}$, so energies are given in MeV, GeV and TeV, and momenta in $\mathrm{GeV}/c$, where $c$ is the speed of light.

## Many small pushes

A static voltage is limited to some tens of millions of volts before sparks discharge it. The way round this is to use a modest *alternating* voltage many times.

**Linear accelerator.** The beam passes through a row of metal tubes connected alternately to the two poles of an oscillator of frequency $f_\text{RF}$. Inside a tube there is no field; in the gap between two tubes the particle is accelerated. While it travels inside the next tube the voltage reverses, so that the next gap accelerates it too. The time inside must be half a period, so a particle of speed $v$ needs tubes spaced by

$$
\ell = \frac{v}{2f_\text{RF}} .
$$

For a proton of $1\unit{MeV}$, $v = 0.046\,c$, and at $20\unit{MHz}$ this gives $\ell = 0.35\unit{m}$. At $4\unit{MeV}$ it is $0.69\unit{m}$: the tubes get longer as the protons speed up. Once $v \approx c$ the spacing stays constant.

**Cyclotron.** Instead of many gaps, a magnetic field can bring the particle back to the same one. In a uniform field a slow particle circles with the frequency $f = qB/(2\pi m)$, which does not depend on its speed (see [single-particle motion](../../plasma-physics/basic-concepts/single-particle-motion-in-fields.md)). An alternating voltage of that fixed frequency accelerates it twice per turn, and it spirals outwards. Ernest Lawrence and Stanley Livingston made this work in the early 1930s. With $B = 1.5\unit{T}$ a proton circles at $22.9\unit{MHz}$; at a radius of $0.5\unit{m}$ its kinetic energy is $(qBr)^2/2m = 27\unit{MeV}$. As it becomes relativistic the frequency falls as $1/\gamma$, with $\gamma$ the Lorentz factor, and the particle slips out of step.

**Synchrotron.** The solution used in all large rings is to keep the radius fixed and raise the magnetic field in step with the momentum, while the frequency follows the revolution.

## Bending: why rings are large

In a uniform field perpendicular to the motion the force $qvB$ turns the momentum at the rate $pv/\rho$, where $\rho$ is the radius of curvature. This holds relativistically, because the magnitude of $\vec p$ is constant. So

$$
p = qB\rho, \qquad\text{or}\qquad p\,[\mathrm{GeV}/c] = 0.2998\;B[\mathrm{T}]\;\rho[\mathrm{m}]
$$

for a particle of charge $e$. The second form comes from dividing $p = eB\rho$ in SI units by $10^9\,e/c$, which leaves $c/10^9 = 0.2998$.

**Example: the LHC.** The ring at CERN is $26\,659\unit{m}$ long and holds $1232$ dipole magnets, designed for a field of $8.33\unit{T}$. They fill only about two thirds of the ring, and in them $\rho = 2804\unit{m}$. Therefore $p = 0.2998\times8.33\times2804 = 7.0\times10^3\unit{GeV}/c$, the design momentum of $7\unit{TeV}/c$. (So far the machine has run at up to $6.8\unit{TeV}$ per beam.) Protons enter at $450\unit{GeV}$, for which the field must be only $0.54\unit{T}$. At $7\unit{TeV}$, $\gamma = 7461$, the speed falls short of $c$ by $2.7\unit{m/s}$, and a proton makes $11\,245$ turns per second. Between injection and full energy its speed hardly changes; what grows is its momentum.

## Focusing: alternating gradients

A real beam contains particles with slightly wrong positions and directions. Without a restoring force they would hit the walls within a few turns. The lens for charged particles is the **quadrupole**, a magnet whose field is zero on the axis and grows linearly away from it, $B_y = Gx$ and $B_x = Gy$, with $G$ the gradient in $\mathrm{T/m}$. Take a short magnet of length $l_q$. A particle at a small distance $x$ from the axis feels the force $\mp qvGx$ for the time $l_q/v$ and gets a sideways kick $\Delta p_x = \mp qGl_qx$. Its direction $x' = \dd x/\dd s$, with $s$ the distance along the axis, therefore changes by

$$
\Delta x' = \mp\frac{x}{f}, \qquad \frac1f = \frac{qGl_q}{p},
$$

exactly like a thin lens of focal length $f$. The catch is in the signs: because $\nabla\times\vec B = 0$ in the gap, a quadrupole that focuses horizontally defocuses vertically, and the reverse.

The way out is to alternate them. Consider a repeating cell: focusing lens, drift $d$, defocusing lens, drift $d$. Write the state of a particle as the column $(x, x')$. A drift and a thin lens act on it with the matrices

$$
\begin{pmatrix}1 & d\\ 0 & 1\end{pmatrix},\qquad \begin{pmatrix}1 & 0\\ \mp1/f & 1\end{pmatrix}.
$$

Multiplying lens and drift gives, for the focusing and the defocusing half,

$$
A = \begin{pmatrix}1 - d/f & d\\ -1/f & 1\end{pmatrix},\qquad B = \begin{pmatrix}1 + d/f & d\\ 1/f & 1\end{pmatrix}.
$$

The matrix of the whole cell is $M = BA$. Its determinant is 1 and its trace is

$$
\operatorname{tr}M = \left(1+\frac df\right)\left(1-\frac df\right) - \frac df + \frac df + 1 = 2 - \frac{d^2}{f^2}.
$$

The [eigenvalues](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) $\lambda$ of $M$ have product 1 and sum $\operatorname{tr}M$. If $|\operatorname{tr}M| < 2$ they are $e^{\pm i\mu}$, with modulus 1, and after any number of cells $x$ stays bounded. If $|\operatorname{tr}M| > 2$, one of them is larger than 1 in modulus and $x$ grows exponentially. With $2\cos\mu = \operatorname{tr}M$ and $1-\cos\mu = 2\sin^2(\mu/2)$,

$$
\sin\frac\mu2 = \frac{d}{2f}, \qquad\text{stable if}\quad f > \frac d2 .
$$

The condition does not change when $f\to-f$, so the same line of magnets focuses in **both** planes. The reason is geometric: particles are farther from the axis in the focusing lenses than in the defocusing ones, so the inward kicks win. This is **strong focusing**, published by Ernest Courant, Stanley Livingston and Hartland Snyder in 1952; Nicholas Christofilos had found it independently a little earlier, without publishing it in a journal. The slow oscillations around the ideal orbit are called **betatron oscillations**, and $\mu$ is their phase advance per cell.

![Computed horizontal paths of three particles through lenses that alternately focus (F) and defocus (D), 10 m apart. Top: with a focal length of 16.7 m the particles oscillate about the axis and stay close to it. Bottom: with a focal length just below half the spacing each lens over-corrects, the excursions grow from cell to cell and the particles are lost.](../../../figures/experimental-methods/detectors-and-accelerators/alternating-gradient-focusing.svg)

**Example.** Quadrupoles with $G = 20\unit{T/m}$ and $l_q = 1\unit{m}$ act on protons of $100\unit{GeV}/c$: $1/f = 0.2998\times20\times1/100 = 0.060\unit{m^{-1}}$, so $f = 16.7\unit{m}$. With $d = 10\unit{m}$, $\sin(\mu/2) = 0.30$ and $\mu = 35°$. One oscillation takes about ten cells, as in the top panel.

## Staying in step

Particles must also reach the accelerating gap at the right moment. A particle with a momentum excess $\Delta p/p$ is faster, but its orbit is also longer. If $C$ is the orbit length and $\Delta C/C = \alpha_c\,\Delta p/p$, then, since $\Delta v/v = (\Delta p/p)/\gamma^2$, its revolution time $T = C/v$ changes by

$$
\frac{\Delta T}{T} = \left(\alpha_c - \frac1{\gamma^2}\right)\frac{\Delta p}{p}.
$$

At high energy the first term wins and the energetic particle arrives late. If the beam crosses the gap while the voltage is *falling*, the late particle gets a smaller push and the early one a larger push. Errors correct themselves, and particles gather in stable **bunches**. This *phase stability* was found by Vladimir Veksler and Edwin McMillan in the mid-1940s. At low energy the bracket is negative and the beam must ride on the rising side instead.

## What limits the energy

**Radiation.** A charge moving on a curve emits *synchrotron radiation*. For $v\approx c$ the energy lost per turn is

$$
U_0 = \frac{q^2\gamma^4}{3\varepsilon_0\rho},
$$

with $\varepsilon_0$ the vacuum permittivity. At the same energy and radius an electron, $1836$ times lighter than a proton, radiates $1836^4 \approx 10^{13}$ times more. With $\rho = 2804\unit{m}$, a proton of $7\unit{TeV}$ loses $6.7\unit{keV}$ per turn, while an electron of only $100\unit{GeV}$ loses $3.2\unit{GeV}$. Proton rings are limited by the magnets, electron rings by radiation, which is why the highest electron energies call for very large rings or linear machines.

**Fixed target or collider.** What counts for making new particles is the energy in the [centre-of-mass frame](../../mechanics/newtonian-dynamics/center-of-mass-frame.md). Two beams of energy $E$ meeting head-on provide $2E = 14\unit{TeV}$. One beam of $7\unit{TeV}$ hitting a proton at rest, of mass $m_p$, provides only about $\sqrt{2Em_pc^2} = 0.11\unit{TeV}$; the rest goes into motion of the products.

**Luminosity.** Beams are nearly empty, so collisions are rare. For a process of [cross section](../../particle-physics/overview/cross-sections.md) $\sigma$ the event rate is $\sigma\mathcal L$, where the **luminosity** for two equal beams of $n_b$ bunches with $N$ particles each, meeting head-on with Gaussian profiles of width $\sigma_x = \sigma_y = \sigma_b$, is

$$
\mathcal L = \frac{N^2 n_b f_\text{rev}}{4\pi\sigma_b^2}.
$$

With $N = 1.15\times10^{11}$, $n_b = 2808$, $f_\text{rev} = 11\,245\unit{s^{-1}}$ and $\sigma_b = 16.6\unit{\mu m}$ this gives $1.2\times10^{34}\unit{cm^{-2}\,s^{-1}}$. The small crossing angle of the beams lowers it to the design value of the LHC, $10^{34}\unit{cm^{-2}\,s^{-1}}$.

## Checks and common mistakes

- **Dimensions.** $qB\rho$ is $\mathrm{C\,T\,m} = \mathrm{kg\,m/s}$, a momentum. $qGl_q/p$ is $(\mathrm{T/m})\,\mathrm m/(\mathrm{T\,m}) = \mathrm{m^{-1}}$.
- **Weak lenses.** For $f \gg d$, $\mu \approx d/f \to 0$: very slow oscillations.
- **"Magnets accelerate the beam."** They change its direction only.
- **"Particles in the LHC are sped up from slow to fast."** At injection they already move at $0.999998\,c$.
- **"Stronger focusing is always better."** Below $f = d/2$ the lenses over-correct and the beam is lost.

The lattice model here uses thin lenses and independent particles. Real machines also deal with errors in the magnets, which are dangerous when the number of oscillations per turn is close to a simple fraction, and with the repulsion between the particles.

## Connections

The matrices are the same as in the *ray optics* of lenses, and a beam in a lattice is a [parametrically driven oscillator](../../mechanics/oscillations/parametric-resonance.md) with stable and unstable regions. The collisions are recorded by the detectors of this section, from tracking layers to *calorimeters*. In hospitals, small linear accelerators produce the beams of [photon radiotherapy](../../medical-physics/medical-physics/photon-radiotherapy.md).
