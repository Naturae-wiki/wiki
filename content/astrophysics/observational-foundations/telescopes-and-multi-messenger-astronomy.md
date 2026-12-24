---
id: astrophysics/observational-foundations/telescopes-and-multi-messenger-astronomy
title: Telescopes and multi-messenger astronomy
summary: Telescope optics and detectors across the electromagnetic spectrum, combined with neutrinos, cosmic rays and gravitational waves.
prerequisites: [astrophysics/observational-foundations/astronomical-spectroscopy]
tags: [astrophysics, telescopes, angular-resolution, detectors, multi-messenger, gravitational-waves]
aliases: [telescopi, astronomia multimessaggera, astronomia multi-messaggero]
references:
  - title: "Multi-messenger astronomy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Multi-messenger_astronomy"
    license: "CC-BY-SA-4.0"
    note: "The four messengers; neutrinos of SN 1987A hours before the light; GW170817 with gamma rays 1.7 s later; IceCube neutrino of about 290 TeV on 22 September 2017 and TXS 0506+056."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

People often think that a telescope is there to magnify. Its two real tasks are others: to *collect* light, because the sources are faint, and to *separate* directions, because they are small on the sky. For more than three centuries after Galileo this meant almost entirely visible light. Then radio dishes, satellites for X-rays and gamma rays, and infrared cameras opened the rest of the spectrum. Today some instruments register no light at all. They catch neutrinos, fast nuclei, or tremors of space itself. Each messenger leaves the source from a different place and tells a different part of the story. Using them together is **multi-messenger astronomy**.

## Collecting light

A mirror of diameter $D$ gathers light in proportion to its area, $\pi D^2/4$. Compared with the pupil of a dark-adapted eye, $7\unit{mm}$ wide, an $8\unit m$ mirror collects $(8/0.007)^2 = 1.3\times10^6$ times more. In [magnitudes](magnitudes.md) that is a gain of $2.5\log_{10}(1.3\times10^6) = 15.3$, and long exposures add more.

Large telescopes use mirrors, not lenses. A mirror sends all colours to the same focus, can be supported from behind, and needs only one perfect surface. In a mirror of focal length $f$, two stars separated by a small angle $\theta$ (in radians) form images $s = f\theta$ apart. With $f = 100\unit m$, one millimetre on the detector corresponds to $10^{-5}$ radians, or $2.1$ arcseconds.

**How long must one look?** Light arrives as single photons, at random times. If on average $N$ are counted, the statistical spread is $\sqrt N$. Suppose that the star gives $S$ counts per second and the sky behind it $B$, and that the mean sky level is known from neighbouring pixels. After a time $t$ the signal is $St$ and the noise $\sqrt{(S+B)t}$, so

$$
\frac{\text{signal}}{\text{noise}} = \frac{S\sqrt t}{\sqrt{S+B}}\quad\Longrightarrow\quad t = \left(\frac{\text{signal}}{\text{noise}}\right)^2\frac{S+B}{S^2} .
$$

**Example.** In the visual band a star of magnitude $0$ sends about $8.8\times10^9$ photons per second through each square metre. A star of magnitude $25$ is $10^{10}$ times fainter. An $8\unit m$ mirror ($50\unit{m^2}$) with 30 percent of the light finally detected gives $S = 13$ per second. Let the dark sky have magnitude $21.5$ per square arcsecond, and let the blurred star cover half a square arcsecond: $B = 170$ per second, much more than the star. A signal ten times the noise then takes $t = 100\times180/13.3^2\approx100\unit s$. Because $B\gg S$, a star ten times fainter needs a hundred times longer.

## Separating directions

Light is a wave, and a round opening of diameter $D$ spreads it. By the usual criterion two stars are just separated at the angle

$$
\theta_\text{min} = 1.22\,\frac{\lambda}{D}
$$

(in radians), derived under *resolving power*. The figure shows what this means for real instruments.

