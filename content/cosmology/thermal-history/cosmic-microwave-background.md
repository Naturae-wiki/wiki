---
id: cosmology/thermal-history/cosmic-microwave-background
title: Cosmic microwave background
summary: The relic blackbody radiation from recombination, observed uniformly at about 2.7 K.
prerequisites: [cosmology/thermal-history/recombination]
tags: [cosmology, cmb, blackbody-radiation, dipole-anisotropy, last-scattering]
aliases: [radiazione cosmica di fondo, fondo cosmico a microonde]
references:
  - title: Cosmic microwave background
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cosmic_microwave_background
    license: CC-BY-SA-4.0
    note: Checked T = 2.72548 K, 411 photons per cubic cm, 0.260 eV per cubic cm, dipole 3.3621 mK and 369.82 km/s, rms near 100 microkelvin, 1948 estimate of 5 K, May 1964 signal, Nobel prizes 1978 and 2006.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Point a sensitive microwave receiver at any empty patch of sky, by day or night, in any season, and it picks up the same faint glow. The glow comes from no star or galaxy. It is light released when the universe became transparent, some $370\,000$ years after the Big Bang, and it has been travelling ever since. When it set out it was the glow of gas at $3000\unit{K}$. Expansion has stretched its wavelengths about $1100$ times, and it now has the spectrum of a body at $2.7\unit{K}$. This is the **cosmic microwave background** (CMB).

Three properties make it the best evidence for a hot Big Bang. Its spectrum is that of a perfect thermal emitter. It is almost exactly the same in all directions. And it fills space with far more photons than all the stars have ever produced.

## The spectrum, stated precisely

Thermal radiation at temperature $T$ has the Planck spectrum. The power per unit area, solid angle and frequency, in $\mathrm{W\,m^{-2}\,sr^{-1}\,Hz^{-1}}$, is

$$
B_\nu(T) = \frac{2h\nu^3}{c^2}\,\frac{1}{e^{h\nu/k_BT} - 1},
$$

where $\nu$ is the frequency, $h$ the Planck constant and $k_B$ the Boltzmann constant. The CMB follows this law with

$$
T_0 = 2.7255\unit{K}.
$$

The one number $T_0$ fixes everything about the average radiation. $B_\nu$ is largest at $h\nu = 2.821\,k_BT_0$, that is at $160\unit{GHz}$. Per unit *wavelength* the maximum is at $1.06\unit{mm}$. The two do not correspond to each other through $\lambda = c/\nu$, because equal steps in $\nu$ are not equal steps in $\lambda$.

The spectrometer FIRAS on the COBE satellite measured this curve around 1990, and found no departure from the Planck form within its very small errors.

## Why it is thermal, and why it stays thermal

**Before release.** In the early plasma photons were constantly scattered, and at early enough times also created and absorbed. Matter and light came to one temperature, and the radiation took the Planck form, as in [early universe thermodynamics](early-universe-thermodynamics.md). During [recombination](recombination.md) the free electrons disappeared and photons stopped scattering.

**After release.** Nothing now maintains equilibrium, yet the Planck form survives. The reason is a special property of the law. The average number of photons in each quantum state of frequency $\nu$ is

$$
\bar n(\nu) = \frac{1}{e^{h\nu/k_BT} - 1} .
$$

Suppose the radiation is released at scale factor $a_*$ and temperature $T_*$. As space expands every wavelength grows in proportion to $a$, so a photon seen now, at scale factor $a_0$, with frequency $\nu$ had $\nu_* = \nu\,a_0/a_*$ at release. Free travel neither creates nor destroys photons, and it does not change how many share a state. Therefore

$$
\bar n_0(\nu) = \bar n_*(\nu_*) = \frac{1}{\exp\left(\dfrac{h\nu\,a_0}{k_BT_*\,a_*}\right) - 1}
= \frac{1}{e^{h\nu/k_BT_0} - 1},
\qquad T_0 = T_*\,\frac{a_*}{a_0} = \frac{T_*}{1 + z_*} .
$$

It is again exactly a Planck law, with a lower temperature. The argument works because the formula depends on $\nu$ and $T$ only through $\nu/T$. At each earlier moment, the background had temperature $T(z) = T_0(1 + z)$. Panel (a) shows the effect: the curve slides down and to the left without changing shape.

The photons we see last scattered at slightly different redshifts, but this does not blur the spectrum. In a homogeneous universe, light released earlier was hotter by exactly the factor by which it was redshifted more.

![(a) Planck spectrum of the background at last scattering (dashed), when most of its energy was in the near infrared, and today (solid), in microwaves. Both axes are logarithmic and the arrow joins the two peaks. (b) Temperature around the sky against the angle from the direction in which the Sun moves. The motion makes one side 3.4 mK warmer and the other 3.4 mK colder. The thickness of the band, 0.1 mK above and below, shows the rms size of the remaining fluctuations.](../../../figures/cosmology/thermal-history/cmb-spectrum-and-dipole.svg)

## Worked example: how much radiation is there?

**Number of photons.** Counting two polarisations and all directions, the number of states per unit volume between $\nu$ and $\nu + \dd\nu$ is $8\pi\nu^2\dd\nu/c^3$. With $x = h\nu/k_BT_0$,

$$
n_\gamma = \int_0^\infty\frac{8\pi\nu^2}{c^3}\,\bar n\,\dd\nu = 8\pi\left(\frac{k_BT_0}{hc}\right)^3\int_0^\infty\frac{x^2\,\dd x}{e^x - 1} .
$$

