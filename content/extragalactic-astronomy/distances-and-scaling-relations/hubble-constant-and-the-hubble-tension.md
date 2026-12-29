---
id: extragalactic-astronomy/distances-and-scaling-relations/hubble-constant-and-the-hubble-tension
title: Measuring the Hubble constant and the Hubble tension
summary: Local distance-ladder measurements of the expansion rate, their disagreement with early-universe values and proposed explanations.
prerequisites: [extragalactic-astronomy/distances-and-scaling-relations/supernovae-as-standard-candles, cosmology/homogeneous-universe/cosmological-parameters]
tags: [extragalactic-astronomy, cosmology, hubble-constant, hubble-tension, distance-ladder]
aliases: [costante di Hubble, tensione di Hubble, tensione sulla costante di Hubble]
references:
  - title: "The Local Distance Network: a community consensus report on the measurement of the Hubble constant at 1% precision"
    author: H0DN Collaboration
    url: https://arxiv.org/abs/2510.23823
    license: CC-BY-4.0
    note: "73.50 +/- 0.81 and its variants, 67.24 +/- 0.35 and 68.51 +/- 0.58, the 7.1 and 5.0 sigma, redshift window, third-order distance expansion with q0 = -0.55."
  - title: "Status Report on the Chicago-Carnegie Hubble Program (CCHP)"
    author: Freedman et al.
    url: https://arxiv.org/abs/2408.06153
    license: CC-BY-4.0
    note: "70.39 from red giants with its three errors, M = -19.253 +/- 0.027 with 73.04 +/- 1.04 from 277 supernovae, 72 +/- 3 +/- 7 of the Key Project, their reading of the result."
  - title: "The CosmoVerse White Paper: Addressing observational tensions in cosmology with systematics and fundamental physics"
    author: Di Valentino et al.
    url: https://arxiv.org/abs/2504.01669
    license: CC-BY-4.0
    note: "Intercept method, maser value 73.9 +/- 3.0, sound horizon 144.4 Mpc, early and late solutions, angle known to 0.03%, early dark energy of about 10% and its limits, local void, crowding test."
  - title: "TDCOSMO 2025: Cosmological constraints from strong lensing time delays"
    author: TDCOSMO Collaboration
    url: https://arxiv.org/abs/2506.03023
    license: CC-BY-4.0
    note: "71.6 +3.9 -3.3 from eight lensed quasars; Planck 67.4 +/- 0.5."
  - title: "The Hubble Constant (Living Reviews in Relativity 18, 2)"
    author: N. Jackson
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5253801/
    license: CC-BY-4.0
    note: "Hubble's first value of 500 and the later dispute between 50 and 100."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To find how fast the universe expands today, divide the recession velocity of a galaxy by its distance. The velocity is easy, since a redshift comes from one spectrum. The distance is hard, and the history of the Hubble constant $H_0$ is a history of distance errors. Edwin Hubble's own value was about $500\unit{km\,s^{-1}\,Mpc^{-1}}$. In the later twentieth century two camps defended values around $50$ and $100$. The Hubble Space Telescope's Key Project settled near the middle in 2001, with $72$ and an uncertainty of about 10 percent.

Now that local measurements claim 1 to 2 percent, a new disagreement has appeared, and it is of a different kind. The local value does not match the one that the standard cosmological model needs in order to explain the early universe. This is the **Hubble tension**. The page on [cosmological parameters](../../cosmology/homogeneous-universe/cosmological-parameters.md) introduced it. Here we look at how the local number is made, how large an error would remove the conflict, and what else could.

## From supernovae to the expansion rate

For redshifts well below 1 the luminosity distance in $\mathrm{Mpc}$ is

$$
d_L = \frac{F(z)}{H_0},\qquad F(z) = cz\left[1+\frac{1-q_0}{2}z-\frac{1-q_0-3q_0^2+j_0}{6}z^2\right],
$$

with $cz$ in $\mathrm{km/s}$. The numbers $q_0$ and $j_0$ describe how the expansion rate is changing; the values adopted are $q_0 = -0.55$ and $j_0 = 1$, close to those of the standard model. At $z = 0.05$ the bracket is $1.038$, and changing $q_0$ by $0.05$ alters it by only about $0.001$.

