---
id: cosmology/large-scale-structure/gravitational-lensing
title: Gravitational lensing
summary: Bending of light by mass concentrations, used to map matter distribution including dark matter.
prerequisites: [cosmology/large-scale-structure/matter-power-spectrum]
tags: [cosmology, gravitational-lensing, einstein-radius, weak-lensing, cosmic-shear, dark-matter]
aliases: [lente gravitazionale, lensing gravitazionale]
references:
  - title: "Weak gravitational lensing"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Weak_gravitational_lensing
    license: CC-BY-SA-4.0
    note: "First cosmic shear detections by four groups in 2000; tangential alignment; shape noise; no assumption on the dynamical state."
  - title: "KiDS-Legacy: Cosmological constraints from cosmic shear with the complete Kilo-Degree Survey"
    author: Wright et al.
    url: https://arxiv.org/abs/2503.19441
    license: CC-BY-4.0
    note: "Abstract: S8 = 0.815 +0.016 -0.021, 0.73 sigma from Planck."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look at a street lamp through the base of a wine glass and you see the lamp displaced, drawn out into an arc, perhaps doubled. The glass itself may be hard to see, yet its shape could be worked out from what it does to the light. Gravity does the same. A galaxy or a cluster of galaxies bends the light of everything behind it, and from the distorted images one can work out where the mass is and how much there is.

This way of weighing has a great merit. The bending depends on all the mass, whether it shines or not, and whether it is at rest, in orbit or colliding. No assumption about equilibrium is needed. **Gravitational lensing** is therefore the most direct probe of dark matter, both around single objects and, statistically, across the whole sky.

## How much light is bent

A light ray passing a point mass $M$ at distance $b$ is deflected by

$$
\alpha = \frac{4GM}{c^2b} .
$$

A Newtonian estimate gives the form. A particle moving at speed $c$ along a nearly straight line feels a transverse acceleration $GMb/(b^2 + x^2)^{3/2}$ at position $x = ct$. Over the whole path it acquires the transverse velocity

$$
v_\perp = \frac{GMb}{c}\int_{-\infty}^{\infty}\frac{\dd x}{(b^2 + x^2)^{3/2}} = \frac{GMb}{c}\,\frac{2}{b^2} = \frac{2GM}{cb},
$$

so its direction turns by $v_\perp/c = 2GM/c^2b$. General relativity gives twice this value, because gravity curves space as well as time and light is affected equally by both. For a ray grazing the Sun the angle is $1.75''$. The full derivation belongs to *gravitational light deflection*.

The formula holds for weak fields, $\alpha \ll 1$. The effects of several masses then add.

## The lens equation

Astronomical distances are far larger than any lens, so we treat the lens as a thin sheet in which the ray bends once. All angles are small. Let $D_\text L$, $D_\text S$ and $D_\text{LS}$ be the *angular diameter distances* from observer to lens, observer to source, and lens to source: the length of an object divided by the angle it covers. In an expanding universe $D_\text{LS} \ne D_\text S - D_\text L$.

Let the source lie at the angle $\beta$ from the lens, and its image at the angle $\theta$ (left panel). In the source plane the image position is $\theta D_\text S$, the true position $\beta D_\text S$, and the deflection covers $\alpha D_\text{LS}$. Hence

$$
\beta = \theta - \frac{D_\text{LS}}{D_\text S}\,\alpha .
$$

![(a) The lens equation. Light from the source S reaches the observer along two bent rays (solid). The images appear along the straight continuations of the rays (dotted), at angles unlike the true direction (dashed). Angles are greatly exaggerated. (b) Round sources (small dashed circles) behind an extended lens and their computed images (filled). Images are displaced outwards and stretched around the lens. The source nearly behind the lens has two images, one of them a long arc.](../../../figures/cosmology/large-scale-structure/lens-geometry-and-image-shapes.svg)

**The Einstein radius.** For a point mass $b = \theta D_\text L$, and the equation becomes

$$
\beta = \theta - \frac{\theta_E^2}{\theta},\qquad
\theta_E = \sqrt{\frac{4GM}{c^2}\,\frac{D_\text{LS}}{D_\text LD_\text S}} .
$$

A source exactly behind the lens, $\beta = 0$, appears as a ring of angular radius $\theta_E$. Otherwise $\theta^2 - \beta\theta - \theta_E^2 = 0$ has two solutions,

$$
\theta_\pm = \frac12\left(\beta \pm \sqrt{\beta^2 + 4\theta_E^2}\right),
$$

