---
id: extragalactic-astronomy/groups-and-clusters/sunyaev-zeldovich-effect
title: The Sunyaev-Zeldovich effect
summary: How hot electrons in galaxy clusters distort the spectrum of the cosmic microwave background, why the size of the distortion measures gas pressure and does not fade with redshift, and how surveys use it to find distant clusters.
prerequisites: [extragalactic-astronomy/groups-and-clusters/intracluster-medium, cosmology/thermal-history/cosmic-microwave-background]
tags: [extragalactic-astronomy, galaxy-clusters, cosmic-microwave-background, inverse-compton, surveys]
aliases: [effetto Sunyaev-Zel'dovich, effetto SZ]
references:
  - title: "Atacama Large Aperture Submillimeter Telescope (AtLAST) science: Resolving the hot and ionized Universe through the Sunyaev-Zeldovich effect"
    author: Di Mascolo, Perrott, Mroczkowski et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11950722/
    license: CC-BY-4.0
    note: Checked the history (1970, 1972, 1980), y as a pressure integral, the kinetic effect and its spectrum, relativistic corrections, redshift independence and X-ray dimming.
  - title: "The Atacama Cosmology Telescope: DR6 Sunyaev-Zel'dovich Selected Galaxy Clusters Catalog"
    author: ACT-DES-HSC Collaboration
    url: https://arxiv.org/abs/2507.21459
    license: CC-BY-4.0
    note: Checked the spectral function (equation 2), bands and beams, 10040 clusters, 1180 above redshift 1, the median redshift, the mass limit, and radio contamination.
  - title: "Forming intracluster gas in a galaxy protocluster at a redshift of 2.16"
    author: Di Mascolo, Saro, Mroczkowski et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10060161/
    license: CC-BY-4.0
    note: Checked the detection, at about 6 sigma, of the thermal effect towards the Spiderweb protocluster at redshift 2.156.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Behind every cluster of galaxies lies the same lamp: the [cosmic microwave background](../../cosmology/thermal-history/cosmic-microwave-background.md) (CMB), almost equally bright all over the sky. A cluster is filled with [hot gas](intracluster-medium.md), and a few in every thousand of the photons that cross it bounce off an electron. The electrons are tens of millions of times hotter than the radiation, so on average the photons leave with more energy than they had. Seen from Earth, some photons are missing at low frequencies and turn up at higher ones. The cluster is a dim spot at wavelengths of a few millimetres and longer, and a bright spot below about $1.4\unit{mm}$. This is the **thermal Sunyaev-Zeldovich effect**, predicted by Rashid Sunyaev and Yakov Zeldovich around 1970. Unlike the cluster's own light, it does not become fainter with distance.

## A random walk in frequency

How often does a photon scatter? The probability is the optical depth $\tau = \sigma_T\int n_e\,\dd\ell$, where $\sigma_T = 6.65\times10^{-29}\unit{m^2}$ is the Thomson cross-section and the integral runs along the line of sight.

How much does its frequency change? Let $\theta_e = k_BT_e/m_ec^2$, which is $0.014$ at $7\unit{keV}$. An electron of velocity $\vec\beta c$ turns a photon from direction $\hat a$ into direction $\hat b$, and the Doppler effect gives, to first order, $\delta = \Delta\nu/\nu = \vec\beta\cdot(\hat b-\hat a)$.

- **Spread.** The square averages to $\tfrac13\langle\beta^2\rangle\langle|\hat b-\hat a|^2\rangle$. Forward and backward scattering are equally likely, so $\langle|\hat b-\hat a|^2\rangle = 2$, and thermal electrons have $\langle\beta^2\rangle = 3\theta_e$. Hence $\langle\delta^2\rangle = 2\theta_e$.
- **Mean gain.** The first-order term averages to zero. A second-order gain survives, because head-on meetings are more frequent and more energetic. It is $\langle\delta\rangle = 4\theta_e$, as derived for [inverse Compton scattering](../../astrophysics/radiative-processes/inverse-compton-scattering.md).

At $7\unit{keV}$ a typical shift is $\sqrt{2\theta_e} = 17\%$ up or down, with a mean gain of $5\%$. Use $u = \ln\nu$, in which a shift is $\ln(1+\delta)\approx\delta-\tfrac12\delta^2$: its mean is $4\theta_e-\theta_e = 3\theta_e$ and its mean square $2\theta_e$.

Let $N(u)$ be the number of photons per unit $u$. Primes denote derivatives with respect to $u$. In a random walk with small steps, a mean step $m$ shifts the distribution and a mean square step $q$ spreads it: each scattering changes $N$ by $-mN'+\tfrac12qN''$. For $\tau\ll1$ the total change is therefore $\Delta N = y\,(N''-3N')$, with

