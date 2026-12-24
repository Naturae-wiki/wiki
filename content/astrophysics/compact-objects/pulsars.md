---
id: astrophysics/compact-objects/pulsars
title: Pulsars
summary: Rapidly rotating magnetized neutron stars that emit beams of radiation observed as periodic pulses.
prerequisites: [astrophysics/compact-objects/neutron-stars]
tags: [astrophysics, compact-objects, neutron-stars, magnetic-dipole-radiation, spin-down, dispersion-measure]
aliases: [pulsar, stelle pulsanti radio]
references:
  - title: Pulsar
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pulsar
    license: CC-BY-SA-4.0
    note: Checked the history (Bell 1967, Pacini, Gold, Crab 1968, Hulse-Taylor 1974, Backer 1982, planets 1992), extreme periods, the three power sources and turn-off after 10-100 million years.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A lighthouse does not flash. Its lamp shines all the time and turns, and a sailor sees a flash whenever the beam sweeps past. A **pulsar** works in the same way: a [neutron star](neutron-stars.md) with a strong magnetic field sends out beams of radiation along its magnetic axis, and since this axis is tilted from the rotation axis, the beams sweep round the sky once per turn. If one of them crosses the Earth, a radio telescope records a pulse per turn, as regular as a good clock. Nothing on the star needs to pulsate. The regularity comes from the enormous inertia of a rotating body heavier than the Sun, and because it is so good, tiny changes in the arrival times can be measured. From them we learn how pulsars slow down, how strong their fields are, and even how gravity works.

## Discovery, and why it must be a neutron star

In 1967 Jocelyn Bell, a student of Antony Hewish in Cambridge, noticed in her radio records a signal that repeated every $1.337\unit s$. It was so regular that the source got the joking nickname LGM-1, for "little green men". A second source soon ended that idea. The object is now called PSR B1919+21.

What can keep such time? Consider rotation. Matter at the equator of a sphere of mass $M$, radius $R$ and period $P$ stays bound only if gravity can supply the centripetal acceleration, $4\pi^2R/P^2\le GM/R^2$. Substituting $M = \tfrac43\pi R^3\bar\rho$, the radius cancels:

$$
\bar\rho\ \ge\ \frac{3\pi}{GP^2} .
$$

(The estimate is Newtonian and ignores flattening.) A period alone gives a minimum mean density $\bar\rho$. For $P = 1.337\unit s$ it is $7.9\times10^{10}\unit{kg/m^3}$, possible for a very dense white dwarf. But the pulsar in the Crab Nebula, found in 1968, has $P = 33\unit{ms}$ and requires $1.3\times10^{14}\unit{kg/m^3}$, denser than any stable white dwarf can be. Vibrations of a neutron star would be too fast, with periods of a few milliseconds or less. The orbit of two bodies fails too: as it loses energy its period gets *shorter*, while pulsars were seen to slow down. A rotating neutron star, the model proposed by Franco Pacini and Thomas Gold, fits everything.

## Losing energy: the magnetic dipole model

A rotating body of moment of inertia $I$ (in $\mathrm{kg\,m^2}$) and angular velocity $\Omega = 2\pi/P$ has the kinetic energy $E = \tfrac12I\Omega^2$. If the period grows at the rate $\dot P$ (a pure number, seconds per second), then $\dot\Omega = -2\pi\dot P/P^2$ and the power lost is

$$
\dot E_\text{loss} = -I\Omega\dot\Omega = \frac{4\pi^2I\dot P}{P^3} .
$$

This follows from mechanics alone. Where does the energy go? In the simplest model the star is a magnet in empty space. A magnetic dipole moment $m$ (in $\mathrm{A\,m^2}$) that rotates at an angle $\alpha$ from its axis radiates electromagnetic waves of frequency $\Omega/2\pi$, just as an oscillating electric dipole does. We take the result from electrodynamics:

$$
\dot E_\text{loss} = \frac{\mu_0m^2\sin^2\alpha}{6\pi c^3}\,\Omega^4 ,\qquad m = \frac{2\pi B_pR^3}{\mu_0},
$$

