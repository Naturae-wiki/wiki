---
id: optics/coherence/intensity-interferometry
title: Intensity interferometry
summary: The Hanbury Brown-Twiss technique, measuring correlations of intensities rather than fields.
prerequisites: [optics/coherence/spatial-coherence]
tags: [optics, coherence, intensity-correlations, hanbury-brown-twiss, stellar-diameters, interferometry]
aliases: [interferometria di intensità, effetto Hanbury Brown e Twiss]
references:
  - title: Narrabri Stellar Intensity Interferometer
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Narrabri_Stellar_Intensity_Interferometer
    license: CC-BY-SA-4.0
    note: Checked the years of operation (1963 to 1974), the separations from 10 to 188 m and the 32 angular diameters measured.
  - title: Hanbury Brown and Twiss effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hanbury_Brown_and_Twiss_effect
    license: CC-BY-SA-4.0
    note: Checked the proposal for radio astronomy (1954), the laboratory test with a mercury lamp and the measurement on Sirius (1956), the objections raised, and the classical wave explanation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To measure the angular size of a star with Young's fringes, light from two distant mirrors must be brought together with its phases intact. Every mirror, support and column of air between them must be stable to a fraction of a wavelength. Robert Hanbury Brown and Richard Twiss found a way around this. Do not combine the light at all. Put a detector at each of the two places, turn the light into two electric currents on the spot, send the currents along cables, and ask whether they *fluctuate together*.

They do, if the two places are close enough, because the light of a star or a lamp is not steady. It is the sum of the waves of countless independent emitters, which at one moment happen to add up and at the next to cancel. The intensity flickers. The picture to keep in mind is that of the bright and dark patches that sunlight makes on the bottom of a pool: they move and change all the time, but two points closer than the size of a patch brighten and darken together. The size of the patch is the coherence width, which depends on the angular size of the source. So a comparison of flickers measures the star.

## What is measured

Let $I_1(t) = |E_1(t)|^2$ and $I_2(t) = |E_2(t)|^2$ be the *instantaneous* intensities at the points $P_1$ and $P_2$: averaged over an optical period, but not over the slower random fluctuations. Constant factors are left out. With $\langle\dots\rangle$ the average over a long time, define the **intensity correlation**

$$
g^{(2)}_{12} = \frac{\langle I_1I_2\rangle}{\langle I_1\rangle\langle I_2\rangle} .
$$

It is a pure number. If the two intensities fluctuate independently, or do not fluctuate, it equals 1. Writing $I_j = \langle I_j\rangle + \Delta I_j$, the average of the cross terms vanishes and

$$
g^{(2)}_{12} - 1 = \frac{\langle\Delta I_1\,\Delta I_2\rangle}{\langle I_1\rangle\langle I_2\rangle} .
$$

The result to be proved is the following. For polarized light from a large number of independent emitters, called **chaotic** or thermal light,

$$
g^{(2)}_{12} = 1 + |\gamma_{12}|^2 ,
$$

where $\gamma_{12} = \langle E_1^*E_2\rangle/\sqrt{\langle I_1\rangle\langle I_2\rangle}$ is the [complex degree of coherence](spatial-coherence.md). This is the **Siegert relation**. It says that the excess correlation of intensities is the square of the visibility that Young's fringes would have.

## Derivation for independent emitters

Let emitter $s$ have the random complex amplitude $a_s$, and let $u_s$ and $v_s$ be the fixed factors, mainly phases, that describe propagation to $P_1$ and to $P_2$:

$$
E_1 = \sum_sa_su_s, \qquad E_2 = \sum_sa_sv_s .
$$

The amplitudes are independent of each other, and each has a completely random phase. The average of the product of intensities is a sum over four emitters,

$$
\langle I_1I_2\rangle = \langle E_1^*E_1E_2^*E_2\rangle = \sum_{s,t,p,q}\langle a_s^*a_ta_p^*a_q\rangle\,u_s^*u_tv_p^*v_q .
$$

A term averages to zero unless every random phase cancels: each starred amplitude must be paired with an unstarred one of the *same* emitter. There are two ways of doing it.

1. $s = t$ and $p = q$. The sum factorizes into $\sum_s\langle|a_s|^2\rangle|u_s|^2\;\sum_p\langle|a_p|^2\rangle|v_p|^2 = \langle I_1\rangle\langle I_2\rangle$.
2. $s = q$ and $t = p$. The sum is $\sum_s\langle|a_s|^2\rangle u_s^*v_s\;\sum_t\langle|a_t|^2\rangle u_tv_t^* = \langle E_1^*E_2\rangle\langle E_2^*E_1\rangle = |\langle E_1^*E_2\rangle|^2$.

