---
id: extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/blazars-and-superluminal-motion
title: Blazars and superluminal motion
summary: Jets pointed close to our line of sight, relativistic beaming, apparent superluminal motion and rapid variability.
prerequisites: [extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/radio-galaxies, relativity/special-relativity/relativistic-doppler-effect]
tags: [extragalactic-astronomy, active-galaxies, jets, relativistic-beaming, special-relativity]
aliases: [blazar, moto superluminale, velocità superluminale apparente]
references:
  - title: "Kinematics of Parsec-Scale Jets of Gamma-Ray Bright Blazars at 43 GHz during Ten Years of the VLBA-BU-BLAZAR Program"
    author: Weaver et al.
    url: https://arxiv.org/abs/2202.12290
    license: CC-BY-4.0
    note: Checked the data of 3C 66A, the range of apparent speeds, typical Lorentz factors and viewing angles, the variability method, the slow-knot problem and the 290 TeV neutrino.
  - title: "Blazar"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Blazar
    license: CC-BY-SA-4.0
    note: Checked the origin of the name in 1978, the history of BL Lacertae, the two classes, the two spectral components and the exponents of beaming.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Turn a [radio galaxy](radio-galaxies.md) until one of its jets points almost straight at the Earth, and it changes beyond recognition. The long lobes are seen end-on and shrink to a halo. The near jet, whose plasma rushes towards us at almost the speed of light, becomes so bright that it can outshine the rest of the galaxy. Its flares, which take years where they happen, reach us squeezed into weeks. Knots in it seem to cross the sky faster than light. Such an object is a **blazar**. Little of this strangeness lies in the source. It comes from the direction we look from, and special relativity is enough to undo the effect and recover the true speed of the jet.

## Two kinds of blazar

BL Lacertae was catalogued as a variable star long before anyone suspected a galaxy. In 1968 it was matched to a radio source, and in 1974 faint signs of a surrounding galaxy were found. The name *blazar*, proposed by Edward Spiegel in 1978, blends "BL Lac" and "quasar" and covers two classes. **BL Lac objects** have weak emission lines or none. **Flat-spectrum radio quasars** show the strong broad lines of a [quasar](quasars.md).

Both have a spectrum with two broad humps. The lower one, from radio waves up to visible light or X-rays, is synchrotron emission, as its polarization shows. The upper one reaches gamma rays and is usually explained by [inverse Compton scattering](../../astrophysics/radiative-processes/inverse-compton-scattering.md), in which the same electrons strike photons and raise their energy.

## Faster than light across the sky

Networks of radio telescopes spread over a continent resolve blazar jets on scales of parsecs. They show a bright stationary *core* and *knots* that leave it. The knots' angular motion, multiplied by the distance, often gives many times $c$.

The reason is that a fast knot almost keeps up with its own light. Let it move at $v = \beta c$ at an angle $\theta$ to the line of sight, and let it flash twice, a time $\Delta t$ apart in the galaxy's frame. Between flashes it moves $v\Delta t\sin\theta$ across the sky and $v\Delta t\cos\theta$ towards us. The second flash has that much less distance to cover, so the two arrive separated by only $\Delta t(1-\beta\cos\theta)$. The apparent transverse speed, in units of $c$, is

$$
\beta_\text{app} = \frac{\beta\sin\theta}{1-\beta\cos\theta}.
$$

![Positions to scale for a knot moving at 0.9 of the speed of light, 26 degrees from the line of sight. When the second flash leaves, the first is only 1.9 light-years ahead of it, although ten years have passed. An observer far to the right sees the knot shift by 3.9 light-years in 1.9 years.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/superluminal-light-fronts.svg)

For fixed $\beta$ the derivative with respect to $\theta$ vanishes when $\cos\theta(1-\beta\cos\theta) = \beta\sin^2\theta$, that is, when $\cos\theta = \beta$. Then $\sin\theta = 1/\Gamma$, where $\Gamma = (1-\beta^2)^{-1/2}$ is the Lorentz factor of the knot, and

