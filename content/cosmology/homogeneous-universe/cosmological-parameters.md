---
id: cosmology/homogeneous-universe/cosmological-parameters
title: Cosmological parameters
summary: The Hubble constant and density parameters that characterize the content and geometry of the universe.
prerequisites: [cosmology/homogeneous-universe/friedmann-equations]
tags: [cosmology, hubble-constant, density-parameters, lambda-cdm, hubble-tension]
aliases: [parametri cosmologici, parametri di densità]
references:
  - title: Lambda-CDM model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lambda-CDM_model
    license: CC-BY-SA-4.0
    note: Planck 2018 values and errors of the six base and the derived parameters, total density 0.9993 +/- 0.0019 in the extended model, zero curvature as an assumption.
  - title: Hubble's law
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hubble%27s_law
    license: CC-BY-SA-4.0
    note: Hubble's 1929 value of 500, the values of H0 from Planck 2018, SH0ES 2021, Freedman et al. 2025 and the Local Distance Network 2026, disagreement above 5 sigma.
  - title: "The Local Distance Network: a community consensus report on the measurement of the Hubble constant at 1% precision"
    author: H0DN Collaboration
    url: https://arxiv.org/abs/2510.23823
    license: CC-BY-4.0
    note: "Abstract: 73.50 +/- 0.81; 7.1 sigma from Planck+SPT+ACT, 5.0 sigma from nucleosynthesis plus baryon acoustic oscillations; list of indicators."
  - title: "Status Report on the Chicago-Carnegie Hubble Program (CCHP)"
    author: Freedman et al.
    url: https://arxiv.org/abs/2408.06153
    license: CC-BY-4.0
    note: "Abstract: 70.39 +/- 1.22 (stat) +/- 1.33 (sys) +/- 0.70 from red giants; in quadrature 1.94."
  - title: "SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations"
    author: Camphuis et al.
    url: https://arxiv.org/abs/2506.20707
    license: CC-BY-4.0
    note: "Abstract: H0 = 67.19 +/- 0.38 from SPT, ACT and Planck combined."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Friedmann equations](friedmann-equations.md) say how any homogeneous universe expands. They do not say which universe is ours. To choose it we must supply a few numbers: how fast it expands now, and how much of each kind of matter and energy it contains. These are the **cosmological parameters**. Once they are known, the age of the universe, its geometry, its past and (if nothing unexpected happens) its future follow by integration.

It is remarkable that so few are enough. A model with six adjustable numbers fits the microwave background and most surveys of galaxies. This page defines the parameters of the background expansion, explains what observations really measure, and describes the number on which good measurements disagree most clearly, the Hubble constant.

## The parameters and what they mean

All of them refer to the present, when the scale factor is $a = 1$.

- The **Hubble constant** $H_0$ is the present expansion rate $\dot a/a$. It is an inverse time, quoted in $\mathrm{km\,s^{-1}\,Mpc^{-1}}$. The dimensionless form is $h = H_0/(100\unit{km\,s^{-1}\,Mpc^{-1}})$.
- The **density parameters** $\Omega_i = \rho_{i0}/\rho_{c0}$ compare the present density of a component with the critical density $\rho_{c0} = 3H_0^2/8\pi G$. The components are ordinary matter, called baryonic ($\Omega_b$), cold dark matter ($\Omega_c$), all matter ($\Omega_m$, mostly the sum of the two), radiation ($\Omega_r$) and dark energy ($\Omega_\Lambda$).
- The **curvature parameter** $\Omega_K = -kc^2/H_0^2$ measures the geometry of space. It is not the density of a substance.
- The **equation of state** $w$ of dark energy is its pressure divided by its energy density. A cosmological constant has $w = -1$, and this is assumed here unless stated.

They are tied together by the sum rule

$$
\Omega_r + \Omega_m + \Omega_\Lambda + \Omega_K = 1,
$$

so geometry can be found by adding up densities. A total above 1 means $\Omega_K < 0$, positive curvature and a closed space. A total below 1 means an open space.

**The standard model.** The $\Lambda$CDM model assumes general relativity, a flat space, a cosmological constant and cold dark matter. Its base version has six free numbers. Three fix the background expansion: $\Omega_bh^2$, $\Omega_ch^2$ and the angular size of the sound horizon, which stands in for $H_0$. One is the optical depth $\tau$ of the gas reionised by the first stars. Two describe the initial fluctuations, their amplitude $A_s$ and spectral index $n_s$. Everything else is derived. The Planck satellite's 2018 analysis gives, within this model:

| Parameter | Value |
|---|---|
| baryons, $\Omega_bh^2$ | $0.0224 \pm 0.0001$ |
| cold dark matter, $\Omega_ch^2$ | $0.120 \pm 0.001$ |
| all matter, $\Omega_mh^2$ | $0.1428 \pm 0.0011$ |
| dark energy, $\Omega_\Lambda$ | $0.6847 \pm 0.0073$ |
| $H_0$ in $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ | $67.4 \pm 0.5$ |
| spectral index, $n_s$ | $0.965 \pm 0.004$ |
| age in billions of years | $13.787 \pm 0.020$ |

The small errors are those of a fit in which the model itself is taken as true.

## Why densities come multiplied by h squared

Many processes in the early universe depend on the density in $\mathrm{kg/m^3}$, not on its ratio to the critical density. Now

$$
\rho_{i0} = \Omega_i\,\rho_{c0} = \Omega_i\,\frac{3H_0^2}{8\pi G}
= \Omega_ih^2\times1.878\times10^{-26}\unit{kg/m^3},
$$

because $\rho_{c0} \propto h^2$. The product $\Omega_ih^2$ is therefore a physical density in fixed units. It can be known well even when $H_0$ is not.

**Radiation** is the clearest case. The energy density of the *cosmic microwave background*, black-body radiation at temperature $T_0$, gives the photon mass density

$$
\rho_\gamma = \frac{\pi^2}{15}\,\frac{(k_BT_0)^4}{\hbar^3c^5},
$$

with $k_B$ the Boltzmann constant and $\hbar$ the reduced Planck constant. For $T_0 = 2.7255\unit K$ this is $\Omega_\gamma h^2 = 2.47\times10^{-5}$. Relic neutrinos, counted as massless, raise it to $\Omega_rh^2 = 4.18\times10^{-5}$. No measurement of $H_0$ was used. With $h = 0.70$, $\Omega_r = 8.5\times10^{-5}$.

## How the densities change with time

The $\Omega_i$ are present values. At another time the fraction of the critical density then is, using $\rho_i \propto a^{-3(1 + w_i)}$ and the critical density $3H^2/8\pi G$ of that time,

$$
\Omega_i(a) = \frac{\rho_i(a)}{3H^2(a)/8\pi G} = \Omega_i\,a^{-3(1+w_i)}\,\frac{H_0^2}{H^2(a)} .
$$

With $\Omega_m = 0.31$, $\Omega_\Lambda = 0.69$ and $h = 0.70$, matter was $78\%$ of the total at redshift 1, $97\%$ at redshift 3, and $77\%$ at redshift 1089, where radiation made up the other $23\%$. Dark energy was then about one part in $10^9$. Its present share is a feature of our epoch, not a constant of nature.

## What observations really measure

No instrument reads $\Omega_m$. Each method measures some combination of parameters.

**Nearby distances give $H_0$.** At small redshift the expansion law $cz = H_0d$ requires only a redshift and a distance. Hubble's own result in 1929 was about $500\unit{km\,s^{-1}\,Mpc^{-1}}$, because his distances were far too short. Distances remain the difficulty. A *distance ladder* uses geometry for nearby stars, those stars to calibrate brighter ones, and these to calibrate supernovae far enough away for the expansion to dominate over individual motions.

**Supernovae give the shape of $H(z)$.** If their luminosity is unknown but always the same, only ratios of distances at different redshifts can be measured. $H_0$ cancels. In the plane of $\Omega_m$ and $\Omega_\Lambda$ all points on a rising line fit equally well (left panel, dashed). Roughly, more matter can be compensated by more dark energy, since the deceleration depends on their difference.

**The microwave background gives an angle.** Sound waves in the early plasma had a maximum range, the *sound horizon*, fixed by $\Omega_bh^2$, $\Omega_mh^2$ and $\Omega_rh^2$. Its angular size on the sky depends on the distance to the place of emission, hence on curvature and expansion. With those physical densities fixed, the points giving the same angle form a falling curve (solid, thick), close to the line of flat universes.

![(a) Plane of the matter and dark energy density parameters. Each curve joins models that one method cannot tell apart: supernova distance ratios between redshifts 0.05 and 0.5 (dashed), and the angular scale of the microwave background at fixed physical densities (thick). They cross steeply at the reference model (dot), next to the line of flat space (thin). The dotted line separates universes accelerating and decelerating today. (b) Four published values of the Hubble constant. The square is inferred from the early universe, the discs are measured with nearby stars and supernovae.](../../../figures/cosmology/homogeneous-universe/parameter-constraints-and-hubble-constant.svg)

One method alone leaves a long strip of possibilities. Two strips that cross leave a small region. When a third method passes through the same region, as galaxy clustering does, the model has passed a test that it could have failed.

## Worked examples

**From physical densities to an inventory.** Take $\Omega_mh^2 = 0.1428$ and $h = 0.674$. Then $\Omega_m = 0.1428/0.674^2 = 0.314$, close to the fitted $1 - 0.6847 = 0.315$. The baryon density is $0.0224\times1.878\times10^{-26} = 4.2\times10^{-28}\unit{kg/m^3}$, or one proton mass in every $4$ cubic metres. Baryons are $0.0224/0.1428 = 16\%$ of matter.

