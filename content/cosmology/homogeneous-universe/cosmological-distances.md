---
id: cosmology/homogeneous-universe/cosmological-distances
title: Cosmological distances
summary: Comoving, luminosity and angular diameter distances and their dependence on the expansion history.
prerequisites: [cosmology/homogeneous-universe/cosmological-redshift, cosmology/homogeneous-universe/friedmann-equations]
tags: [cosmology, luminosity-distance, angular-diameter-distance, comoving-distance, standard-candles]
aliases: [distanze cosmologiche, distanza di luminosità, distanza di diametro angolare]
references:
  - title: Distance measure
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Distance_measure
    license: CC-BY-SA-4.0
    note: Checked that luminosity and angular diameter distance are linked by Etherington's reciprocity theorem (1933), and that measured Planck parameters are close to those used here. Formulas not visible.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How far away is a galaxy? In everyday life three methods give the same answer: stretch a tape to the object, compare how bright it looks with how bright it is, or compare how large it looks with how large it is. In an expanding universe they give three different answers. The galaxy moves away while its light is on the way, the light arrives weakened by redshift, and the image we see was formed when the galaxy was much closer. None of the answers is wrong. Each is a distance *defined* by a way of measuring, and each has its own formula in terms of redshift and expansion history.

This is an opportunity as much as a nuisance. Since the formulas contain the function $H(z)$, measuring brightness or angular size at many redshifts reveals how the universe has expanded, and so what it is made of.

## The comoving distance

Everything starts from the light ray. In the [FLRW metric](flrw-metric.md), with $a = 1$ today, radial light obeys $c\,\dd t = a\,\dd\chi$ in magnitude, so light received now and emitted at $t_e$ has crossed the comoving distance

$$
\chi = \int_{t_e}^{t_0}\frac{c\,\dd t}{a(t)} .
$$

What we observe is not $t_e$ but the [redshift](cosmological-redshift.md) $z$, with $a = 1/(1 + z)$. To change variable, differentiate this relation:

$$
\dd z = -\frac{\dd a}{a^2} = -\frac{\dot a}{a^2}\,\dd t = -\frac{H}{a}\,\dd t
\quad\Longrightarrow\quad \frac{\dd t}{a} = -\frac{\dd z}{H} .
$$

Emission is at $z$ and reception at $0$. The minus sign exchanges the limits, and

$$
\boxed{\;\chi(z) = \int_0^z\frac{c\,\dd z'}{H(z')}\;}
$$

By the [Friedmann equation](friedmann-equations.md), for matter, radiation, curvature and a cosmological constant,

$$
H(z) = H_0\sqrt{\Omega_r(1 + z)^4 + \Omega_m(1 + z)^3 + \Omega_K(1 + z)^2 + \Omega_\Lambda} .
$$

The scale of all these distances is the **Hubble distance** $c/H_0$, which is $4283\unit{Mpc}$ for $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$. The comoving distance $\chi$ is also the proper distance to the object *today*. No one can measure it directly. The next two can be measured.

In curved space a sphere of radius $\chi$ does not have area $4\pi\chi^2$. The FLRW page writes its area today as $4\pi S_k(\chi)^2$, so we define the **transverse comoving distance** $d_M = S_k(\chi)$. In flat space $d_M = \chi$.

## The angular diameter distance

An object of known size $\ell$ (a *standard ruler*) placed across the line of sight covers a small angle $\delta\theta$, in radians. In ordinary geometry its distance is $\ell/\delta\theta$, and this defines the **angular diameter distance** $d_A$.

The two light rays from its ends travel towards us at fixed angular coordinates, separated by $\delta\theta$. The size of the object is the proper distance between its ends *when the light left*, which the metric gives as $\ell = a(t_e)\,S_k(\chi)\,\delta\theta$. Therefore

$$
d_A = \frac{\ell}{\delta\theta} = a(t_e)\,d_M = \frac{d_M}{1 + z} .
$$

