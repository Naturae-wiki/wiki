---
id: solar-physics/solar-activity-and-heliosphere/solar-radio-bursts
title: Solar radio bursts
summary: The types of radio bursts from the Sun and the plasma emission and gyrosynchrotron processes that produce them.
prerequisites: [solar-physics/solar-activity-and-heliosphere/solar-flares, plasma-physics/basic-concepts/plasma-frequency]
tags: [solar-physics, radio-astronomy, plasma-emission, gyrosynchrotron, space-weather]
aliases: [burst radio solari, lampi radio solari, radioemissione solare]
references:
  - title: "Multiwavelength Multipoint Observations of the October 28, 2021 Type III Radio Burst"
    author: J. C. Martinez Oliveros, V. Krupar, T. Ervin et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13076416/
    license: CC-BY-4.0
    note: Checked beam energies and speeds, the duration of type II, the bump-on-tail step, and the speeds 0.213c and 0.402c for the two readings of one burst.
  - title: "Fundamental-harmonic pairs of interplanetary type III radio bursts"
    author: I. C. Jebaraj, V. Krasnoselskikh, M. Pulupa, J. Magdalenic, S. D. Bale
    url: https://arxiv.org/abs/2309.05763
    license: CC-BY-SA-4.0
    note: Checked the two-step plasma emission, the share of fundamental-harmonic pairs seen by Parker Solar Probe, and their polarization.
  - title: "Solar Energetic Particle Events and Radio Bursts"
    author: N. Gopalswamy
    url: https://arxiv.org/abs/2410.08690
    license: CC-BY-4.0
    note: Checked the 150 MHz starting frequency of type II at 1.5 solar radii, the CME speeds, type III storms and type IV from post-eruption arcades.
  - title: "Frequency-time-resolved Imaging Spectroscopy of Fine Structures in a Solar Radio Noise Storm"
    author: D. L. Clarkson, E. P. Kontar
    url: https://arxiv.org/abs/2605.31450
    license: CC-BY-4.0
    note: Checked type I bursts and noise storms, their duration, bandwidth, polarization, and uncertain origin.
  - title: "Three-dimensional mapping of coronal magnetic field and plasma parameters in a solar flare"
    author: T. Kaltman, S. Yu, G. D. Fleishman, D. F. Ryan
    url: https://arxiv.org/abs/2602.11853
    license: CC-BY-4.0
    note: Checked gyrosynchrotron imaging of a flare at 1 to 18 GHz and coronal fields of several hundred gauss.
  - title: "Coronal Diagnostics of Solar Type-III Radio Bursts Using LOFAR and PSP Observations"
    author: M. Nedal, K. Kozarev, P. Zhang, P. Zucca
    url: https://arxiv.org/abs/2310.02677
    license: CC-BY-4.0
    note: Checked that type III bursts are common, that frequencies below about 10 MHz need spacecraft and that beams can travel beyond 1 au.
  - title: "Type II and moving type IV radio bursts associated with solar flares detected by XSM on board Chandrayaan-2"
    author: A. Potdar, A. Kumari
    url: https://arxiv.org/abs/2612.03278
    license: CC-BY-4.0
    note: Checked the history of the classification and the debated emission mechanism of moving type IV bursts.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Tune a radio receiver through the metre wavelengths during a solar flare, and the noise may jump by orders of magnitude, first at high frequencies and then, within seconds, at lower and lower ones. Something is running outwards through the corona and making each layer ring at its own pitch. That is the picture to keep for most **solar radio bursts**: the frequency tells the density of the layer, and the rate at which the frequency falls tells the speed of the traveller. At centimetre wavelengths a second process takes over, in which electrons spiralling in the magnetic field do the radiating.

## The types in a dynamic spectrum

The basic record is the **dynamic spectrum**, the intensity as a function of time and frequency. Types I, II and III were distinguished by their appearance in it around 1950, and IV and V were added later. The numbers are labels in order of naming, not a scale of strength.

