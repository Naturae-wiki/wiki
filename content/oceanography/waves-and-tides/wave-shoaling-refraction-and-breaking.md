---
id: oceanography/waves-and-tides/wave-shoaling-refraction-and-breaking
title: "Wave shoaling, refraction and breaking"
summary: "How waves change in shallow water, refraction toward headlands, breaker types and surf zone processes."
prerequisites: [oceanography/waves-and-tides/linear-wave-theory-and-dispersion]
tags: [oceanography, coastal-waves, shoaling, refraction, breaking-waves, surf-zone]
aliases: [shoaling e rifrazione delle onde, frangimento delle onde, frangenti]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Wave shoaling"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Wave_shoaling"
    license: "CC-BY-SA-4.0"
    note: "Constant energy flux between rays, shoaling coefficient, Green's law, constant frequency, 20% rise of the group speed before it falls."
  - title: "Iribarren number"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Iribarren_number"
    license: "CC-BY-SA-4.0"
    note: "Definition and Battjes's limits 0.5 and 3.3 between spilling, plunging and surging or collapsing breakers."
  - title: "Wind wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Wind_wave"
    license: "CC-BY-SA-4.0"
    note: "Breaking in shallow water when the height exceeds 0.8 of the depth; refraction and rays; description of breaker types."
  - title: "Stokes wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stokes_wave"
    license: "CC-BY-SA-4.0"
    note: "Greatest steepness of periodic deep-water waves, H/λ = 0.141, about one seventh."
  - title: "Rip current"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rip_current"
    license: "CC-BY-SA-4.0"
    note: "Radiation stress, setdown and setup, origin of rip currents at gaps in a bar, typical speeds of 0.5 m/s and up to 2.5 m/s."
---

A swell that has crossed an ocean almost unchanged is transformed on its final approach to the coast. Its crests crowd together, swing round to face the beach, rise, steepen and collapse. All this happens because the wave begins to feel the bottom. It slows down, and everything else follows from two bookkeeping rules: the number of crests is conserved, and so, until the wave breaks, is the flux of energy.

## What changes and what does not

Waves feel the bottom where the depth $h$ is less than about half the wavelength. We assume that the depth varies little over one wavelength, that conditions are steady, and that there are no currents. Then the [linear theory](linear-wave-theory-and-dispersion.md) for uniform depth holds locally.

In a steady state as many crests must leave a stretch of water as enter it. So the **period $T$ stays constant**, and with it $\omega=2\pi/T$. The wavenumber $k$ adjusts to satisfy $\omega^2=gk\tanh kh$. As $h$ decreases, $k$ grows, and the wavelength $\lambda=2\pi/k$ and the speed $c=\lambda/T$ shrink together.

## Shoaling: why waves grow

Take waves that travel straight towards a beach with parallel depth contours. The energy per unit area of a wave of height $H$ is $E=\tfrac18\rho gH^2$, and it moves with the group velocity $c_\text{g}$. Neglect reflection, friction on the bottom and wind. In a steady state the flux $Ec_\text{g}$ is then the same at all depths:

$$
\tfrac18\rho gH^2c_\text{g} = \tfrac18\rho gH_0^2c_\text{g0}
\quad\Longrightarrow\quad
K_\text{s} = \frac H{H_0} = \sqrt{\frac{c_\text{g0}}{c_\text{g}}},
$$

where the index $0$ refers to deep water, $c_\text{g0}=gT/4\pi$. The factor $K_\text{s}$ is the **shoaling coefficient**. Energy arriving fast and leaving slowly must pile up, like cars where a motorway narrows.

There is a surprise. The group velocity first *increases* by $20$ per cent as the water gets shallower, before it falls. So the wave first becomes *lower*, down to $0.91\,H_0$ at a depth of about $0.16$ deep-water wavelengths, and only then grows.

In shallow water $c_\text{g}=\sqrt{gh}$, and the flux condition becomes **Green's law**:

$$
H\propto h^{-1/4}.
$$

It is a weak dependence: the depth must fall by a factor of $16$ to double the height. It is the law that governs the approach of [tsunamis](tsunamis.md).

## Refraction: why crests turn towards the shore

If a crest approaches at an angle, the end in shallower water is slower. The other end catches up, and the crest turns to align with the depth contours. This is the [refraction](../../optics/geometrical-optics/reflection-and-refraction.md) of light over again, with a speed that varies smoothly.

For straight parallel contours, take $y$ along the shore. Nothing depends on $y$, so the spacing of crests along $y$ is the same at every depth: $k\sin\theta$ is constant, where $\theta$ is the angle between the direction of travel and the normal to the shore. As $k=\omega/c$ with $\omega$ fixed,

$$
\frac{\sin\theta}c = \frac{\sin\theta_0}{c_0},
$$

which is Snell's law. Since $c\to0$ at the shore, $\theta\to0$: this is why waves arrive nearly parallel to the beach from whatever direction they come.

**Effect on height.** Draw two rays, lines everywhere along the direction of energy travel. Energy does not cross them. If their distance is $b$, the conserved quantity is $\tfrac18\rho gH^2c_\text{g}b$, so

$$
H = H_0K_\text{s}K_\text{r},\qquad K_\text{r} = \sqrt{\frac{b_0}b} .
$$

For parallel contours two rays cut the same length on the shoreline direction, so $b\propto\cos\theta$ and $K_\text{r}=\sqrt{\cos\theta_0/\cos\theta}$, less than one.

On an irregular coast, contours usually follow the shoreline. Shallow water extends seawards off a headland, and rays bend towards it from both sides: $b$ shrinks and waves are higher. In a bay the rays spread and waves are lower. Where the rays converge to half their spacing, the height rises by $\sqrt2$. So headlands tend to be eroded while sand collects in the bays.