one image outside the Einstein radius and one inside, on the other side of the lens.

**Magnification.** Lensing changes the size of an image but not its surface brightness, because a static lens neither creates photons nor changes their energy, and the brightness along a ray in empty space is conserved. The flux therefore grows with the area. A small patch of sky at $\beta$ has area $\beta\,\dd\beta\,\dd\varphi$ and its image $\theta\,\dd\theta\,\dd\varphi$, so the magnification is $\mu = (\theta/\beta)(\dd\theta/\dd\beta)$. For the point mass, with $u = \beta/\theta_E$, adding the absolute values for the two images gives

$$
\mu = \frac{u^2 + 2}{u\sqrt{u^2 + 4}} .
$$

## Extended lenses

Let $\Sigma$ be the mass of the lens per unit area on the sky, in $\mathrm{kg/m^2}$. For a circular lens only the mass inside the ray counts, $M(\theta) = \pi(\theta D_\text L)^2\,\bar\Sigma(\theta)$, with $\bar\Sigma$ the mean inside $\theta$. Insert it in the deflection:

$$
\beta = \theta\left[1 - \bar\kappa(\theta)\right],\qquad
\kappa = \frac{\Sigma}{\Sigma_\text{cr}},\qquad
\Sigma_\text{cr} = \frac{c^2}{4\pi G}\,\frac{D_\text S}{D_\text LD_\text{LS}} .
$$

The pure number $\kappa$ is the **convergence** and $\Sigma_\text{cr}$ the critical surface density. The Einstein ring is where $\bar\kappa = 1$, so the mass within it is

$$
M(\theta_E) = \pi\left(\theta_ED_\text L\right)^2\Sigma_\text{cr},
$$

whatever the profile. Measuring a ring and two redshifts weighs the lens.

**Shape distortion.** Around the lens an image is stretched by $\theta/\beta = 1/(1 - \bar\kappa)$. In the radial direction it is stretched by $\dd\theta/\dd\beta$. Since $\bar\kappa = 2\theta^{-2}\int_0^\theta\kappa\theta'\,\dd\theta'$, its derivative is $\dd\bar\kappa/\dd\theta = 2(\kappa - \bar\kappa)/\theta$, and

$$
\frac{\dd\beta}{\dd\theta} = 1 - \bar\kappa - 2(\kappa - \bar\kappa) = 1 + \bar\kappa - 2\kappa .
$$

Half the difference between the two inverse stretches is the **tangential shear**

$$
\gamma_t = \bar\kappa - \kappa .
$$

Where the density falls outwards, $\gamma_t > 0$: background images are stretched *around* the mass, as in the right panel. A uniform sheet has $\gamma_t = 0$ and only magnifies.

## Three regimes

- **Strong lensing.** Near $\bar\kappa = 1$ there are multiple images, arcs and rings. Galaxies produce separations of about an arcsecond, clusters up to about an arcminute. If the source varies, the images vary at different times, because the paths differ in length and depth of potential. The delays, combined with a model of the lens, give a distance and so the Hubble constant.
- **Weak lensing.** Farther out, $\kappa$ and $\gamma_t$ are a few per cent or less. Galaxies are not round to begin with, so a single one tells nothing. The average over many does.
- **Microlensing.** For a star acting as a lens the images are too close to be separated, but the total light rises and falls as the lens moves across. This is used to look for dark compact objects and for planets.

## Worked examples

Distances use $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$ and a flat universe with $\Omega_m = 0.31$.

**A cluster.** Arcs of radius $\theta_E = 30''$ surround a cluster at redshift $0.3$, and the lensed galaxy is at redshift 2. The distances are $D_\text L = 917$, $D_\text S = 1712$ and $D_\text{LS} = 1315\unit{Mpc}$. Then $\Sigma_\text{cr} = 4.9\unit{kg/m^2}$, no more than a pane of glass 2 mm thick, but extending over a radius $\theta_ED_\text L = 133\unit{kpc}$. The mass is

$$
M = \pi\,(4.11\times10^{21}\unit m)^2\times4.93\unit{kg/m^2} = 2.6\times10^{44}\unit{kg} = 1.3\times10^{14}\,M_\odot .
$$

The stars seen in such a region typically amount to a few per cent of this.