**Measuring $H_0$ with one supernova.** Suppose (illustrative numbers) that a supernova at $z = 0.05$ is found at luminosity distance $213\unit{Mpc}$. Hubble's law gives $cz/d = 70.4\unit{km\,s^{-1}\,Mpc^{-1}}$. The next term in the expansion, derived in *cosmological distances*, multiplies this by $1 + (1 - q_0)z/2$, where $q_0 = \Omega_m/2 - \Omega_\Lambda = -0.535$ is the present deceleration parameter. The factor is $1.038$, and $H_0 = 73.1\unit{km\,s^{-1}\,Mpc^{-1}}$. The correction is more than a third of the dispute discussed below, so even "local" measurements need a little cosmology.

**How curved could space be?** Dropping the assumption of flatness and adding galaxy data, the Planck analysis finds a total density of $0.9993 \pm 0.0019$. Take $|\Omega_K| < 0.005$ as a loose bound. The curvature radius $1/\sqrt{|k|} = c/(H_0\sqrt{|\Omega_K|})$ is then at least $14\,c/H_0 \approx 6\times10^4\unit{Mpc}$, against $1.4\times10^4\unit{Mpc}$ for the radius of the observable universe. Space is flat to this accuracy, which does not prove that $k$ is exactly zero.

## The Hubble tension

The Planck value of $H_0$ is not a direct measurement. It is the value that $\Lambda$CDM must have today to match a picture of the universe at an age of about $370\,000$ years. Local measurements do not need that extrapolation, and they tend to be higher (right panel). The distance ladder with Cepheid stars gave $73.04 \pm 1.04$ in 2021. An analysis based on red giant stars gave a lower $70.39 \pm 1.94$ in 2025, compatible with both sides. In April 2026 the Local Distance Network, which combines several kinds of local distance indicator, published $73.50 \pm 0.81$. (The result had been made public in October 2025.)

If the errors are independent and Gaussian, this last value differs from Planck's by

$$
\frac{73.50 - 67.4}{\sqrt{0.81^2 + 0.5^2}} = 6.4
$$

standard deviations, a difference of $9\%$. Newer microwave background data have not removed the disagreement. Planck combined with the ground-based telescopes ACT and SPT gives $67.2 \pm 0.4$, and the network's own comparison with that value is $7.1$ standard deviations. Nor does it rest on the microwave background alone: galaxy clustering, with the baryon density taken from nucleosynthesis, also gives a low value, $5.0$ standard deviations away. Chance is not a plausible explanation. Either some measurement has an error that has not been recognised, or $\Lambda$CDM lacks an ingredient. As of late 2026 there is no agreed answer, and proposals that raise the inferred $H_0$ must also leave the other successes of the model intact.

The choice matters. With $\Omega_m = 0.315$, $H_0 = 67.4$ gives an age of $13.8$ billion years, while $73.5$ gives $12.6$.

## Checks

- **Dimensions.** $1/H_0$ is a time: $13.97$ billion years for $h = 0.70$. $\Omega_K = -kc^2/H_0^2$ is $\mathrm{m^{-2}\,(m/s)^2\,s^2}$, a pure number.
- **Early limit.** As $a \to 0$, $\Omega_r(a) \to 1$ and all other fractions vanish.
- **Late limit.** With $\Omega_\Lambda > 0$ and endless expansion, $\Omega_\Lambda(a) \to 1$.
- **Critical universe.** If matter alone has $\Omega_m = 1$, then $\Omega_m(a) = 1$ at all times.

## Common mistakes

- **Treating the $\Omega_i$ as fixed fractions.** They are values at $a = 1$.
- **Quoting a parameter without its model.** Planck's $H_0$ changes if curvature or $w$ is allowed to vary. Its error bar does not include that.
- **Comparing $\Omega_m$ from different papers without looking at $h$.** At fixed $\Omega_mh^2 = 0.1428$, going from $h = 0.674$ to $0.735$ lowers $\Omega_m$ from $0.314$ to $0.264$.
- **Counting curvature as an energy.** $\Omega_K$ is what the densities leave over.
- **Calling $H_0$ a constant of nature.** It is the present value of a function of time.

The parameters also assume a homogeneous background. They say nothing about how matter is clumped, for which further numbers are needed.

## Connections

The definitions come from the [Friedmann equations](friedmann-equations.md), and the curvature term from the [FLRW metric](flrw-metric.md). *Cosmological distances* turns the parameters into brightness and angles. *Accelerating expansion* treats the supernova evidence, *CMB anisotropies* the acoustic scale, and *dark energy and the cosmological constant* the meaning of $w$. The amplitude $A_s$ and index $n_s$ are explained in *primordial perturbations from inflation*.