![Left: height of a wave relative to deep water against depth, for normal incidence without breaking. It dips below one before it rises. Right: rays of 12 s waves arriving at right angles over an idealised sea bed, traced numerically up to a depth of 3.3 m; the thin wavy lines are the depth contours of 10 and 30 m. Rays gather at the headland and spread in the bays](../../../figures/oceanography/waves-and-tides/shoaling-coefficient-and-refracted-rays.svg)

## Breaking and the types of breaker

Growth ends when the water at the crest moves as fast as the crest itself. In deep water, theory gives a limit of steepness of about $H/\lambda=1/7$. In shallow water the limit is set by the depth: individual waves break when $H$ exceeds roughly $0.8\,h$. The factor varies with the slope of the bed and with the wave, so it is a guide and not a constant.

How they break depends on the slope of the beach compared with the steepness of the wave, summarised by the **Iribarren number**

$$
\xi_0 = \frac{\tan\alpha}{\sqrt{H_0/\lambda_0}},\qquad\lambda_0=\frac{gT^2}{2\pi},
$$

where $\alpha$ is the angle of the bed. Approximate limits for regular waves on a plane beach are:

| Type | $\xi_0$ | Appearance |
|---|---|---|
| Spilling | below 0.5 | foam slides down the front over a long distance |
| Plunging | 0.5 to 3.3 | the crest curls over and falls, enclosing a tube of air |
| Collapsing, surging | above 3.3 | the base rushes up the slope; little foam, much reflection |

The boundaries are gradual, and a natural sea shows several types together.

## The surf zone

Inside the breaker line energy turns into turbulence. But waves also carry momentum, and that is not destroyed: it pushes the water. The flux of shoreward momentum due to the waves is called **radiation stress**. In shallow water, for normal incidence, linear theory gives $S_{xx}=\tfrac32E=\tfrac3{16}\rho gH^2$.

Outside the breakers $S_{xx}$ grows slightly and the mean level drops a little (*setdown*). Inside, it falls, and a slope of the mean surface $\bar\eta$ must balance it. With $x$ towards the shore and $h$ the total depth,

$$
\frac{\dd S_{xx}}{\dd x} = -\rho gh\,\frac{\dd\bar\eta}{\dd x}.
$$

Suppose that the broken waves keep $H=\gamma h$. Then $\dd S_{xx}/\dd x=\tfrac38\rho g\gamma^2h\,\dd h/\dd x$, and

$$
\frac{\dd\bar\eta}{\dd x} = -\tfrac38\gamma^2\,\frac{\dd h}{\dd x}.
$$

The mean level rises towards the beach, the **setup**. Where the waves break unevenly along the shore, for example over a bar with a gap, the setup is uneven too. Water flows towards the gap and out to sea as a **rip current**, typically at $0.5\unit{m/s}$ and at times up to $2.5\unit{m/s}$. Waves that break at an angle also push water along the coast, and drive [longshore currents and drift](../coasts-and-sea-ice/beach-dynamics-and-longshore-drift.md).

## Worked example

Swell with $H_0=2.0\unit{m}$ and $T=12\unit{s}$ has $\lambda_0=225\unit{m}$, $c_0=18.7\unit{m/s}$ and $c_\text{g0}=9.37\unit{m/s}$.

**At $5\unit{m}$ depth, normal incidence.** Solving the dispersion relation gives $\lambda=82\unit{m}$, $c=6.84\unit{m/s}$ and $c_\text{g}=6.53\unit{m/s}$. So $K_\text{s}=\sqrt{9.37/6.53}=1.20$ and $H=2.4\unit{m}$.

**The same with $\theta_0=40^\circ$.** Snell's law gives $\sin\theta=0.643\times6.84/18.7=0.235$, so $\theta=13.6^\circ$. Then $K_\text{r}=\sqrt{0.766/0.972}=0.89$ and $H=2.1\unit{m}$.

**Breaking.** For normal incidence, $2.0\,K_\text{s}(h)=0.8\,h$ is satisfied at $h=3.3\unit{m}$, with $H=2.6\unit{m}$. On a beach with slope $1/50$, $\xi_0=0.020/\sqrt{2.0/225}=0.21$: spilling breakers, $160\unit{m}$ from the shore. On a slope of $1/10$, $\xi_0=1.1$: plunging.

**Setup.** With $\gamma=0.8$, $\tfrac38\gamma^2=0.24$. From the breaker line to the water's edge the mean level rises by $0.24\times3.3=0.8\unit{m}$. This is an upper estimate for regular waves: in a natural sea waves break over a range of depths and $\gamma$ is smaller.

*Check.* Green's law alone, from $5\unit{m}$ to $3.3\unit{m}$, gives a growth of $(5/3.3)^{1/4}=1.11$, close to the $2.63/2.40=1.10$ found. The energy flux, $\tfrac18\rho gH_0^2c_\text{g0}=47\unit{kW}$ per metre of beach, ends up almost wholly as turbulence, and finally as a very small heating of the water.

## Common mistakes and limits

- **"The wave slows because of friction."** The slowing is contained in the frictionless dispersion relation. Friction removes energy but is not the cause.
- **Thinking that every approach to shallow water raises the wave at once.** At first it falls slightly.
- **Using linear theory up to the breaking point.** Near breaking, crests are sharp and high, and linear heights are too low.
- **Forgetting diffraction.** Ray theory gives infinite height where rays cross and no waves behind a breakwater. In reality energy also spreads sideways along the crests.

## Connections

The incoming waves are described by their [spectrum](wave-spectra-and-sea-state.md), and each period refracts differently: long swell feels the bottom earliest and turns most. Sand moved by the surf shapes the beach, which in turn decides how the next waves break.