where $B_p$ is the field at the magnetic pole of a star of radius $R$, $\mu_0$ the vacuum permeability and $c$ the speed of light. Set $\alpha = 90^\circ$ and equate the two powers, with $\Omega = 2\pi/P$:

$$
\frac{4\pi^2I\dot P}{P^3} = \frac{2\pi B_p^2R^6}{3\mu_0c^3}\,\frac{16\pi^4}{P^4}
\quad\Longrightarrow\quad
B_p = \sqrt{\frac{3\mu_0c^3I}{8\pi^3R^6}}\;\sqrt{P\dot P} .
$$

With the customary round values $I = 10^{38}\unit{kg\,m^2}$ and $R = 10\unit{km}$ the coefficient is $6.4\times10^{15}\unit T$, with $P$ in seconds. (Papers often quote the field at the *equator*, half as large.) Two numbers read from a clock give the magnetic field of a star thousands of light-years away.

**Age.** The result says that $P\dot P$ is constant, if $B_p$, $I$ and $\alpha$ are. Call the constant $\kappa$ and integrate $P\,\dd P = \kappa\,\dd t$ from birth, with period $P_0$, to the present age $t$: $\tfrac12(P^2-P_0^2) = \kappa t = P\dot P\,t$. So

$$
t = \frac{P}{2\dot P}\left(1-\frac{P_0^2}{P^2}\right)\le\tau_c\equiv\frac{P}{2\dot P} .
$$

The **characteristic age** $\tau_c$ is the true age only if the star was born rotating much faster than now.

## Worked example: the Crab pulsar

Take $P = 33.4\unit{ms}$ and $\dot P = 4.2\times10^{-13}$. The period grows by $36\unit{ns}$ per day.

- **Energy.** $E = \tfrac12I\Omega^2 = 1.8\times10^{42}\unit J$, and $\dot E_\text{loss} = 4\pi^2\times10^{38}\times4.2\times10^{-13}/(0.0334)^3 = 4.5\times10^{31}\unit W$, over $10^5$ times the power of the Sun. The surrounding nebula shines with a power of the same order, from electrons that radiate by the *synchrotron* process and would fade without fresh supply. The slowing pulsar is the engine that feeds it. Only a small part of the power is in the pulses.
- **Field.** $B_p = 6.4\times10^{15}\sqrt{0.0334\times4.2\times10^{-13}} = 7.6\times10^8\unit T$.
- **Age.** $\tau_c = 0.0334/(8.4\times10^{-13}) = 4.0\times10^{10}\unit s = 1260$ years. The star was born in the supernova that Chinese astronomers recorded in 1054, so its true age is about 970 years. In the model this difference tells the period at birth: with $t/\tau_c = 0.77$, $P_0 = P\sqrt{1-0.77} = 16\unit{ms}$.

![Left: a neutron star, not to scale, with its magnetic axis tilted from the rotation axis; the two beams sweep a cone. Right: period and slowing rate of six pulsars. Dashed lines join points of equal polar field, dotted lines points of equal characteristic age. Ordinary pulsars are at the upper middle, recycled ones at the lower left, a magnetar at the top right](../../../figures/astrophysics/compact-objects/pulsar-beam-and-spin-down.svg)

## The life of a pulsar

The diagram of $\dot P$ against $P$ plays the role that the Hertzsprung–Russell diagram plays for stars. A young pulsar starts at the upper left with a short period and rapid slowing. If its field stays constant it slides along a dashed line, down and to the right.

**Turning off.** The radio beams are thought to need electron–positron pairs, created near the magnetic poles by the huge electric field that rotation induces. Slow rotation gives too small a voltage. After some 10 to 100 million years most pulsars go silent. The limit is not sharp: one radio pulsar with a period of $76\unit s$ is known, a puzzle for the models.

**Recycling.** A silent neutron star with a companion can receive gas from it. The gas arrives with angular momentum and spins the star up, to periods of milliseconds. The first **millisecond pulsar**, B1937+21, with $1.6\unit{ms}$, was found in 1982. The record is $1.4\unit{ms}$. These stars have weak fields, near $10^4$ to $10^5\unit T$, and so slow down extremely little.

