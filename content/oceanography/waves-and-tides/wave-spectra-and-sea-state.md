---
id: oceanography/waves-and-tides/wave-spectra-and-sea-state
title: "Wave spectra and sea state"
summary: "Significant wave height, wave spectra such as Pierson-Moskowitz and JONSWAP, the Beaufort scale and rogue waves."
prerequisites: [oceanography/waves-and-tides/wind-wave-generation]
tags: [oceanography, wave-spectra, significant-wave-height, beaufort-scale, rogue-waves]
aliases: [spettro delle onde, stato del mare, altezza significativa]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Significant wave height"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Significant_wave_height"
    license: "CC-BY-SA-4.0"
    note: "Two definitions, Rayleigh distribution with 1.07, 1.51 and 1.86 times Hs for 1 in 10, 100, 1000 waves, rms height, altimeters, 20.1 m satellite record of 2011."
  - title: "Observations and empirical functions for the ocean surface wave spectrum"
    author: "Hannah Hata Williams, Michael E. Mueller, Luc Deike"
    url: "https://arxiv.org/abs/2606.28165"
    license: "CC-BY-4.0"
    note: "Section 2: formulas and constants of the Pierson-Moskowitz and JONSWAP spectra, and the later finding of an inverse fourth power above the peak."
  - title: "Beaufort scale"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Beaufort_scale"
    license: "CC-BY-SA-4.0"
    note: "Origin in 1805, law v = 0.836 B^(3/2), table of wind speeds, wave heights and sea conditions."
  - title: "Rogue wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rogue_wave"
    license: "CC-BY-SA-4.0"
    note: "Definition as twice Hs, Draupner wave of 1 January 1995 (25.6 m), RRS Discovery in February 2000 (18.5 m and 29.1 m), proposed causes."
---

Look at the sea from a cliff and try to say how high the waves are. No two are alike. Some barely lift a gull, one in a while makes you step back. The question has no single answer, but it has a statistical one: although each wave is unpredictable, the *distribution* of heights and periods is regular and changes slowly. This description is called the **sea state**.

Its central tool is the wave spectrum, which says how much of the motion belongs to each frequency. From it come the significant wave height quoted in marine forecasts, the chance of meeting a wave of a given size, and a measure of what deserves the name of rogue wave.

## The sea as a sum of many waves

Fix a point and record the surface elevation $\eta(t)$ about its mean. In [linear theory](linear-wave-theory-and-dispersion.md) waves pass through each other unchanged, so we can write

$$
\eta(t) = \sum_ja_j\cos(\omega_jt+\varepsilon_j),
$$

with amplitudes $a_j$ and phases $\varepsilon_j$. Waves that come from many distant places have unrelated phases. We assume that these are independent and uniformly distributed, and that the conditions do not change during the record (typically some tens of minutes). The mean of $\cos^2$ is $\tfrac12$ and the cross terms average to zero, so the variance is

$$
\langle\eta^2\rangle = \sum_j\tfrac12a_j^2 = \int_0^\infty S(\omega)\,\dd\omega .
$$

The function $S(\omega)$, in $\mathrm{m^2\,s}$, is the **variance spectrum**: $S(\omega)\,\Delta\omega$ is the share of variance in a band $\Delta\omega$. It is a [power spectrum](../../signals-and-systems/linear-systems/random-signals-and-power-spectra.md) of a random signal. Multiplied by $\rho g$ it gives energy per unit area. A full description also needs the distribution over directions.

## Significant wave height

The **significant wave height** was first defined as the mean height, trough to crest, of the highest third of the waves. It was chosen to match what an experienced observer reports. Today it is usually defined from the spectrum:

$$
H_\text{s} = 4\sigma,\qquad \sigma^2 = \langle\eta^2\rangle .
$$

Why four? A sum of many independent waves has a [Gaussian](../../probability-and-statistics/probability/central-limit-theorem.md) distribution. Add a second assumption, that the spectrum is narrow, so that $\eta$ looks like a carrier wave with a slowly varying amplitude $A$:

$$
\eta = X\cos\bar\omega t+Y\sin\bar\omega t,\qquad A^2=X^2+Y^2,
$$

with $X$ and $Y$ independent Gaussian variables of variance $\sigma^2$. The probability that the point $(X,Y)$ lies outside a circle of radius $A$ is

$$
P = \int_A^\infty\frac{r}{\sigma^2}\,e^{-r^2/2\sigma^2}\,\dd r = e^{-A^2/2\sigma^2}.
$$

The height is $H=2A$. Hence the fraction of waves higher than $H$ is

$$
P(H) = e^{-H^2/8\sigma^2} = e^{-2(H/H_\text{s})^2},
$$

the **Rayleigh distribution**. The highest third begins where $P=\tfrac13$, at $H=0.74\,H_\text{s}$, and averaging the heights beyond it gives $4.004\,\sigma$. The two definitions agree in this ideal case. In real seas they differ by a few per cent.

It follows that one wave in $10$ exceeds $1.07\,H_\text{s}$, one in $100$ exceeds $1.52\,H_\text{s}$, and one in $1000$ exceeds $1.86\,H_\text{s}$.

## Two standard spectra

**Pierson-Moskowitz (1964)** describes a [fully developed sea](wind-wave-generation.md), in which waves have reached equilibrium with a steady wind of speed $U$, measured at $19.5\unit{m}$:

$$
S(\omega) = \frac{\alpha g^2}{\omega^5}\exp\left[-\beta\left(\frac{g}{U\omega}\right)^4\right],\qquad \alpha=8.1\times10^{-3},\quad\beta=0.74 .
$$

The factor $\omega^{-5}$ represents short waves whose height is limited by breaking: with only $g$ and $\omega$ available, $g^2\omega^{-5}$ is the only combination with the units of $S$. Later data favour a slope nearer $\omega^{-4}$ just above the peak. The exponential cuts off waves too long and too fast for the wind to raise. With the substitution $s=\omega^{-4}$ the integral is elementary:

$$
\sigma^2 = \frac{\alpha g^2}4\int_0^\infty e^{-\beta(g/U)^4s}\,\dd s = \frac{\alpha U^4}{4\beta g^2}
\quad\Longrightarrow\quad
H_\text{s} = 2\sqrt{\frac\alpha\beta}\,\frac{U^2}g = 0.21\,\frac{U^2}g .
$$

Setting $\dd S/\dd\omega=0$ gives the peak at $\omega_\text{p}=(4\beta/5)^{1/4}g/U=0.88\,g/U$.

**JONSWAP** describes a sea still growing over a limited fetch. It multiplies a similar shape by a factor that reaches $\gamma=3.3$ at the peak and falls to $1$ on both sides:

$$
S(\omega) = \frac{\alpha g^2}{\omega^5}\exp\left[-\frac54\left(\frac{\omega_\text{p}}\omega\right)^4\right]\gamma^{\,r},\qquad r=\exp\left[-\frac{(\omega-\omega_\text{p})^2}{2s^2\omega_\text{p}^2}\right],
$$

with $s=0.07$ below the peak and $0.09$ above. Here $\alpha$ and $\omega_\text{p}$ depend on wind and fetch. With increasing fetch the peak grows and moves to lower frequency. Growing seas have a sharper peak than fully developed ones, kept so by the exchange of energy between waves.

![Left: spectra for a wind of 15 m/s, with the fully developed spectrum and three growing seas labelled by fetch. Right: fraction of waves higher than a given multiple of the significant height, from the Rayleigh distribution. Computed from the formulas in the text and the published constants](../../../figures/oceanography/waves-and-tides/wave-spectra-and-height-statistics.svg)

## The Beaufort scale