| Type | Appearance | Usual interpretation |
|---|---|---|
| I | very many bursts, often shorter than a second, on a continuum; a *noise storm* lasts hours to days | trapped electrons above large sunspot groups; details uncertain |
| II | slow drift to lower frequency over 5 to 30 minutes, often in two bands | electrons accelerated at a shock |
| III | fast drift, seconds in the corona | beam of electrons on open field lines |
| IV | broad continuum, tens of minutes or longer | electrons trapped in loops or in ejected plasma |
| V | short continuum, about a minute, after some type III bursts | electrons of the same event that linger |

Type III bursts are very common. Large groups accompany [flares](solar-flares.md), but type III *storms* occur without them, with small bursts in rapid succession for days.

![Schematic dynamic spectrum with computed tracks for types II and III. The corona is isothermal at 1.5 million kelvin; a beam at one fifth of the speed of light crosses the band in under a minute (a), while a shock at 1500 km/s takes over 20 minutes (b). Types IV and V are sketched by hand. Type I storms, which need no flare, are not shown.](../../../figures/solar-physics/solar-activity-and-heliosphere/solar-radio-burst-dynamic-spectrum.svg)

## Plasma emission: how a beam makes radio waves

A plasma has a natural frequency of oscillation, the [plasma frequency](../../plasma-physics/basic-concepts/plasma-frequency.md)

$$
f_p = 8.98\unit{Hz}\,\sqrt{\frac{n_e}{1\unit{m^{-3}}}},
$$

with $n_e$ the electron density. **Plasma emission** excites it and turns the result into radio waves in two steps.

*Step one.* Electrons released together do not stay together: the fast ones run ahead. At some distance from the source there are, for a while, more electrons at a high speed than at slightly lower speeds, a bump on the tail of the velocity distribution. Electrostatic waves of the plasma, [Langmuir waves](../../plasma-physics/waves-and-instabilities/langmuir-waves.md), with phase speed just below the bump meet more electrons that are faster than the wave, and lose energy to it, than slower ones, which gain energy from it. The waves therefore grow, at a frequency very close to $f_p$.

*Step two.* Langmuir waves cannot leave the plasma. Some of their energy is converted into electromagnetic waves. When a Langmuir wave scatters on slow density fluctuations of the ions, the frequency hardly changes and radiation appears near $f_p$, the **fundamental**. When two Langmuir waves merge, their frequencies add and radiation appears near $2f_p$, the **harmonic**.

A wave of frequency $f$ propagates only where $f>f_p$. The emission can travel outwards, to lower density, but not inwards, so low frequencies must come from high layers. The two bands of type II, and many type III bursts, are the fundamental and harmonic. In a Parker Solar Probe study between 70 and 80 percent of the type III bursts were such pairs, with the fundamental the more strongly circularly polarized.

The process is *coherent*: electrons act together through the waves, not one by one. This is why a beam with a tiny share of the corona's electrons can outshine the whole quiet Sun.

## From frequency drift to speed

If the source moves radially at speed $v$ and the frequency is proportional to $\sqrt{n_e}$, then

$$
\frac{\dd f}{\dd t} = \frac{\dd f}{\dd n_e}\,\frac{\dd n_e}{\dd r}\,v = \frac{f}{2n_e}\,\frac{\dd n_e}{\dd r}\,v = -\frac{f\,v}{2H},\qquad H = -\frac{n_e}{\dd n_e/\dd r}.
$$

Here $H$ is the *density scale height*. Both sides are in hertz per second. Solving for the speed gives $v = 2H\,|\dd f/\dd t|/f$.

For an isothermal corona in hydrostatic equilibrium $H = k_BT/(\mu m_p g)$, with $\mu\approx0.6$ the mean particle mass in proton masses. At $T = 1.5\times10^{6}\unit K$ and surface gravity $g = 274\unit{m/s^2}$ this is $7.5\times10^{7}\unit m$. Gravity falls as $1/r^2$, so $H$ grows as $r^2$.

## Worked example: a beam and a shock at 150 MHz

A fundamental at $150\unit{MHz}$ needs $n_e = (150\times10^{6}/8.98)^2 = 2.8\times10^{14}\unit{m^{-3}}$, which is typical of a distance of $1.5$ solar radii from the Sun's centre. There the scale height is $H = 1.5^2\times7.5\times10^{7} = 1.7\times10^{8}\unit m$.

**Type III.** For an electron beam at $v = 0.2\,c = 6.0\times10^{7}\unit{m/s}$,