A supernova with corrected peak magnitude $m$ and absolute magnitude $M$ has $m-M = 5\log_{10}d_L+25$ when $d_L$ is in $\mathrm{Mpc}$. Insert $d_L = F/H_0$ and solve:

$$
\log_{10}H_0 = \frac{M+25}{5}+\left[\log_{10}F(z)-\frac m5\right].
$$

The two terms come from different objects. The bracket uses only distant supernovae and is the same for all of them, apart from scatter. $M$ uses only nearby ones, in galaxies whose distances the [distance ladder](extragalactic-distance-ladder.md) provides. The distant supernovae say how the expansion looks, and $M$ sets its scale.

**Worked example.** Take a supernova at $z = 0.05$ with corrected $m = 17.39$ (invented) and the published calibration $M = -19.253$. Then $F = 14\,990\times1.038 = 15\,560\unit{km/s}$, the distance is $10^{(17.39+19.253-25)/5} = 213\unit{Mpc}$ and

$$
H_0 = \frac{15\,560}{213} = 73.0\unit{km\,s^{-1}\,Mpc^{-1}} .
$$

**Its error.** Differentiating the logarithm, $\sigma_{H}/H_0 = 0.461\,\sigma_m$. One supernova scatters by about $0.15$ magnitudes, or 7 percent. The Cepheid-based analysis published in 2022 used 277, which brings this down to $0.15/\sqrt{277} = 0.009$. The uncertainty of $M$ is $0.027$. Together they give $0.028$ magnitudes, or $1.3$ percent, close to the published result $73.04\pm1.04$. The calibration dominates.

## Choosing the redshift window

Galaxies also move through space at hundreds of $\mathrm{km/s}$. A random velocity $\delta v$ changes the inferred distance by the fraction $\delta v/(cz)$, that is by $2.17\,\delta v/(cz)$ magnitudes. For $250\unit{km/s}$ this is $0.18$ magnitudes at $z = 0.01$ and $0.08$ at $z = 0.023$. Too near, the signal drowns. Too far, the result begins to depend on $q_0$ and on the assumed cosmology. A window from about $0.023$ to $0.15$, or luminosity distances of $95$ to $680\unit{Mpc}$, is a compromise that keeps both effects small.

![(a) Published values of the Hubble constant with their errors. Squares rest on the physics of the early universe, discs on distances to nearby objects; the bands show the most precise value of each kind. (b) The two bands differ by 0.19 magnitudes in distance modulus (dashed). For nearby galaxies a random velocity of 250 km/s causes an error of the same size, which is why galaxies in the shaded redshift window are used.](../../../figures/extragalactic-astronomy/distances-and-scaling-relations/hubble-constant-measurements.svg)

## The early-universe value

The *cosmic microwave background* does not contain $H_0$ directly. It shows the angle $\theta_s$ covered by the **sound horizon** $r_s$, the comoving distance that sound had travelled when the primordial gas became transparent, at redshift $z_*\approx1090$:

$$
\theta_s = \frac{r_s}{D},\qquad r_s = \int_{z_*}^\infty\frac{c_s\,\dd z}{H(z)},\qquad D = \int_0^{z_*}\frac{c\,\dd z}{H(z)} .
$$

Here $c_s$ is the speed of sound and $D$ the comoving distance to the background, in flat space. The angle is measured to about $0.03$ percent. The physical densities, read from the relative heights of the peaks in the background, fix $r_s$ at about $144.4\unit{Mpc}$ if the standard model is right. Then $D$ is known, and $H_0$ is the value that produces it. The chain is precise, but each link assumes the model.

The combination of the Planck, SPT and ACT data gives $67.24\pm0.35$. A route without the microwave background anisotropies, using nearly the same sound horizon as a ruler in the distribution of galaxies (*baryon acoustic oscillations*, BAO) and the density of ordinary matter from *Big Bang nucleosynthesis*, gives $68.51\pm0.58$.

## How big is the disagreement?

In 2025 a large collaboration combined parallaxes, eclipsing binaries, masers, Cepheids, red giants, supernovae and other indicators into one network of distances. Its baseline is $73.50\pm0.81$. Against the microwave background,

$$
\frac{73.50-67.24}{\sqrt{0.81^2+0.35^2}} = 7.1
$$