$$
\beta_\text{app,max} = \frac{\beta/\Gamma}{1-\beta^2} = \beta\Gamma .
$$

So an observed $\beta_\text{app}$ sets a floor, $\Gamma\ge\sqrt{1+\beta_\text{app}^2}$, whatever the angle. **Limits.** At $\theta = 90^\circ$ the formula gives $\beta$, the true speed. At $\theta = 0$ it gives zero: a knot coming exactly at us does not move across the sky. For $\beta\ll1$ it becomes $\beta\sin\theta$, ordinary projection.

## Brighter by the third power

The [relativistic Doppler effect](../../relativity/special-relativity/relativistic-doppler-effect.md) multiplies frequencies by the **Doppler factor**

$$
\delta = \frac{1}{\Gamma(1-\beta\cos\theta)} .
$$

Brightness changes by a much higher power. Count photons from a knot. Each has its energy multiplied by $\delta$. They arrive at a rate multiplied by $\delta$, for the same reason. And they are crowded into a smaller solid angle. Differentiating the aberration formula $\cos\theta' = (\cos\theta-\beta)/(1-\beta\cos\theta)$, where $\theta'$ is the angle in the knot's frame,

$$
\frac{\dd\Omega'}{\dd\Omega} = \frac{\dd\cos\theta'}{\dd\cos\theta} = \frac{1-\beta^2}{(1-\beta\cos\theta)^2} = \delta^2 .
$$

The total flux therefore grows as $\delta\cdot\delta\cdot\delta^2 = \delta^4$. The flux density, which is flux per unit frequency, loses one power because the frequency band is stretched by $\delta$. We also observe light emitted at the lower frequency $\nu/\delta$, and if the spectrum is $S_\nu\propto\nu^{-s}$ this gives a factor $\delta^s$. For a single knot the result is $S_\nu\propto\delta^{3+s}$, and for a continuous steady jet, in which fewer emitting regions are in view at one time, $\delta^{2+s}$.

![Flux density of a knot with a flat spectrum, relative to a source at rest, against viewing angle, for a Lorentz factor of 10. Within 5.7 degrees the approaching jet (solid) is brightened a thousand times or more, while its receding twin (dashed) is dimmed about eight thousand times. Seen from the side both are dimmed equally.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/beaming-jet-counterjet.svg)

This explains why blazar jets look one-sided, and why blazars are easy to find although they must be rare. If jets come in opposite pairs that point at random, the chance that one lies within $1/\Gamma$ of our direction is $1-\cos(1/\Gamma)\approx1/2\Gamma^2$. For $\Gamma = 10$ that is one in 200. Each blazar stands for a couple of hundred similar objects pointing elsewhere, many of which we know as radio galaxies.

## Worked example: a knot in 3C 66A

The BL Lac object 3C 66A was followed at $43\unit{GHz}$ with the Very Long Baseline Array. Between early 2014 and late 2015, for $1.78$ years, a knot called B4 moved away from the core at $\mu = 0.751$ milliarcseconds per year. The authors adopt a redshift $z = 0.444$, which is not confirmed, and a luminosity distance $D_L = 2.458\unit{Gpc}$.

- **Apparent speed.** Lengths follow from the angular diameter distance $D_L/(1+z)^2$, and our clock intervals are longer by $1+z$ than those at the galaxy, so $\beta_\text{app} = \mu D_L/[c(1+z)]$. With $\mu = 3.64\times10^{-9}\unit{rad}$ per year and $D_L = 8.02\times10^9$ light-years, $\beta_\text{app} = 20.2$. Hence $\Gamma\ge20.2$.
- **Doppler factor.** The knot also faded. If its radio light cannot change faster than light crosses it, and the measured angular size gives the crossing time, the ratio of the two times yields $\delta$. The authors find $\delta = 12.3\pm2.8$.
- **Speed and angle.** The definitions of $\beta_\text{app}$ and $\delta$ can be solved together:

