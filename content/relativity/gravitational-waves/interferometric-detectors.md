---
id: relativity/gravitational-waves/interferometric-detectors
title: Interferometric gravitational-wave detectors
summary: Laser interferometers that measure the tiny strain produced by passing gravitational waves.
prerequisites: [relativity/gravitational-waves/linearized-gravity]
tags: [general-relativity, gravitational-waves, interferometry, ligo, shot-noise, strain]
aliases: [rivelatori interferometrici di onde gravitazionali, interferometri gravitazionali]
references:
  - title: Observation of Gravitational Waves from a Binary Black Hole Merger
    author: LIGO Scientific Collaboration and Virgo Collaboration
    url: https://arxiv.org/abs/1602.03837
    license: CC-BY-4.0
    note: Checked arm length, laser wavelength, 20 W, 700 W and 100 kW, factor 300, 40 kg masses, vacuum, suspension, shot noise above 150 Hz, and time, delay, strain and significance of GW150914.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A gravitational wave stretches distances in one direction and squeezes them in the other, by about one part in $10^{21}$ for the strong signals recorded so far. How can one measure this? Not with a ruler. The trick is to compare two perpendicular lengths using light. Split a laser beam, send the halves along two long arms at right angles, bring them back and let them interfere. If one arm becomes longer and the other shorter, the waves return out of step, and the brightness at the output changes.

This is a *Michelson interferometer*, with mirrors that hang freely so that they can follow the wave. The principle takes a few lines. The rest of the art consists in making the arms long, the light intense and everything else quiet.

## The response to a wave

Let the arms have length $L$ and lie along $x$ and $y$, with the beam splitter at the origin. The laser has wavelength $\lambda$ and angular frequency $\omega_0 = 2\pi c/\lambda$. A plus-polarized wave $h(t)$ arrives along $z$. We use the signature $(-,+,+,+)$ and the TT gauge of [linearized gravity](linearized-gravity.md):

$$
\dd s^2 = -c^2\dd t^2 + (1 + h)\,\dd x^2 + (1 - h)\,\dd y^2 + \dd z^2 .
$$

We assume that the mirrors move freely along the arms. They hang as pendulums, so this holds well above the pendulum frequency, about $1\unit{Hz}$. In this gauge free mirrors keep fixed coordinates. What changes is the travel time of the light. Light has $\dd s = 0$, so along $x$, to first order in $h$,

$$
c\,\dd t = \left(1 + \tfrac12h\right)|\dd x| .
$$

For the round trip that ends at time $t$, integrate this over a path of total length $2L$. In the small term we may use the undisturbed motion, $|\dd x| = c\,\dd t'$:

$$
t_x = \frac{2L}c + \frac12\int_{t-2L/c}^th(t')\,\dd t' .
$$

Along $y$ the sign of $h$ is reversed. The phase difference between the returning beams is $\omega_0(t_x - t_y)$:

$$
\Delta\varphi(t) = \omega_0\int_{t-2L/c}^th(t')\,\dd t' .
$$

**Slow waves.** If $h$ hardly changes during a round trip, the integral is $2Lh/c$, and

$$
\Delta\varphi = \frac{4\pi L}\lambda\,h .
$$

It is the phase produced if the arms differ by $\Delta L = hL$: one is longer by $\frac12hL$, the other shorter by the same amount.

**Fast waves.** For $h = h_0\cos\omega t$ the integral gives an amplitude smaller by the factor

$$
\left|\frac{\sin(\omega L/c)}{\omega L/c}\right| .
$$

If the light stays in the arm for a full period of the wave, $2L/c = 2\pi/\omega$, stretching and squeezing cancel. Longer arms help only up to about a quarter of the wavelength of the gravitational wave, where the round trip lasts half a period. At $150\unit{Hz}$ this is $500\unit{km}$.

## Which directions it hears

Let the wave come from the direction with polar angles $\theta$, $\phi$, measured from the vertical and from the $x$ arm. In general $\Delta L/L = \frac12(h_{xx} - h_{yy})$. Define the polarizations with respect to the unit vectors $\vers\theta$ and $\vers\phi$, so $h_{ij} = h_+(\hat\theta_i\hat\theta_j - \hat\phi_i\hat\phi_j) + h_\times(\hat\theta_i\hat\phi_j + \hat\phi_i\hat\theta_j)$. With $\vers\theta = (\cos\theta\cos\phi, \cos\theta\sin\phi, -\sin\theta)$ and $\vers\phi = (-\sin\phi, \cos\phi, 0)$,

$$
\frac{\Delta L}L = \tfrac12(1 + \cos^2\theta)\cos2\phi\;h_+ - \cos\theta\sin2\phi\;h_\times .
$$

The detector is most sensitive overhead and underfoot, since the Earth is transparent to the waves. It is deaf in four directions in the plane of the arms, at $45^\circ$ to them. It works more like an ear than like a telescope: it hears most of the sky at once and cannot tell where a sound comes from. The direction is found by comparing arrival times at distant sites.

## Making the signal larger

Advanced LIGO has two such instruments, in Hanford and Livingston in the United States, with $L = 4\unit{km}$ and $\lambda = 1064\unit{nm}$. For $h = 10^{-21}$,

$$
\Delta L = 4\times10^{-18}\unit{m},\qquad \Delta\varphi = 4.7\times10^{-11}\unit{rad} .
$$

![Left: simplified layout. Light enters through the recycling mirror R and is divided at the splitter S; each arm is a resonant cavity between two hanging mirrors, 4 km apart, and the light that differs between the arms leaves toward the photodetector. Right: computed phase per unit strain against the frequency of the wave, for simple 4 km arms (dashed) and for arms with resonant cavities of finesse 450 (solid). The cavities gain a factor of about 290 at low frequency; the gain falls above 42 Hz. The signal-recycling mirror, not included, widens the band](../../../figures/relativity/gravitational-waves/detector-layout-and-response.svg)

**Cavities in the arms.** A partly transparent mirror near the splitter turns each arm into a resonant cavity (a *Fabry-Perot*), in which light makes many round trips. At resonance the phase of the emerging light changes $(1 + r)/(1 - r)$ times faster than for a single round trip, if the inner mirror has amplitude reflectivity $r$ and the end mirror reflects everything. For $r$ close to 1 this is $2\mathcal F/\pi$, where $\mathcal F\approx\pi/(1 - r)$ is the *finesse*. With the design value $\mathcal F = 450$ the gain is $290$. The price is that light stored for longer averages the wave: the gain falls above $f_\text{c} = c/(4L\mathcal F) = 42\unit{Hz}$. A further mirror at the output, for *signal recycling*, broadens the band again.

**Working at the dark fringe.** The interferometer is held so that almost no light reaches the detector. The light then goes back toward the laser, and a mirror there returns it to the instrument: this is **power recycling**. In 2015, $20\unit{W}$ from the laser became $700\unit{W}$ on the splitter and $100\unit{kW}$ in each arm.

## Why so much light: shot noise

Light arrives as photons, at random. Suppose that $N$ photons hit the splitter during a measurement. If the total phase difference between the beams is $\varphi$, the output receives on average $n = N\sin^2(\varphi/2)$ of them. For laser light the count fluctuates by $\sqrt n = \sqrt N\,|\sin(\varphi/2)|$. A small change of phase changes $n$ by $N\sin(\varphi/2)\cos(\varphi/2)\,\delta\varphi$. The smallest change that stands out from the fluctuations is

$$
\delta\varphi = \frac{\sqrt n}{|\dd n/\dd\varphi|} = \frac1{\sqrt N\,|\cos(\varphi/2)|} \approx \frac1{\sqrt N}
$$

close to the dark fringe. To halve this error one needs four times as much light.

For continuous data one quotes the noise in a band of $1\unit{Hz}$. If $R$ photons arrive each second, a measurement lasting $\tau$ has $N = R\tau$ and corresponds to a bandwidth $1/(2\tau)$, so the noise is $\sqrt{2/R}$ in $\mathrm{rad/\sqrt{Hz}}$. With $700\unit{W}$, $R = P\lambda/(2\pi\hbar c) = 3.7\times10^{21}\unit{s^{-1}}$ and $\sqrt{2/R} = 2.3\times10^{-11}\unit{rad/\sqrt{Hz}}$. Dividing by $4\pi L/\lambda = 4.7\times10^{10}$ gives a strain noise of

$$
4.9\times10^{-22}\unit{/\sqrt{Hz}}\ \text{(simple arms)},\qquad 1.7\times10^{-24}\unit{/\sqrt{Hz}}\ \text{(with the cavity gain of 290)} .
$$

The second value holds for frequencies well below $f_\text{c}$ and an ideal instrument. The real detectors reached about $10^{-23}\unit{/\sqrt{Hz}}$ at $100\unit{Hz}$ in 2015.

## The other noises

- **Ground motion** dominates at low frequency. Above its own frequency $f_0$, a pendulum reduces the motion of its support by $(f_0/f)^2$. The mirrors hang from four stages in series, so the factor is about $(f_0/f)^8$, or $10^{-8}$ at $10\unit{Hz}$ if every stage has $f_0 = 1\unit{Hz}$. An active platform below adds more isolation.
- **Thermal noise** is the random vibration of the atoms in mirrors, coatings and fibres. Materials with very low internal friction concentrate it in narrow resonances.
- **Radiation pressure.** The photons that strike the mirrors at random also push them. This grows with the power, while shot noise falls, so for each frequency there is a best power. Heavy mirrors, $40\unit{kg}$ here, respond less. *Squeezed* light trades one of the two noises for the other.
- **Residual gas** makes the phase fluctuate. The beams run in tubes pumped to less than $1\unit{\mu Pa}$.

## Worked example: GW150914

On 14 September 2015 the two LIGO detectors recorded a signal which rose from $35$ to $150\unit{Hz}$ in about $0.2\unit{s}$, with a peak strain of $1.0\times10^{-21}$. It came from two merging black holes some $410\unit{Mpc}$ away.

**Displacement.** $4\times10^{-18}\unit{m}$, about $1/400$ of the size of a proton. With the factor 300 of the cavities quoted by the collaboration, the phase would be $1.4\times10^{-8}\unit{rad}$, two billionths of a fringe. This is an upper estimate: the peak came near $150\unit{Hz}$, above $f_\text{c}$, where the gain is lower.

**Direction.** The signal reached Livingston $6.9\unit{ms}$ before Hanford. Light takes $10\unit{ms}$ between the sites. For a plane wave whose direction of travel makes an angle $\alpha$ with the line from Livingston to Hanford, the delay is $10\unit{ms}\times\cos\alpha$, so $\alpha = \arccos0.69 = 46^\circ$. The source lies somewhere on a ring in the sky. A third detector, such as Virgo in Italy, reduces the ring to small regions.

**Confidence.** The same waveform appeared in both instruments within the time allowed. The collaboration estimated that noise would imitate such a pair less than once in $203\,000$ years.

## Checks and limiting cases

- **Dimensions.** $4\pi Lh/\lambda$ is a pure number. $R$ is in $\mathrm{s^{-1}}$, so $\sqrt{2/R}$ is in $\mathrm{s^{1/2}} = \mathrm{Hz^{-1/2}}$.
- **Slow limit.** For $\omega L/c\to0$ the factor $\sin(\omega L/c)/(\omega L/c)$ tends to 1.
- **Symmetric wave.** A wave from $\theta = 90^\circ$, $\phi = 45^\circ$ affects both arms equally, and the output does not change.

## Common mistakes

- **"The light is stretched together with the arm, so nothing can be seen."** Light already in the arm is stretched, but new crests enter all the time at the rate fixed by the laser. The detector compares arrival times, and these change.
- **"A shift smaller than an atom cannot be measured with rough mirrors."** The beam averages over a spot several centimetres wide, with an immense number of atoms. What matters is the mean position of the surface.
- **Expecting loudness to fall as $1/r^2$.** The instrument measures the amplitude, which falls as $1/r$. A detector twice as sensitive reaches twice as far and surveys eight times the volume, if sources are spread evenly.
- **Taking the instrument for a camera.** The output is a single function of time.

## Connections

The page turns the strain of [linearized gravity](linearized-gravity.md) into a phase. The *quadrupole formula* predicts the chirps that are searched for. *Michelson* and *Fabry-Perot interferometers* explain the optics, *squeezed states* the reduction of quantum noise. A planned detector in space, LISA, would have arms of millions of kilometres and listen to much slower waves.