**A galaxy.** A halo whose density falls as $1/r^2$, with stars moving at random with dispersion $\sigma$ along the line of sight, has $\Sigma = \sigma^2/2GR$ at projected radius $R$. The mass inside is $M = \pi\sigma^2R/G$, and the deflection $\alpha = 4\pi\sigma^2/c^2$ does not depend on $R$. For $\sigma = 250\unit{km/s}$ it is $1.8''$. With the same redshifts as above, $\theta_E = \alpha D_\text{LS}/D_\text S = 1.4''$.

**How many galaxies?** Take a shear of $0.01$ and galaxies whose intrinsic ellipticity scatters by about $0.3$ in each component. The mean of $N$ of them has an error $0.3/\sqrt N$. To reach the signal itself takes $900$ galaxies, and a measurement to $10\%$ takes $90\,000$.

## Lensing by the whole universe

Light from any distant galaxy passes many slight overdensities. Each layer of thickness $\dd\chi$ in comoving distance adds a surface density excess $\bar\rho\,\delta\,a\,\dd\chi$, with $\bar\rho = \bar\rho_0a^{-3}$ and $\delta$ the density contrast. In flat space the angular diameter distances are $D_\text L = a\chi$, $D_\text S = a_\text S\chi_\text S$ and $D_\text{LS} = a_\text S(\chi_\text S - \chi)$. Dividing by $\Sigma_\text{cr}$, using $4\pi G\bar\rho_0 = \frac32\Omega_mH_0^2$, and summing the layers along the undeflected ray,

$$
\kappa = \frac{3H_0^2\Omega_m}{2c^2}\int_0^{\chi_\text S}\frac{\chi\,(\chi_\text S - \chi)}{\chi_\text S}\,\frac{\delta}{a}\,\dd\chi .
$$

The convergence is a weighted projection of the matter field. Its angular statistics follow from an integral over the [matter power spectrum](matter-power-spectrum.md), and those of the shear, called **cosmic shear**, are the same. The weight is greatest about half way to the source. For sources at redshift 1 and a present amplitude $\sigma_8 = 0.81$, a numerical integration gives an rms of about $0.8\%$ per unit interval of $\ln \ell$ around angles of $10'$ (multipoles $\ell \approx 1000$).

Four groups independently announced the first detections of cosmic shear in 2000. The final analysis of the Dark Energy Survey, published in January 2026, used the shapes of 140 million galaxies. Such surveys measure mainly the combination $S_8 = \sigma_8\sqrt{\Omega_m/0.3}$. Several found it slightly below the value expected from the microwave background, and the disagreement has depended on the survey and on the treatment of the data. The completed Kilo-Degree Survey (2025) found $0.815$ with an error of about $0.02$, in agreement. The Dark Energy Survey, combining shear with galaxy clustering, found $0.789 \pm 0.012$, lower by $2.6$ standard deviations. The microwave background is itself lensed by everything in front of it, which gives an independent map.

## Checks and limits

- **Dimensions.** $GM/c^2$ is a length, so $\theta_E^2$ is a pure number. $c^2/G$ is in $\mathrm{kg/m}$ and $\Sigma_\text{cr}$ in $\mathrm{kg/m^2}$.
- **Far from the lens.** For $\beta \gg \theta_E$, $\theta_+ \to \beta$ and $\mu \to 1$.
- **Lens next to the source.** For $D_\text{LS} \to 0$, $\theta_E \to 0$: the deflection has no room to act.
- **Perfect alignment.** $\mu \to \infty$ only for a point source. The finite size of real sources limits it.
- **Validity.** Thin lens, weak field, small angles. Light passing close to a black hole needs the full theory.

## Common mistakes

- **Expecting a lens with a focus.** The deflection of a point mass *decreases* with distance from the axis, the opposite of a converging lens.
- **Taking the magnified light as created.** It is redirected. Averaged over all directions the flux is unchanged.
- **Using $D_\text S - D_\text L$ for $D_\text{LS}$.** In the example this gives $795$ instead of $1315\unit{Mpc}$.
- **Forgetting the uniform sheet.** A constant mass layer leaves image shapes unchanged. Shapes alone leave this *mass-sheet degeneracy*, and extra data such as the magnification must fix it.
- **Treating the mass as that of the galaxy alone.** Lensing sees everything projected along the line of sight.

## Connections

The page uses the power spectrum and $\sigma_8$ from [matter power spectrum](matter-power-spectrum.md). Bending can also be described with [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md), with gravity acting as a refractive index slightly above 1. Lensing masses of clusters, and the offset between mass and gas in colliding clusters, are among the main *evidence for dark matter*. Time delays add an independent route to the *cosmological parameters*.
