---
id: cosmology/inflation/horizon-and-flatness-problems
title: Horizon and flatness problems
summary: Puzzles of the standard Big Bang model, namely causally disconnected regions with equal temperature and fine-tuned flatness.
prerequisites: []
tags: [cosmology, inflation, cmb, curvature, fine-tuning]
aliases: [problema dell'orizzonte, problema della piattezza]
references:
  - title: Horizon problem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Horizon_problem
    license: CC-BY-SA-4.0
    note: Statement of the problem, CMB temperature, angular scale of about 2 degrees, Rindler (1956), resolution by inflation with about 60 e-folds.
  - title: Flatness problem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Flatness_problem
    license: CC-BY-SA-4.0
    note: Present bound on Omega within about 1 percent, the 1e-62 tuning at the Planck era, Dicke (1969), Guth's motivation (1981).
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The hot Big Bang model describes the expansion of the universe from a dense, hot early state with great success: it predicts the cosmic microwave background, the abundances of light elements and the relation between distance and redshift. Yet it leaves two facts unexplained, and both concern the starting conditions rather than the physics. First, the microwave background has the same temperature in every direction to about one part in a hundred thousand, although, in the standard model, regions on opposite sides of the sky have never been able to exchange any signal. Second, space today is very nearly flat, and in the standard model flatness is an unstable condition: any small curvature at early times would have grown enormously by now. The model can fit both facts only by assuming initial conditions that are uniform and flat to an extraordinary degree, without saying why. These are the **horizon problem** and the **flatness problem**, and they are the main motivation for *inflationary expansion*.

## Setting: the expanding universe

On large scales the universe is homogeneous and isotropic, the [cosmological principle](../homogeneous-universe/cosmological-principle.md). Distances between distant galaxies grow in proportion to a scale factor $a(t)$, normalised to $a=1$ today. The expansion rate is the Hubble parameter $H=\dot a/a$ (units $\mathrm{s^{-1}}$). General relativity relates it to the mean energy density through the Friedmann equation,

$$
H^2=\frac{8\pi G}{3}\,\rho-\frac{kc^2}{a^2},
$$

where $\rho$ is the mass-energy density (in $\mathrm{kg/m^3}$), $G$ the gravitational constant and $k$ a constant measuring the spatial curvature: $k>0$ for a closed universe, $k<0$ for an open one, $k=0$ for flat space. The density that makes space exactly flat is the critical density $\rho_\text{c}=3H^2/(8\pi G)$, and the density parameter is $\Omega=\rho/\rho_\text{c}$. Dividing the Friedmann equation by $H^2$ gives the key relation

$$
\Omega-1=\frac{kc^2}{(aH)^2}=\frac{kc^2}{\dot a^2}.
$$

## The flatness problem

In the standard model the expansion decelerates, so $\dot a$ decreases with time, and the right-hand side grows. When radiation dominates, $a\propto t^{1/2}$, so $\dot a\propto t^{-1/2}$ and $|\Omega-1|\propto t\propto a^2$. When matter dominates, $a\propto t^{2/3}$, so $\dot a\propto t^{-1/3}$ and $|\Omega-1|\propto t^{2/3}\propto a$. In both cases $\Omega=1$ is an unstable point: a universe that starts slightly away from flatness moves away from it ever faster. Dicke pointed this out in 1969.

Observations of the microwave background, galaxy surveys and supernovae give $|\Omega-1|<0.01$ today. Running the growth backwards gives the value the universe must have had at early times. Take matter-radiation equality at $1+z_\text{eq}\approx3400$, where the radiation temperature was $T_\text{eq}=2.725\unit{K}\times3400\approx9.3\times10^3\unit{K}$, and use $a\propto1/T$.

- From today back to equality (matter era), $|\Omega-1|$ shrinks by $3400$, to below $3\times10^{-6}$.
- From equality back to nucleosynthesis at $T\approx10^{10}\unit{K}$ (radiation era), it shrinks by $(10^{10}/9.3\times10^3)^2\approx1.2\times10^{12}$, to below $2.5\times10^{-18}$.
- Back to the Planck temperature, $1.4\times10^{32}\unit{K}$, it shrinks by a further $(1.4\times10^{32}/10^{10})^2\approx2\times10^{44}$, to about $10^{-62}$.

So the early universe had to be flat to sixty-two decimal places, with nothing in the model to set this. The estimate ignores the recent era dominated by dark energy, during which $|\Omega-1|$ has been falling again, and changes in the number of particle species in the early universe; both change the result only by factors of order one, not the sixty orders of magnitude.

![Largest allowed departure from flatness, $|\Omega-1|$, as a function of the radiation temperature, running back from a present bound of 0.01: it falls in proportion to $a$ in the matter era and to $a^2$ in the radiation era, reaching about $10^{-18}$ at nucleosynthesis and $10^{-62}$ at the Planck temperature](../../../figures/cosmology/inflation/flatness-fine-tuning.svg)

## The horizon problem

Light travels a finite distance in a finite time, so at any moment each point can have been influenced only by events within its **particle horizon**. In comoving coordinates, which expand with the universe, light covers $\dd\chi=c\,\dd t/a$, and the comoving horizon at time $t$ is

$$
\chi_\text{h}(t)=\int_0^t\frac{c\,\dd t'}{a(t')}=\int_0^a\frac{c\,\dd a'}{a'^2H(a')}.
$$

In a decelerating universe this integral is dominated by late times, so the horizon grows faster than the scale factor and early horizons were small. A simple estimate takes a universe of matter only, where $H=H_0a^{-3/2}$. Then

$$
\chi_\text{h}(a)=\frac{c}{H_0}\int_0^a\frac{\dd a'}{a'^{1/2}}=\frac{2c}{H_0}\,a^{1/2}.
$$

The microwave background was released at last scattering, when $a_\text{ls}\approx1/1100$. The comoving horizon then was $\chi_\text{h}(a_\text{ls})=(2c/H_0)\,a_\text{ls}^{1/2}$, while the comoving distance from us to the last-scattering surface is $\chi_\text{h}(1)-\chi_\text{h}(a_\text{ls})=(2c/H_0)(1-a_\text{ls}^{1/2})$. The angle the horizon subtends on our sky is their ratio:

$$
\theta\approx\frac{a_\text{ls}^{1/2}}{1-a_\text{ls}^{1/2}}=\frac{0.0302}{0.970}\approx0.031\unit{rad}\approx1.8^\circ .
$$

The factor $c/H_0$ cancels, so the result does not depend on the Hubble constant, and both lengths are comoving, so the units cancel too. The sky therefore splits into a few thousand patches, roughly $4/\theta^2\approx4\times10^3$, that had no causal contact with each other by the time the background radiation was released. Two points more than about $2\theta$ apart had past light cones that never overlapped at all. Yet the measured temperature of the background, $2.725\unit{K}$, is the same in every patch to about $10^{-5}$. In the standard model that uniformity must be built into the initial conditions, because no physical process had time to produce it. Rindler described horizons of this kind in 1956.

## Checks

- **Dimensions.** $kc^2/\dot a^2$ is dimensionless when $k$ is in units of inverse length squared and $a$ is dimensionless; the horizon integral gives a length.
- **Flat limit.** For $k=0$, $\Omega=1$ exactly at all times and there is no flatness problem, but no reason is given for $k=0$.
- **Accelerating expansion.** If $\ddot a>0$, $\dot a$ grows and $|\Omega-1|$ shrinks. In the same regime the integral for $\chi_\text{h}$ is dominated by early times, so regions far apart today can have been in contact long ago. Both problems point to the same remedy, which is why *inflationary expansion* addresses them together: about sixty e-folds of acceleration, a growth of $a$ by $e^{60}\approx10^{26}$, are enough.

## Common mistakes

- **"The universe expanded faster than light, so causality is broken."** Recession speeds of distant regions can exceed $c$ in an expanding universe without any signal doing so; the horizon problem is about where signals could have gone, not about speeds of recession.
- **Calling the flatness problem a contradiction.** The standard model is not inconsistent with $\Omega\approx1$; it simply has to put it in by hand. The problems are about explanation, not about failure to fit data.
- **Confusing the particle horizon with the Hubble radius.** The Hubble radius $c/H$ is the distance at which recession equals $c$ at a given moment; the particle horizon is how far light has travelled since the beginning. In a decelerating universe they are comparable, but inflation separates them completely.
- **Reading $\Omega=1$ as a statement about matter.** $\Omega$ counts all forms of energy, including radiation and dark energy; ordinary and dark matter together give only about a third of the critical density today.

## Connections

The page uses the homogeneous expanding universe of the [cosmological principle](../homogeneous-universe/cosmological-principle.md) and the Friedmann equation that governs it. The next page, *inflationary expansion*, shows how a brief period of accelerated expansion driven by a scalar field solves both problems, and how it also seeds the small temperature differences of the microwave background. Related puzzles, such as the absence of magnetic monopoles, were part of the same motivation.