The terms in which all four coincide are contained in both sums and have been counted slightly wrongly. But there are only $N$ of them against $N^2$ for each pairing, so for $N$ emitters the error is of relative order $1/N$, negligible for a lamp or a star. Hence

$$
\langle I_1I_2\rangle = \langle I_1\rangle\langle I_2\rangle + |\langle E_1^*E_2\rangle|^2 ,
$$

and division by $\langle I_1\rangle\langle I_2\rangle$ gives the Siegert relation.

**Where the information is.** The second pairing says that emitter $s$ reaches $P_1$ and emitter $t$ reaches $P_2$, *and* the other way round, and that the two histories cannot be told apart. Two emitters $s$ and $t$ beat against each other at both detectors. The beats are in step if the detectors are close, and get out of step as their distance grows. No emitter needs to be coherent with any other.

**One detector.** At coincident points $\gamma_{12} = 1$ and $\langle I^2\rangle = 2\langle I\rangle^2$. The intensity of chaotic light fluctuates by $100\%$ of its mean.

## Why the signal is small

Real detectors do not follow the flicker, which lasts about one coherence time $\tau_c$. For starlight through a filter this is less than a picosecond. A detector with response time $T$ delivers the average $\bar I_j = \frac1T\int_0^TI_j\,\dd t$. Between the times $t$ and $t'$ the excess is $|\gamma_{12}|^2|\gamma(t-t')|^2$, where $\gamma(\tau)$ is the degree of temporal coherence; this factorization holds for a source with the same spectrum at all points. For $T \gg \tau_c$,