In flat space it is the proper distance to the object at the moment of emission.

## The luminosity distance

A source of known luminosity $L$ in $\mathrm{W}$ (a *standard candle*) is seen with flux $F$ in $\mathrm{W/m^2}$. In static flat space $F = L/(4\pi d^2)$. The **luminosity distance** $d_L$ is defined by keeping this form:

$$
F = \frac{L}{4\pi d_L^2} .
$$

To find it, count photons, assuming that none are absorbed and that the source shines equally in all directions. Light emitted during $\delta t_e$ is now spread over a sphere around the source of area $4\pi d_M^2$. Two more effects weaken the flux:

- each photon arrives with its energy divided by $1 + z$;
- photons emitted during $\delta t_e$ arrive over the longer time $(1 + z)\,\delta t_e$.

The energy received per unit time and area is therefore

$$
F = \frac{L}{4\pi d_M^2}\,\frac{1}{(1 + z)^2}
\quad\Longrightarrow\quad d_L = (1 + z)\,d_M .
$$

Here $L$ and $F$ are totals over all wavelengths. For a flux measured through a filter an extra correction is needed, because the filter sees light that was emitted at shorter wavelengths.

Dividing the two results gives the **distance duality** relation, a case of a reciprocity theorem published by I. M. H. Etherington in 1933:

$$
d_L = (1 + z)^2\,d_A .
$$

It contains neither $H(z)$ nor curvature. It holds in any metric theory of gravity in which light follows null geodesics and photons are not lost. A measured violation would point to absorption or to new physics, not to a different density.

Astronomers quote brightness in [magnitudes](../../astrophysics/observational-foundations/magnitudes.md). The difference between apparent magnitude $m$ and absolute magnitude $M$ is the **distance modulus**

$$
m - M = 5\log_{10}\frac{d_L}{10\unit{pc}} .
$$

![(a) Luminosity, comoving, light-travel and angular diameter distance against redshift, for a flat universe with 31% matter and 69% vacuum energy. All start with the same slope and separate as z grows. The angular diameter distance reaches a maximum and then falls. (b) Angle covered by a galaxy 30 kiloparsecs across. At the same comoving distance in a space that does not expand (dashed) it would keep shrinking. In the expanding universe (solid) it is smallest at z = 1.6, and more distant galaxies look larger.](../../../figures/cosmology/homogeneous-universe/distances-against-redshift.svg)

## Why distant objects can look larger

The left panel shows that $d_A$ has a maximum. In the model used here ($\Omega_m = 0.31$, $\Omega_\Lambda = 0.69$, flat) it is $1734\unit{Mpc}$ at $z = 1.59$. Beyond that, a galaxy of fixed size covers a *larger* angle the farther it is.

The reason is that $d_A$ is the distance at emission. Light from very high redshift set out when everything was close together. It started near us, but for a long time the space between grew faster than light could cross it. The rays kept the angle they had when the object was nearby.

The object does not become brighter. With $d_L = (1+z)^2d_A$, its flux is $L/(4\pi d_L^2)$ and its solid angle is proportional to $1/d_A^2$. The surface brightness, their ratio, falls as $(1 + z)^{-4}$. Very distant galaxies look larger again, but their light is thinly spread.

## Small redshifts: where acceleration enters

Expand $H$ near today. The *deceleration parameter* $q_0 = -\ddot a/(aH^2)$, evaluated now, measures the change of the expansion rate. From $\dot H = \ddot a/a - H^2$ we have $\dot H = -(1 + q_0)H_0^2$ today, and $\dd z = -(1 + z)H\,\dd t$ gives $\dd H/\dd z = -\dot H/[(1+z)H] = (1 + q_0)H_0$ at $z = 0$. So $1/H \approx [1 - (1 + q_0)z]/H_0$ and, for negligible curvature,