standard deviations, and against the galaxy ruler $5.0$. In magnitudes the gap is $5\log_{10}(73.50/67.24) = 0.19$. This is the most useful number for judging explanations: *something must be wrong by a fifth of a magnitude in the calibrated luminosity of supernovae*, whose quoted error is about $0.02$ to $0.03$, or else the model must be incomplete.

Not every local result is so far away. The Chicago-Carnegie programme, using the *tip of the red giant branch* in place of Cepheids, finds $70.39$ with a total error of $1.94$. That is $1.6$ standard deviations above the microwave background value, and its authors consider it consistent with the standard model. Methods that skip the ladder are still too coarse to decide: maser discs give $73.9\pm3.0$, and the time delays between images of lensed quasars give $71.6^{+3.9}_{-3.3}$.

## Could it be a measurement error?

The obvious suspects have been tested. If Cepheids in distant galaxies looked too bright because their images are blended with those of other stars, the sharper images of the James Webb Space Telescope would show it. The average difference from Hubble is only $0.01$ magnitudes. In the network, leaving out Cepheids gives $72.5\pm1.3$, leaving out all Type Ia supernovae $73.4\pm1.8$, and dropping any one anchor changes the result by less than $0.5$. An error confined to one method therefore cannot explain the gap. It would take several errors acting in the same direction, or one shared by nearly all routes. That is unlikely but not excluded, and the lower red giant value shows that experts still disagree about details at the level of a few percent.

## Could it be new physics?

**A shorter sound horizon.** The angle $\theta_s$ must stay fixed. If the fraction of matter $\Omega_m$ is held at the value preferred by supernovae and galaxy surveys, then $H(z)$ after recombination scales with $H_0$ and $D\propto1/H_0$. Raising $H_0$ from $67.24$ to $73.5$ requires $r_s$ to shrink by the factor $67.24/73.5 = 0.915$, from $144$ to $132\unit{Mpc}$. Since $r_s$ is an integral of $1/H$, the early universe must have expanded about 9 percent faster, and because $H^2$ is proportional to density it needed about 19 percent more of it, if spread over the whole period. The extra part would then be 16 percent of the total. *Early dark energy* is a hypothetical component that supplies the extra density for a short time and then fades. Detailed models need it to reach about 10 percent of the total around the time when matter and radiation had equal densities; the other parameters readjust and do the rest. Recent microwave background data limit the share in the most studied model to roughly this or less, and show no preference for it.

**A different late expansion.** Alternatively $r_s$ is right and dark energy behaves unusually, so that $H(z)$ ends higher today with the same $D$. But supernovae and the galaxy ruler trace $H(z)$ over just that period and leave little room.

**A local void.** If we lived in an underdense region, nearby galaxies would recede faster than average. In linear theory a density contrast $\delta$ changes the local rate by $-\tfrac13f\delta$, with $f\approx0.52$ for $\Omega_m = 0.3$. A 9 percent excess needs $\delta\approx-0.5$: half the matter missing out to hundreds of megaparsecs, far more than the standard model expects on that scale. Some galaxy counts do suggest a large local void, and a few authors defend this explanation with modified gravity, but supernova and galaxy velocity data have not shown one deep enough within the standard model.

As of the sources used here, up to 2025, no proposal is generally accepted.

## Common misconceptions

- **"Seven sigma proves new physics."** It shows that chance is not the cause. The figure includes known errors only.
- **"The early value is a measurement and the local one a model"**, or the reverse. Both rest on data. The local one relies on astrophysical calibration, the early one on a cosmological model.
- **"The two values differ because the rate changed with time."** Both refer to today. The change since the early universe is already included.
- **"The age of the universe is therefore unknown."** The effect is limited: with $\Omega_m = 0.315$ the age is $13.8$ billion years for $67.24$ and $12.6$ for $73.5$.

## Connections

The method joins the [distance ladder](extragalactic-distance-ladder.md) with [standardised supernovae](supernovae-as-standard-candles.md). The distances $d_L$ and $D$ are defined in [cosmological distances](../../cosmology/homogeneous-universe/cosmological-distances.md), and the acoustic scale is explained in [CMB anisotropies](../../cosmology/large-scale-structure/cmb-anisotropies.md). [Accelerating expansion](../../cosmology/dark-matter-and-dark-energy/accelerating-expansion.md) uses the same supernovae in a way that does not depend on $H_0$.