The integral is $2\zeta(3) = 2.404$. With $k_BT_0/hc = 189.4\unit{m^{-1}}$ this gives $n_\gamma = 4.11\times10^8\unit{m^{-3}}$, or $411$ photons in every cubic centimetre.

**Energy.** Weighting with $h\nu$ turns the integral into $\int x^3\,\dd x/(e^x - 1) = \pi^4/15$, and

$$
u_\gamma = \frac{8\pi^5(k_BT_0)^4}{15\,(hc)^3} = 4.17\times10^{-14}\unit{J/m^3} = 0.26\unit{eV/cm^3} .
$$

The mean energy per photon is $6.3\times10^{-4}\unit{eV}$. The equivalent mass density is $u_\gamma/c^2 = 4.6\times10^{-31}\unit{kg/m^3}$. For $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$ the critical density is $9.2\times10^{-27}\unit{kg/m^3}$, so the CMB is a fraction $5\times10^{-5}$ of it. It wins in number but not in energy: there are about $1.6\times10^9$ photons for each proton or neutron, but each nucleon has a rest energy of nearly $10^9\unit{eV}$.

**At release.** With $z_* = 1090$, $T_* = 2.7255\times1091 = 2974\unit{K}$. The density of photons was $1091^3 = 1.3\times10^9$ times higher, and the maximum per unit wavelength was at $1.06\unit{mm}/1091 = 975\unit{nm}$, in the near infrared. The tail reached into the visible, and the sky glowed like the surface of a cool star.

## Nearly the same in every direction

**The dipole.** The Sun is not at rest with respect to the radiation. Let it move with speed $v$, and look at an angle $\theta$ from the direction of motion. The relativistic Doppler effect changes each photon's frequency by the factor

$$
D = \frac{\sqrt{1 - v^2/c^2}}{1 - (v/c)\cos\theta} .
$$

As with redshift, multiplying all frequencies by a common factor turns a Planck law into another with $T = D\,T_0$. For $v \ll c$,

$$
T(\theta) \approx T_0\left(1 + \frac vc\cos\theta\right).
$$

The measured amplitude is $3.362\unit{mK}$, so $v = c\times3.362\times10^{-3}/2.7255 = 370\unit{km/s}$. The CMB defines a local standard of rest, the frame in which its dipole vanishes. This does not contradict relativity: the laws of physics are the same in all frames, but the contents of the universe pick one out, just as the air in a room does. The calculation assumes that the whole dipole comes from our motion.

**The rest.** With the dipole removed, small variations $\Delta T$ from place to place remain. Their size depends on how finely one looks. The root-mean-square value over the sky, with all angular scales included, is about $100\unit{\mu K} = 10^{-4}\unit K$, or $\Delta T/T_0\approx4\times10^{-5}$. A map blurred to about $10^\circ$, like those of COBE, keeps only the broadest patches, and its rms is about $30\unit{\mu K}$. This is the origin of the often quoted "one part in $10^5$". They are the imprint of slightly denser and thinner regions at last scattering, which later grew into galaxies. Their pattern is the subject of *CMB anisotropies*. The radiation is also weakly polarised, at a level of a few microkelvin.

Such uniformity is itself a puzzle. Regions far apart on the sky had not been in contact by the time of release, according to the standard expansion history. This is the [horizon problem](../inflation/horizon-and-flatness-problems.md).

## How it was found

Ralph Alpher and Robert Herman estimated in 1948 that a hot Big Bang should have left radiation at about $5\unit{K}$. The estimate was largely forgotten. In May 1964 Arno Penzias and Robert Wilson, working with a sensitive horn antenna, found an excess signal that they could not remove. Robert Dicke's group, which was preparing its own search, recognised what it was. Penzias and Wilson received the Nobel Prize in Physics in 1978. John Mather and George Smoot received it in 2006 for the COBE results on the spectrum and the anisotropies.

## Checks

- **Dimensions.** $(k_BT/hc)^3$ is $\mathrm{(J/(J\,s\cdot m/s))^3 = m^{-3}}$.
- **Scaling.** $n_\gamma \propto T^3 \propto a^{-3}$: photons are conserved. $u_\gamma \propto T^4 \propto a^{-4}$: the extra factor is the energy lost by each.
- **Low frequency.** For $h\nu \ll k_BT$, $B_\nu \approx 2\nu^2k_BT/c^2$, proportional to temperature. This is why radio astronomers measure brightness in kelvin.
- **Angles.** At $\theta = 90^\circ$ the first-order shift vanishes. The remaining effect is of order $v^2/c^2 = 1.5\times10^{-6}$, a few microkelvin.

## Common mistakes

- **Thinking the light comes from the place where the Big Bang happened.** Every point of space emitted it. We see the sphere whose light has needed all the time since release to reach us.
- **Saying that the radiation was emitted by recombining atoms.** It is much older thermal radiation, merely set free. Recombination added a few photons per atom, against more than a billion.
- **Taking 2.7 K as the temperature of space or of the gas in it.** Intergalactic gas is mostly much hotter. The value describes the radiation.
- **Assuming any redshifted radiation is a Planck spectrum.** Only one that was thermal to begin with remains so.
- **Confusing the dipole with structure in the early universe.** Its amplitude is some thirty times the rms of the other fluctuations, and is due mainly to our own motion.

## Connections

The page follows the photons released in [recombination](recombination.md). The neutrinos released earlier form a similar background at $1.95\unit{K}$, derived in *neutrino decoupling*. The number of photons per baryon is the $\eta$ that decides the outcome of *Big Bang nucleosynthesis*. That the night sky does shine, but in microwaves, completes the answer to [Olbers' paradox](../homogeneous-universe/olbers-paradox.md).