$$
\frac{\langle\Delta\bar I_1\Delta\bar I_2\rangle}{\langle I_1\rangle\langle I_2\rangle} = \frac{|\gamma_{12}|^2}{T^2}\int_0^T\!\!\int_0^T|\gamma(t-t')|^2\,\dd t\,\dd t' \approx |\gamma_{12}|^2\,\frac{\tau_c}{T}, \qquad \tau_c = \int_{-\infty}^\infty|\gamma(\tau)|^2\,\dd\tau .
$$

If the light is unpolarized, its two polarizations flicker independently and only half of the intensity pairs contribute, which gives a further factor $\tfrac12$.

**Signal and noise.** Let $A$ be the area of each collector, in $\mathrm{m^2}$, $\eta$ the detection efficiency, and $n$ the number of photons per unit area, time and optical bandwidth, a pure number per $\mathrm{m^2}$. With an optical bandwidth $\Delta\nu$ each detector registers on average $N = \eta An\,\Delta\nu\,T$ counts in the time $T$. The instrument multiplies the *deviations* of the two counts from their means. The average of this product is the signal, $\tfrac12|\gamma_{12}|^2N^2\tau_c/T$. Its random fluctuation is about $N$, because each deviation is mostly shot noise of size $\sqrt N$, independent of the other. Averaging over the $t/T$ intervals of an observation of length $t$, and using $\Delta\nu\,\tau_c \approx 1$,

$$
\frac SN \approx \tfrac12\,\eta An\,|\gamma_{12}|^2\sqrt{\frac tT} .
$$

The optical bandwidth has disappeared. A wider filter gives more counts, but a shorter coherence time. What helps is large area, fast electronics and patience.

![Left: simulated intensities at two detectors (solid and dashed) that look at a star of 6 milliarcseconds. At 3 m from each other the detectors see nearly the same flicker; at 18.9 m, where the degree of coherence vanishes, the fluctuations are unrelated. Right: excess correlation of the intensities against separation, for ideal fast detectors and polarized light (solid), and the visibility of the fringes that a field interferometer would see (dashed), at a wavelength of 450 nm.](../../../figures/optics/coherence/intensity-correlation-of-a-star.svg)

## Worked example: a star like Sirius

Take a uniform disc of angular diameter $\theta_s = 6.0$ milliarcseconds, about that of Sirius, or $2.91\times10^{-8}\unit{rad}$, observed at $\lambda = 450\unit{nm}$. For a uniform disc

$$
|\gamma_{12}| = \left|\frac{2J_1(v)}{v}\right|, \qquad v = \frac{\pi\theta_sd}{\lambda} ,
$$

where $J_1$ is the Bessel function that also describes the diffraction pattern of a circular hole, and $d$ the separation of the detectors.

- **Correlation.** At $d = 3$, $6$, $9$ and $12\unit{m}$, $|\gamma_{12}|^2 = 0.91$, $0.68$, $0.41$ and $0.18$. It vanishes at $1.22\,\lambda/\theta_s = 18.9\unit{m}$. Fitting this curve to the measured points gives $\theta_s$.
- **Size of the effect.** A filter of $10\unit{nm}$ has $\Delta\nu = c\,\Delta\lambda/\lambda^2 = 1.5\times10^{13}\unit{Hz}$, so $\tau_c \approx 7\times10^{-14}\unit{s}$. With $T = 10\unit{ns}$ the relative excess at small $d$ is $\tau_c/2T \approx 3\times10^{-6}$. It is a difference of a few parts in a million.
- **Time needed.** Assume $A = 30\unit{m^2}$, $\eta = 0.2$ and $n = 10^{-4}\unit{m^{-2}}$, roughly the value for one of the brightest stars. In one hour $S/N \approx 180\,|\gamma_{12}|^2$ for a perfect instrument. The tiny excess is measurable. A star a hundred times fainter needs $10^4$ times longer for the same precision.

**In practice.** Hanbury Brown and Twiss proposed the method for radio astronomy in 1954 and in 1956 tested it with the blue light of a mercury lamp, then with Sirius. The larger instrument built on this principle at Narrabri, in Australia, worked from 1963 to 1974 with separations from 10 to $188\unit{m}$ and measured the angular diameters of 32 stars.

## What is gained and what is lost

The two currents must be compared at equal times, but only to within the response time $T$. For $T = 10\unit{ns}$ a mismatch of paths matters only if it approaches $cT = 3\unit{m}$; an error of a few centimetres is harmless. The mirrors can be crude collectors of light. The atmosphere changes the phases of the waves, but not the intensity correlation at this level. A field interferometer over the same distance needs its paths equal to within the coherence length, here about $20\unit{\mu m}$, and stable to a fraction of a wavelength.

The price is twofold. The signal is so weak that only bright, hot sources are accessible. And the phase of $\gamma_{12}$ is lost, since only $|\gamma_{12}|^2$ appears. A symmetrical disc needs no phase, but an image of an arbitrary source cannot be reconstructed from two-point intensity correlations alone without additional information.

## Checks and limiting cases

- **Point source, polarized light.** $|\gamma_{12}| = 1$ and $g^{(2)}_{12} = 2$ at every separation.
- **Large separation.** $\gamma_{12} \to 0$ and $g^{(2)}_{12} \to 1$: independent flickers.
- **Two emitters only.** With equal steady strengths $|a_s|$ and random phases, the last remark of the derivation matters. At one point $I \propto 2 + 2\cos\phi$ with random $\phi$, so $\langle I^2\rangle/\langle I\rangle^2 = (4+2)/4 = \tfrac32$, not 2. The Siegert relation needs many emitters.
- **Dimensions.** $\tau_c/T$ is a pure number. In $S/N$, $An$ is $\mathrm{m^2}$ times $\mathrm{m^{-2}}$, and $t/T$ is a ratio of times.

## Common mistakes and limits

- **Applying it to a laser.** An ideal laser has a steady intensity. Then $\Delta I = 0$ and $g^{(2)}_{12} = 1$ everywhere, although its fringes are perfect. Field coherence and intensity correlation are different properties; the Siegert relation connects them only for chaotic light.
- **Thinking that the light must interfere at the detectors' output.** Nothing optical is combined. The interference is between the waves of different emitters, at each detector separately.
- **Believing that it contradicts photons.** The first results met this objection: how can one photon know about the arrival of another? For photon counts the result is that they come in *bunches* in chaotic light. The classical calculation gives the right rate of coincidences, and quantum theory agrees with it for this type of light.
- **Forgetting the square.** The curve measured is $|\gamma_{12}|^2$. It has the same zeros as the visibility, but falls faster.

## Connections

The page uses the function $\gamma_{12}$ of [spatial coherence](spatial-coherence.md) and measures it without fringes; the *Van Cittert-Zernike theorem* gives it for any source. *Temporal coherence* supplies $\tau_c$. The same correlation, for photon counts and with a delay between the detectors, is the central quantity of *photon correlations*, where values below 1 reveal light that no classical wave can describe.