$$
\chi \approx \frac{c}{H_0}\left[z - \frac{1 + q_0}{2}z^2\right],\qquad
d_L \approx \frac{c}{H_0}\left[z + \frac{1 - q_0}{2}z^2\right].
$$

At first order every distance is $cz/H_0$, Hubble's law. At second order the brightness of standard candles measures $q_0$. The acceleration equation gives $q_0 = \Omega_m/2 - \Omega_\Lambda$ without radiation: $+0.5$ for matter alone, $-0.535$ for our model. A negative $q_0$ makes $d_L$ larger and candles fainter.

## Worked examples

**A galaxy at redshift 1.** Numerical integration with $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$ and the model above gives $\chi = 0.7668\,c/H_0 = 3284\unit{Mpc}$. Then

$$
d_A = \frac{3284}{2} = 1642\unit{Mpc},\qquad d_L = 2\times3284 = 6568\unit{Mpc} .
$$

The light travelled for $7.67$ billion years, a light-travel distance $c(t_0 - t_e) = 2353\unit{Mpc}$. Four distances to one object range over a factor of four. A galaxy $30\unit{kpc}$ across covers $0.030/1642 = 1.83\times10^{-5}\unit{rad}$, or $3.8$ arcseconds. The same galaxy at $z = 8$, where $d_A = 982\unit{Mpc}$, would cover $6.3$.

**Supernovae and dark energy.** Type Ia supernovae are nearly standard candles after a correction for how fast they fade. At $z = 0.5$ our model gives $d_L = 2823\unit{Mpc}$ and a distance modulus of $42.25$. A flat universe with matter only has $H = H_0(1 + z)^{3/2}$, for which the integral is elementary:

$$
\chi = \frac{2c}{H_0}\left(1 - \frac{1}{\sqrt{1 + z}}\right) = 1572\unit{Mpc},\qquad d_L = 2358\unit{Mpc} .
$$

The supernova should then look brighter by $5\log_{10}(2823/2358) = 0.39$ magnitudes, a factor of $1.43$ in flux. That real supernovae at such redshifts are too faint for a matter-only universe was the evidence, announced in 1998, for *accelerating expansion*. The value of $H_0$ cancels in this comparison, since both distances scale as $1/H_0$.

## Checks

- **Dimensions.** $c/H$ is $\mathrm{(m/s)/s^{-1} = m}$, and $\dd z$ is a pure number.
- **Small $z$.** At $z = 0.1$ the second-order formula gives $d_L = 461\unit{Mpc}$ and the full integral $460\unit{Mpc}$.
- **No expansion.** For $z \to 0$ at fixed distance all the factors $1 + z$ become 1 and the distances agree.
- **Vacuum only.** For $\Omega_\Lambda = 1$, $H$ is constant and $\chi = cz/H_0$ exactly.

## Common mistakes

- **Asking which distance is the true one.** Use $d_L$ with fluxes, $d_A$ with angles, $\chi$ for maps and volumes.
- **Multiplying the light-travel time by $c$ and using it as a distance in a formula.** It is a time in disguise.
- **Forgetting one of the two factors in the flux.** Energy and arrival rate each contribute $1 + z$.
- **Using $\ell$ as a comoving length in $d_A$.** For a structure that expands with the universe, measured by its comoving size, the right distance is $d_M$.
- **Trusting a distance without its model.** Beyond $z \approx 0.1$ the number depends on the assumed $H_0$ and $\Omega_i$. The redshift does not.

The formulas assume a homogeneous universe. Matter along the line of sight deflects light and makes individual sources slightly brighter or fainter, an effect called *gravitational lensing*.

## Connections

The page joins the [redshift](cosmological-redshift.md) law with the $H(z)$ of the [Friedmann equations](friedmann-equations.md). *Accelerating expansion* applies $d_L$ to supernovae. *CMB anisotropies* applies $d_A$ to a ruler at $z \approx 1090$, and in this way measures the curvature of space.