$$
\frac{\dd f}{\dd t} = -\frac{150\unit{MHz}\times6.0\times10^{7}}{2\times1.7\times10^{8}} = -26\unit{MHz/s}.
$$

The kinetic energy of such an electron is $(\gamma-1)m_ec^2 = 0.0206\times511\unit{keV} = 10.5\unit{keV}$, within the 5 to 30 keV typical of type III beams.

**Type II.** For a shock at $1000\unit{km/s}$ the same formula gives $-0.44\unit{MHz/s}$, sixty times slower. The drift alone distinguishes the two.

**The harmonic trap.** Suppose the emission was really the harmonic. The ratio $|\dd f/\dd t|/f$ is unchanged, but the source lies where $f_p$ is $75\unit{MHz}$, higher up, where $H$ is larger, so the true speed is higher. Far from the Sun the effect is simple. In a wind of constant speed $n_e\propto r^{-2}$, hence $f\propto1/r$, $H = r/2$ and $v = r\,|\dd f/\dd t|/f$. Halving $f_p$ doubles $r$ and so doubles $v$. Observers of the burst of 28 October 2021 found $0.213\,c$ with the fundamental and $0.402\,c$ with the harmonic, a ratio of $1.9$, using a more detailed density model.

## Type II bursts and shocks

A shock forms where an ejection outruns the fast magnetosonic waves of the corona. Electrons accelerated at the front drive Langmuir waves as a beam does. Type II bursts typically start near $150\unit{MHz}$, and some continue to tens of kilohertz as the shock crosses interplanetary space. The longer the range, the more energetic the driver: the [coronal mass ejections](coronal-mass-ejections.md) behind bursts confined to metre waves average about $600\unit{km/s}$, those with emission from metre to kilometre waves about $1500\unit{km/s}$.

Frequencies below about $10\unit{MHz}$ do not reach the ground, since they lie below the plasma frequency of the ionosphere, and are recorded by spacecraft. With $5\times10^{6}$ electrons per cubic metre, a common value in the solar wind near Earth, $f_p$ is $20\unit{kHz}$. A burst that has drifted so low has its source about as far out as we are.

## Gyrosynchrotron emission

In a flaring loop many electrons are trapped by the magnetic field $B$ and circle at the gyrofrequency $f_B = eB/(2\pi m_e) = 28\unit{GHz}\times(B/1\unit T)$. A slow electron radiates almost entirely at $f_B$. At energies from tens of keV to a few MeV its radiation is beamed forward and arrives in pulses, so the spectrum contains many harmonics of $f_B$, which blur into a continuum. This is **gyrosynchrotron** emission, the mildly relativistic relative of [synchrotron emission](../../astrophysics/radiative-processes/astrophysical-synchrotron-emission.md).

Fields of several hundred gauss have been derived for flaring loops. With $B = 0.05\unit T$ (500 gauss), $f_B = 1.4\unit{GHz}$ and the tenth harmonic is at $14\unit{GHz}$: microwaves. The emission is *incoherent*, each electron radiating on its own. At low frequencies the source is opaque to its own radiation and the spectrum rises; at high frequencies it is transparent and falls with a slope set by the energy distribution of the electrons. The position of the peak and the slopes thus yield the field and the electron population, which arrays observing from 1 to 18 GHz map across a flare.

Type IV bursts are where the mechanisms meet. Some are attributed to gyrosynchrotron emission, others to plasma emission or to a cyclotron maser, and for the moving kind the question is still debated.

## Common mistakes

- **Reading the frequency as a photon energy or a temperature.** In plasma emission it measures density.
- **"A drifting burst is Doppler shifted."** The source moves to layers of lower $f_p$. A Doppler shift would be far smaller for a shock.
- **Forgetting the density model.** A speed from drift is only as good as the assumed $n_e(r)$ and the choice between fundamental and harmonic.
- **"No type II burst, no ejection."** Many ejections are too slow to drive a shock.

## Connections

The page rests on the plasma frequency and on the electrons accelerated in flares. Type III bursts mark open field lines along which particles escape, and type II bursts mark shocks; both are clues to the origin of *solar energetic particles*. Strong bursts can also disturb radio systems directly, a topic of *space weather*.