**Other sources of power.** In most pulsars rotation pays. In X-ray pulsars, *accretion* does. In **magnetars** the field itself, up to $10^{11}\unit T$, decays and heats the star.

**Glitches.** Now and then a pulsar suddenly speeds up by a small fraction. A likely cause is the superfluid neutron liquid inside, which lags behind the slowing crust and at times passes angular momentum to it all at once.

## Pulses as probes

**Counting electrons.** Radio waves of frequency $\nu$ travel through interstellar plasma with the group velocity $v_g = c\sqrt{1-\nu_p^2/\nu^2}\approx c\,(1-\nu_p^2/2\nu^2)$. Here $\nu_p$ is the plasma frequency, with $\nu_p^2 = n_ee^2/(4\pi^2\varepsilon_0m_e)$ for $n_e$ electrons per unit volume, and $\nu\gg\nu_p$. The delay with respect to light in vacuum is

$$
\Delta t = \int\left(\frac1{v_g}-\frac1c\right)\dd\ell\approx\int\frac{\nu_p^2}{2c\nu^2}\,\dd\ell
= \frac{e^2}{8\pi^2\varepsilon_0m_ec}\,\frac{\mathrm{DM}}{\nu^2},\qquad \mathrm{DM} = \int n_e\,\dd\ell .
$$

DM is the **dispersion measure**, the number of electrons per unit area along the path, quoted in $\mathrm{pc\,cm^{-3}}$. In numbers, $\Delta t = 4.15\unit{ms}\times\mathrm{DM}/\nu^2$ with $\nu$ in gigahertz. For the Crab pulsar $\mathrm{DM}\approx57$, so a pulse at $0.4\unit{GHz}$ arrives $1.36\unit s$ after the same pulse at $1.4\unit{GHz}$, forty turns later. With an assumed mean density of $0.03\unit{cm^{-3}}$ the distance is $57/0.03 = 1900\unit{pc}$, close to the $2\unit{kpc}$ usually adopted.

**Testing gravity.** In 1974 Russell Hulse and Joseph Taylor found a pulsar in a tight orbit with another neutron star. The orbit shrinks just as general relativity predicts for the emission of gravitational waves, the first evidence that such waves exist. Millisecond pulsars spread over the sky now serve as detectors of very long gravitational waves (*pulsar timing arrays*). In 1992 the first planets outside the Solar System were found from the small shifts they cause in the pulses of B1257+12.

## Checks, common mistakes and limits

- **Dimensions.** $\mu_0m^2\Omega^4/c^3$: with $m\sim BR^3/\mu_0$ it is $(B^2/\mu_0)\,R^6\Omega^4/c^3$, an energy density times $\mathrm{m^6\,s^{-4}/(m^3\,s^{-3})}$, that is, $\mathrm{J/s}$.
- **Limits.** For $\alpha = 0$ the vacuum dipole does not change in time and radiates nothing. Such a star would also show no pulses.
- **"The star pulsates."** It rotates. The name is a relic of the first guesses.
- **"The dipole radiation is what we see."** Its frequency is only $30\unit{Hz}$ for the Crab, and such waves cannot cross the interstellar plasma, whose $\nu_p$ is above $1\unit{kHz}$. The radio beam is a different process, carrying little energy and still not fully understood.
- **Trusting $\tau_c$ and $B_p$ too much.** A real pulsar is surrounded by plasma, not vacuum, and even an aligned one loses energy. If $\dot\Omega\propto-\Omega^n$, the dipole model gives $n = 3$. Measured *braking indices* are mostly smaller, about $2.5$ for the Crab.
- **We see only some of them.** The beams of most pulsars miss the Earth.

## Connections

The masses, radii and maximum rotation used here come from [neutron stars](neutron-stars.md). The nebulae powered by pulsars shine by *synchrotron emission*, X-ray pulsars by *accretion*, and pairs of neutron stars end in mergers seen as *gamma-ray bursts* and gravitational waves.