$$
\Gamma = \frac{\beta_\text{app}^2+\delta^2+1}{2\delta} = 22.8,\qquad
\tan\theta = \frac{2\beta_\text{app}}{\beta_\text{app}^2+\delta^2-1} = 0.0724,\quad \theta = 4.1^\circ .
$$

- **True speed.** $\beta = \sqrt{1-1/22.8^2} = 0.99904$. Check: $\beta\sin\theta/(1-\beta\cos\theta)$ returns $20.2$.
- **True duration.** Since $1/(1-\beta\cos\theta) = \Gamma\delta = 280$, the $1.78/1.444 = 1.23$ years at the galaxy's distance correspond to $345$ years of travel. In that time the knot travelled about $106\unit{pc}$, which in projection on the sky is $7.6\unit{pc}$.

A film of a third of a millennium was shown to us in under two years. This is where the rapid variability comes from.

## How fast, and how fast can it flicker?

In that survey of 38 active galaxies, apparent speeds range from almost zero to $78c$. Flat-spectrum quasars have on average $\Gamma\approx16$ and $\theta\approx4^\circ$, BL Lac objects $\Gamma\approx5.5$ and $\theta\approx3^\circ$, with a wide spread in both classes. Two radio galaxies in the sample have $\theta\approx16^\circ$. The angles of the quasars are close to $1/16\unit{rad} = 3.6^\circ$, roughly as expected if we select jets by brightness.

Variability gives a second handle. A region of radius $R$ cannot change coherently in less than $R/c$ in its own frame, and we receive this change shortened by $\delta$ and stretched by $1+z$, so

$$
R\lesssim\frac{c\,\delta\,t_\text{var}}{1+z}.
$$

Blazars vary within hours. For $t_\text{var} = 3\unit h$ and $\delta = 10$, at small $z$, $R\lesssim3.2\times10^{13}\unit m$, or $220\unit{AU}$. Forgetting $\delta$ would give $22\unit{AU}$. The Schwarzschild radius of a black hole of $10^8\,M_\odot$ is $2\unit{AU}$, so the flaring region is remarkably small for something that may lie parsecs away from the hole. Not everything fits. In some blazars with violent gamma-ray flares, such as Markarian 421, the radio knots crawl at modest apparent speeds. One idea is a fast central *spine* inside a slower *sheath*, with the radio telescopes seeing mostly the sheath.

In September 2017 a neutrino of about $290\unit{TeV}$ arrived from the direction of TXS 0506+056 while that blazar was flaring, a hint that such jets accelerate protons as well as electrons.

## Common mistakes and limits

- **"The knot outruns light."** It lags behind its own light at every instant. Only the *apparent* speed, built from arrival times, exceeds $c$.
- **"The largest apparent speed is for a jet pointing straight at us."** That jet is brightest, but its apparent speed is zero. The peak is at $\theta\approx1/\Gamma$.
- **"The pattern is the plasma."** A knot may be a shock moving through the jet. Its speed and that of the emitting gas can differ.
- **Forgetting the redshift.** The factor $1+z$ belongs in both the speed and the size limit.
- **"Blazars are more powerful than radio galaxies."** The luminosity computed as if they shone equally in all directions is inflated by a high power of $\delta$.

## Connections

The jets and their power are the subject of [radio galaxies](radio-galaxies.md); here only the viewpoint changed. The unified picture that also orders the types by their dusty surroundings is in [active galactic nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md), and *Seyfert galaxies* applies it to weaker nuclei. The same beaming, with much larger Lorentz factors, governs [gamma-ray bursts](../../astrophysics/high-energy-astrophysics/gamma-ray-bursts.md), and blazars are candidate sources of [astrophysical neutrinos](../../astrophysics/high-energy-astrophysics/astrophysical-neutrinos.md).