![Left: smallest resolvable angle for telescopes of different size, computed from the diffraction formula. A blur of 0.7 arcseconds, typical of the air, is shown dashed. Networks of radio dishes many kilometres apart beat single mirrors. Right: what happens on the way to light, cosmic rays, neutrinos and gravitational waves](../../../figures/astrophysics/observational-foundations/resolution-and-messengers.svg)

At $550\unit{nm}$ an $8\unit m$ mirror could resolve $0.017$ arcseconds. From the ground it does not, because moving air of uneven temperature smears the image to somewhat less than an arcsecond (*seeing*). There are two remedies. One can go above the air, as the Hubble telescope did with a mirror of only $2.4\unit m$ and $0.06$ arcseconds. Or one can measure the distortion hundreds of times per second and cancel it with a flexible mirror: **adaptive optics**, which works best in the infrared.

**Interferometers.** Two telescopes a distance $b$ apart can be joined to work as parts of one mirror of diameter $b$. A wave from a direction at an angle $\theta$ to the perpendicular of the line joining them reaches one of them later by a path $b\sin\theta$. The signals are in step when this is a whole number of wavelengths, so near the perpendicular the combined response repeats after an angle $\lambda/b$, and details of that size can be told apart. Many pairs with different $b$ let one compute an image. Resolution depends on the separation, but the light collected only on the area of the dishes. Radio waves can be recorded together with the time and combined later, so $b$ can reach the size of the Earth: at $1.3\unit{mm}$, $\lambda/D$ is then about $2\times10^{-5}$ arcseconds. The image of the black hole in M87 was made in this way.

**Why it matters for sensitivity.** If the star's image is as sharp as diffraction allows, the patch of sky under it has an area proportional to $(\lambda/D)^2$. The sky background $B\propto D^2\cdot D^{-2}$ no longer grows with the mirror, while $S\propto D^2$. For faint stars $t\propto B/S^2\propto D^{-4}$. Doubling the mirror saves a factor of 16.

## One sky, many telescopes

The air passes visible light, parts of the near infrared, and radio waves between roughly a centimetre and ten metres. Most of the rest must be observed from space or from high, dry places.

| Band | How it is collected | What it shows |
|---|---|---|
| radio | metal dishes; the surface must be true to about $\lambda/20$ | cold hydrogen, pulsars, jets |
| infrared | cooled mirrors and detectors | dust, young stars, distant galaxies |
| visible, near ultraviolet | polished mirrors | stars, hot gas |
| X-rays | nested mirrors struck at grazing angles of about a degree | gas at millions of kelvin, *accretion* |
| gamma rays | particle trackers in orbit; from the ground, flashes of Cherenkov light in the air | jets, exploding stars |

X-rays would enter an ordinary mirror instead of being reflected. They are reflected only when they almost skim along the surface. At infrared wavelengths a warm telescope glows itself, so it must be cold: the James Webb telescope hides behind a sunshield.

**Detectors.** In a silicon chip (CCD or CMOS) a photon frees an electron, and the charge in each pixel is counted. Good chips register about 90 percent of the photons at the best wavelengths, a photographic plate a few percent at most. In the infrared, semiconductors with a smaller energy gap serve. In X-rays one photon frees many electrons, in proportion to its energy, so the camera is a [spectrograph](astronomical-spectroscopy.md) at the same time.

## Messengers without light

**Cosmic rays** are protons and nuclei, some with energies above $10^{20}\unit{eV}$. They are matter from the sources, but they are charged. In a magnetic field $B$ across its path a particle of charge $e$ and energy $E\gg mc^2$ moves on a circle of radius

$$
r = \frac{E}{ecB} .
$$

In the galactic field of about $0.3\unit{nT}$ this is $0.4\unit{pc}$ at $10^{15}\unit{eV}$: the direction is completely lost. At $10^{20}\unit{eV}$ it is $36\unit{kpc}$, larger than the Galaxy's disk, and arrival directions begin to mean something. (Nuclei with more charge bend more.)

**Neutrinos** have no charge and hardly interact, so they come straight from the core of a dying star or from a jet. The price is that almost all pass through the detector too. At $10^{15}\unit{eV}$ the cross-section per nucleon is of order $10^{-37}\unit{m^2}$. A kilometre of ice holds $5.5\times10^{32}$ nucleons per square metre, so about one neutrino in $20\,000$ reacts. This is why the *IceCube* detector fills a cubic kilometre.