Before instruments, sailors read the wind from the sea itself. Francis Beaufort's scale of 1805 has $13$ classes, from $0$ to $12$. The modern version corresponds to a wind speed $v=0.836\,B^{3/2}$ in $\mathrm{m/s}$, at $10\unit{m}$ above the sea. Some of its steps:

| Force | Wind (m/s) | Wave height (m) | Open sea |
|---|---|---|---|
| 0, calm | below 0.3 | 0 | like a mirror |
| 3, gentle breeze | 3.4-5.4 | 0.6-1.2 | crests begin to break |
| 5, fresh breeze | 8.0-10.7 | 2-3 | many white horses |
| 8, gale | 17.2-20.7 | 5.5-7.5 | foam in streaks |
| 12, hurricane | 32.7 and more | 14 and more | air full of foam and spray |

The scale measures *wind*. The heights are only indicative, for open ocean: the real sea depends on fetch, duration and swell from elsewhere.

## Rogue waves

A **rogue wave** is commonly defined as one higher than $2H_\text{s}$. The Rayleigh law gives such a wave a probability $e^{-8}=3.4\times10^{-4}$, or one in $3000$. So the definition alone does not require any special physics: in a long storm, a few are expected by chance.

On 1 January 1995 a laser on the Draupner platform in the North Sea measured a wave $25.6\unit{m}$ high, in a sea with $H_\text{s}$ of about $12\unit{m}$. For this ratio, $2.1$, the Rayleigh probability is $1.1\times10^{-4}$, one wave in about $9000$. In February 2000 the ship RRS Discovery met waves up to $29.1\unit{m}$, but in a sea with $H_\text{s}=18.5\unit{m}$. That ratio, $1.57$, belongs to one wave in $140$: enormous, but ordinary for its sea.

What makes the largest waves is debated. Candidates are the chance superposition of components, focusing by currents, and an instability by which one wave draws energy from its neighbours. Research published in 2023 suggests that superposition is a leading factor.

## Worked example

A wind of $19\unit{m/s}$, force 8, blows long enough for full development. Then $H_\text{s}=0.21\times361/9.81=7.7\unit{m}$, just above the range in the table ($5.5$-$7.5\unit{m}$), which is not surprising since few seas are fully developed. The peak period is $2\pi/(0.88\times9.81/19)=13.8\unit{s}$.

In three hours, with a mean period near $10\unit{s}$, about $N=1080$ waves pass. The height exceeded on average once is found from $Ne^{-2(H/H_\text{s})^2}=1$:

$$
H = H_\text{s}\sqrt{\tfrac12\ln N} = 1.87\,H_\text{s} = 14\unit{m}.
$$

The common rule that the highest wave is a little less than twice $H_\text{s}$ comes from here. Ten times more waves raise the factor only to $2.15$.

## Measurement and common mistakes

Buoys record their own acceleration, bottom gauges the pressure, and platforms the distance to the surface; all lead to a spectrum. Satellite radar altimeters obtain $H_\text{s}$ directly, because a rough sea spreads the echo in time. One recorded $20.1\unit{m}$ in a North Atlantic storm in 2011.

- **Reading $H_\text{s}$ as the maximum.** About one wave in seven is higher ($e^{-2}=0.14$).
- **Adding heights of different seas.** Variances add, not heights: a $3\unit{m}$ wind sea on a $4\unit{m}$ swell gives $H_\text{s}=5\unit{m}$.
- **Trusting the tails.** The Rayleigh law assumes linear waves and a narrow spectrum. Nonlinear effects raise the crests, and breaking limits the heights.
- **Treating empirical spectra as exact.** At $15\unit{m/s}$ and $100\unit{km}$, integrating the JONSWAP formula gives $H_\text{s}\approx3.1\unit{m}$, while the experiment's own energy law gives $2.4\unit{m}$.

## Connections

The spectrum is what forecast models compute and what designers of ships and platforms use as input. Near the coast it is transformed by [shoaling, refraction and breaking](wave-shoaling-refraction-and-breaking.md).