$$
y = \int\frac{k_BT_e}{m_ec^2}\,\sigma_Tn_e\,\dd\ell = \frac{\sigma_T}{m_ec^2}\int P_e\,\dd\ell .
$$

This **Compton parameter** is the pressure of the electrons, $P_e = n_ek_BT_e$, added up along the line of sight. It has no units: $\mathrm{m^2\cdot J\,m^{-3}\cdot m/J}$.

## The shape of the distortion

The number of photon states per unit $u$ grows as $\nu^3$, so $N\propto\nu^3\bar n$, where $\bar n = 1/(e^x-1)$ is the occupation of each state and $x = h\nu/k_BT_0$. Since $(\nu^3)' = 3\nu^3$, substituting gives

$$
\Delta\bar n = y\left(\bar n''+3\bar n'\right).
$$

Now ask which change of temperature would look the same. As $\bar n$ depends on $\nu/T$, a small $\Delta T$ changes it by $-\bar n'\,\Delta T/T_0$. Therefore

$$
\frac{\Delta T}{T_0} = -y\left(3+\frac{\bar n''}{\bar n'}\right).
$$

From $\bar n' = -xe^x/(e^x-1)^2$ we find $\bar n''/\bar n' = 1+x-2xe^x/(e^x-1) = 1-x\,\frac{e^x+1}{e^x-1}$, and the result is

$$
\frac{\Delta T}{T_0} = y\left(x\,\frac{e^x+1}{e^x-1}-4\right).
$$

**Low frequency.** For $x\to0$ the fraction tends to $2/x$, and $\Delta T/T_0\to-2y$.

**Crossover.** The bracket vanishes at $x = 3.83$, which is $217.5\unit{GHz}$ for $T_0 = 2.7255\unit K$. Below it the cluster is a dark spot, above it a bright one.

**Bookkeeping.** Scattering conserves photons. Integrating the computed distortion over all states gives zero change in their number and a fractional increase of $4y$ in their energy, taken from the gas.

![(a) Change in the brightness of the background towards the centre of the model cluster, computed from the formula: a loss below 218 GHz and a gain above it, in megajansky per steradian (1 MJy is 10⁻²⁰ W per square metre and hertz). The dashed curve is the kinetic effect of the same gas moving towards us at 500 km/s, enlarged three times. Ticks on the zero line mark three survey bands. (b) Profiles of the thermal effect and of the X-ray brightness across the same cluster, each divided by its central value: the X-rays, which follow density squared, fall much faster.](../../../figures/extragalactic-astronomy/groups-and-clusters/sz-spectrum-and-profile.svg)

## Worked example: the model cluster

Take the illustrative cluster of the page on the intracluster medium: $n_e = n_0/(1+r^2/r_c^2)$ with $n_0 = 4\times10^3\unit{m^{-3}}$, $r_c = 0.25\unit{Mpc} = 7.7\times10^{21}\unit m$ and $k_BT_e = 7\unit{keV}$. Through the centre $\int n_e\,\dd\ell = \pi n_0r_c$, so

$$
\tau = 6.65\times10^{-29}\times\pi\times4\times10^3\times7.7\times10^{21} = 6.4\times10^{-3},\qquad y = \frac{7}{511}\,\tau = 8.8\times10^{-5}.
$$

At $150\unit{GHz}$, $x = 2.64$ and the bracket is $-0.953$. The cluster centre looks colder by

$$
\Delta T = -0.953\times8.8\times10^{-5}\times2.7255\unit K = -0.23\unit{mK}.
$$

At $98\unit{GHz}$ the change is $-0.37\unit{mK}$, and at $220\unit{GHz}$ only $+0.01\unit{mK}$. These are signals of one part in ten thousand, comparable with the CMB's own fluctuations. Cluster and fluctuation can be told apart because a true temperature fluctuation is the same in all bands, and because most clusters are only a few arcminutes across.

## Why distance does not dim it

At redshift $z$ the background was hotter, $T_0(1+z)$, but a photon we receive at $\nu$ had frequency $\nu(1+z)$ there. The ratio $x$ is the same. The cluster imposes the fractional change $\Delta T/T_0$ on the radiation passing through, and expansion afterwards redshifts altered and unaltered photons alike. So a given $y$ gives the same $\Delta T$ from any redshift.

X-ray surface brightness, by contrast, falls as $(1+z)^{-4}$: by 16 times at $z = 1$ and 81 times at $z = 2$.

The *total* signal of a cluster still depends on its apparent size. Integrated over the cluster's solid angle,

$$
Y = \int y\,\dd\Omega = \frac{\sigma_T}{m_ec^2D_A^2}\int P_e\,\dd V ,
$$

where $D_A$ is the angular diameter distance. In the standard cosmology $D_A$ changes by only about a tenth between $z=1$ and $z=3$: a length of $1\unit{Mpc}$ covers $2.1'$ at $z = 1$ and $2.0'$ at $z = 2$. The volume integral is proportional to the thermal energy of the gas. Since $M_\text{gas}\propto M$ and $T\propto M^{2/3}$ in the simplest scaling, $YD_A^2\propto M^{5/3}$, and $Y$ serves as a measure of mass.

## Finding clusters

Surveys therefore select clusters by mass, with a limit that changes little with redshift. The Atacama Cosmology Telescope mapped $16\,293$ square degrees in bands near 98, 150 and $220\unit{GHz}$, with a resolution of $1$ to $2$ arcminutes. Its sixth data release lists $10\,040$ clusters, of which $1180$ lie beyond $z = 1$. The sample with stronger detections is estimated to be $90\%$ complete above $M_{500} = 5\times10^{14}\,M_\odot$ for $z$ greater than about $0.2$. The South Pole Telescope and the Planck satellite have made similar catalogues. The number of massive clusters at each epoch tests how fast structure has grown, provided that masses are calibrated, for example by lensing.

"Any redshift" still needs a cluster to exist. Around $z = 2$ most were being assembled. The thermal effect has been detected with ALMA, at about 6 standard deviations, towards a protocluster at $z = 2.156$, whose gas was only beginning to heat.

Combined with X-rays the effect also gives distances. For depth $L$ along the line of sight, $y\propto n_eT_eL$ and the X-ray brightness, corrected for its dimming with redshift, is $S\propto n_e^2\sqrt{T_e}\,L$. Eliminating $n_e$ leaves $L\propto y^2/(S\,T_e^{3/2})$. If clusters are on average as deep as they are wide, $L$ and the angular width give $D_A$ without any distance ladder.

## The kinetic effect and other corrections

If the cluster moves relative to the CMB, scattered photons carry a Doppler shift. A fraction $\tau$ of the light is re-emitted evenly in the cluster's own frame, so for recession speed $v_r$

$$
\frac{\Delta T}{T_0} = -\tau\,\frac{v_r}{c}.
$$

This **kinetic effect**, described in 1980, amounts to $29\unit{\mu K}$ for our cluster at $500\unit{km/s}$, about a tenth of the thermal one. Its spectrum is that of a plain temperature change, so it is hard to separate from the CMB's own fluctuations.

The random-walk formula assumes slow electrons. At $7\unit{keV}$ their typical speed is already $0.2c$, and relativistic corrections change the spectrum by an amount that depends on temperature. Radio sources inside a cluster are a practical nuisance: their emission can fill in the dark spot and hide it.

## Common misconceptions

**"The cluster absorbs the background."** Nothing is absorbed. Photons are moved from one part of the spectrum to another.

**"A dark spot means cold gas."** At a given density, the hotter the gas, the darker the spot at low frequency.

**"The signal measures temperature."** It measures pressure times depth. Cool dense gas and hot thin gas at equal pressure give the same $y$, up to relativistic corrections.

## Connections

The effect depends on $n_e$ where X-rays depend on $n_e^2$, so the two weigh the gas differently and check each other. Its use as a mass scale is taken up in [measuring galaxy cluster masses](galaxy-cluster-masses.md). On the sky it is a foreground to the [CMB anisotropies](../../cosmology/large-scale-structure/cmb-anisotropies.md).