**Gravitational waves** stretch and squeeze distances by a fraction $h$, the *strain*, as they pass. For $h = 10^{-21}$ the lengths of two perpendicular arms of $4\unit{km}$ come to differ by at most $4\times10^{-18}\unit m$, less than a hundredth of the size of a proton. Laser interferometers such as LIGO and Virgo measure this. The waves come from the bulk motion of great masses and are practically not absorbed. An important difference from light is that the detector senses the *amplitude*, which falls as $1/r$, and not the energy, which falls as $1/r^2$. Double the sensitivity, and the reach doubles. The volume surveyed grows eightfold.

**Finding the direction.** One gravitational-wave detector hears nearly the whole sky and hardly knows where a signal comes from. Two of them a distance $b$ apart receive it with a time difference $\Delta t$, and

$$
\cos\theta = \frac{c\,\Delta t}{b},
$$

where $\theta$ is the angle between the source and the line joining the detectors. This fixes a circle on the sky. For $b = 3000\unit{km}$ the greatest delay is $10\unit{ms}$. An error $\delta t = 0.1\unit{ms}$ gives a ring of half-width $\delta\theta = c\,\delta t/(b\sin\theta)\approx0.6^\circ$ for $\theta$ near $90^\circ$. A third detector reduces the ring to one or two patches, and optical telescopes search those.

## Three meetings of messengers

- **SN 1987A.** On 23 February 1987 three detectors registered about two dozen neutrinos within 13 seconds, two to three hours before the light of a supernova was seen in the Large Magellanic Cloud. The neutrinos came from the collapsing core; the light had to wait for the shock to reach the surface.
- **GW170817.** On 17 August 2017 LIGO and Virgo recorded two merging neutron stars about $40\unit{Mpc}$ away. A short burst of gamma rays followed $1.7\unit s$ later, and within half a day telescopes found a new point of light in a galaxy, whose spectrum showed freshly made heavy elements. The waves gave the masses and the distance, the gamma rays the jet, the light the chemistry. The journey lasted 130 million years, $4\times10^{15}\unit s$. So light and gravitational waves have the same speed to within a few parts in $10^{15}$, allowing for an unknown delay of some seconds at the source.
- **TXS 0506+056.** On 22 September 2017 IceCube caught a neutrino of about $290\unit{TeV}$ and sent out an alert. Its direction agreed with a blazar that was flaring in gamma rays. The chance of a coincidence was small but not negligible, about three standard deviations, so this is strong evidence rather than proof.

Such work depends on speed. Automatic alerts now reach observatories within minutes or less.

## Checks, common mistakes and limits

- **Dimensions.** $E/(ecB)$: $\mathrm{J/(C\cdot m\,s^{-1}\cdot T)} = \mathrm m$, since $1\unit T = 1\unit{J\,s/(C\,m^2)}$. For $B\to0$, $r\to\infty$: a straight path.
- **"More magnification shows more."** Beyond the limit set by diffraction or the air, one only enlarges the blur.
- **"Bigger baseline, fainter sources."** No. A sparse network of dishes has sharp vision but little area, and misses smooth, extended light.
- **"The neutrinos of 1987 outran light."** They started earlier.
- **"One observatory for each source."** A single band can mislead: dust makes a brilliant young star invisible to the eye and bright in the infrared.
- **Limits.** The formula for $t$ leaves out the noise of the detector itself and errors in the sky level, which dominate very short and very long exposures respectively.

## Connections

The page describes the instruments behind [astronomical spectroscopy](astronomical-spectroscopy.md) and [magnitudes](magnitudes.md). *Resolving power* and *optical instruments* treat the optics in detail. The other messengers have pages of their own: *cosmic rays*, *astrophysical neutrinos*, *gravitational waves* and *interferometric gravitational-wave detectors*. *Gamma-ray bursts* returns to the event of August 2017.
