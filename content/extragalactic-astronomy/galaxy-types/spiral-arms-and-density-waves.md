---
id: extragalactic-astronomy/galaxy-types/spiral-arms-and-density-waves
title: Spiral arms and density wave theory
summary: Why spiral arms persist, the winding problem, density waves, swing amplification and grand-design versus flocculent spirals.
prerequisites: [extragalactic-astronomy/galaxy-types/spiral-galaxies, astrophysics/galaxies/galactic-dynamics]
tags: [extragalactic-astronomy, galaxies, spiral-galaxies, galactic-dynamics, density-waves]
aliases: [bracci a spirale, onde di densità, teoria delle onde di densità]
references:
  - title: "Spirals in galaxies"
    author: Sellwood and Masters (2022)
    url: https://arxiv.org/abs/2110.05615
    license: CC-BY-4.0
    note: Checked arm numbers, arm contrast, trailing arms, the Lin-Shu relation, resonances, swing amplification, tidal and bar driving, recurrent modes, the role of gas and flocculent spirals.
  - title: "Astronomy 2e, Spiral Structure"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59954/index.cnxml
    license: CC-BY-4.0
    note: Checked differential rotation, the winding problem and the arms of the Milky Way.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On a busy motorway a slow lorry gathers a knot of dense traffic behind it. Cars enter the knot from behind, crawl, and leave at the front. The knot moves with the lorry, at its own speed, although it is made of different cars from one minute to the next. In the **density wave** picture a spiral arm is a knot of this kind: a region where the orbits of stars and gas crowd together, through which they pass. The comparison stops at the cause. In a galaxy there is no lorry. The crowding is produced by gravity, much of it the gravity of the crowd itself. How arms arise and how long they last is still not settled.

## Describing an arm

The **pitch angle** $\alpha$ is the angle between the arm and the circle that crosses it at the same radius. A tightly wound arm has a small $\alpha$. If the arm's azimuth $\varphi$ changes by $\dd\varphi$ over a step $\dd R$ in radius, then

$$
\cot\alpha = R\left|\frac{\dd\varphi}{\dd R}\right| .
$$

A pattern with $m$ equal arms repeats after $2\pi R/m$ along the circle, so neighbouring arms are separated in radius by about $2\pi R\tan\alpha/m$ when $\alpha$ is small. In nearly all galaxies where the sense could be checked the arms are **trailing**: their outer ends point against the rotation. In a sample of more than 6000 bright spirals, 62 percent had two arms, 20 percent three and 6.5 percent four.

## The winding problem

Suppose an arm were made of the same stars for ever. Paint a straight radial line on the disc at $t = 0$. A star at radius $R$ circles at angular speed $\Omega(R)$, so after a time $t$ the line has the shape $\varphi = \Omega(R)\,t$, and

$$
\cot\alpha = R\,t\left|\frac{\dd\Omega}{\dd R}\right| = \frac{Vt}{R},
$$

where the last step holds for a flat rotation curve, $\Omega = V/R$. Take $V = 220\,\mathrm{km/s}$ and $R = 8\,\mathrm{kpc}$, and recall that $1\,\mathrm{km/s}$ is $1.02\,\mathrm{kpc}$ per billion years. After one billion years $\cot\alpha = 28$ and $\alpha = 2.0^\circ$. Two such arms would be $0.9\,\mathrm{kpc}$ apart. After ten billion years $\alpha = 0.2^\circ$ and the spacing is $90\,\mathrm{pc}$: no arms would be visible. Real arms are far more open: two estimates for the Milky Way give $10^\circ$ and $12^\circ$, and in a sample of 200 spirals angles from $15^\circ$ to $50^\circ$ were common. The material line passes through $15^\circ$, where $\cot\alpha = 3.7$, after only $0.13$ billion years, less than one orbit.

Differential rotation makes spirals easily and destroys them quickly. Since most large disc galaxies show arms, either arms are not material, or they are constantly made anew, or both.

![First three pictures: two straight lines of stars in a disc that turns anticlockwise at 220 km/s at every radius, at the start and after 50 and 250 million years; they become ever tighter trailing spirals. Last picture: a set of oval orbits, each turned slightly with respect to its neighbour; two spiral arms appear where the ovals crowd together, although each star keeps to its own oval.](../../../figures/extragalactic-astronomy/galaxy-types/spiral-arm-winding.svg)

## A pattern with its own speed

Let the spiral turn rigidly at one angular speed at all radii, the **pattern speed** $\Omega_\text p$. A rigid pattern does not wind up. Stars move through it at the relative rate $\Omega(R)-\Omega_\text p$. Where the two rates agree lies **corotation**. Inside it stars and gas overtake the arms from behind; outside it the arms overtake them.

Why should orbits crowd into a pattern at all? A nearly circular orbit oscillates in radius with the epicyclic frequency $\kappa$. Seen by an observer turning at $\Omega_\text p$, the star advances in azimuth at the rate $\Omega-\Omega_\text p$. If it completes one turn in this frame while it oscillates in radius $m$ times, its path closes into an oval ($m = 2$) or a figure with $m$ lobes. That requires $\kappa = m(\Omega-\Omega_\text p)$, or

$$
\Omega_\text p = \Omega-\frac\kappa m .
$$

For $m = 2$ and a flat rotation curve, $\kappa = \sqrt2\,\Omega$ gives $\Omega-\kappa/2 = 0.29\,\Omega$. Nested ovals, each turned a little relative to its neighbour, produce two spiral arms, as in the figure. Left alone, such a pattern still winds, because $0.29\,\Omega$ varies with radius, but it does so 3.4 times more slowly than a material arm.

## Gravity closes the gap

C. C. Lin and Frank Shu showed in the 1960s how self-gravity can remove the remaining winding. For ripples in a thin gas disc, [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md) quotes $\omega^2 = \kappa^2-2\pi G\Sigma|k|+c_s^2k^2$, with $\Sigma$ the mass per unit area, $c_s$ the sound speed and $k$ the wavenumber. A star or cloud circling at $\Omega$ meets the crests of an $m$-armed pattern with frequency $m(\Omega_\text p-\Omega)$. For tightly wound arms this takes the place of $\omega$:

$$
m^2(\Omega_\text p-\Omega)^2 = \kappa^2-2\pi G\Sigma|k|+c_s^2k^2 .
$$

At each radius the equation can be solved for the $k$ that lets the wave turn at the common speed $\Omega_\text p$, and $\cot\alpha = |k|R/m$ then gives the shape. In a stellar disc random motions weaken the gravity term instead of adding a pressure term, and the reasoning is the same.

**A check.** When $k\to0$ gravity and pressure drop out and $m(\Omega_\text p-\Omega) = \pm\kappa$. These are the **Lindblad resonances**, where the arms push a star in step with its own radial oscillation. In a stellar disc the right-hand side never exceeds $\kappa^2$, so steady waves are confined between the inner resonance, $\Omega-\kappa/m = \Omega_\text p$, and the outer one, $\Omega+\kappa/m = \Omega_\text p$. Waves that arrive there are absorbed, and the stars gain random motion. If $Q>1$ the right-hand side also stays above zero, so steady tightly wound waves are excluded from a zone around corotation, where the left-hand side vanishes. Here $Q$ is Toomre's measure of stability, from the same page.

The relation says that a steady wave *can* exist. It does not say what starts it or keeps it going, and it treats leading and trailing arms alike.

## Worked example: a two-armed pattern

Take a flat rotation curve with $V = 220\,\mathrm{km/s}$ and assume $\Omega_\text p = 20\,\mathrm{km\,s^{-1}\,kpc^{-1}}$.

1. *Corotation.* $V/R = \Omega_\text p$ gives $R = 220/20 = 11.0\,\mathrm{kpc}$.
2. *Lindblad resonances.* $R = \left(1\mp1/\sqrt2\right)\times11.0 = 3.2$ and $18.8\,\mathrm{kpc}$. For four arms, $\kappa/4$ replaces $\kappa/2$ and the limits close in to $7.1$ and $14.9\,\mathrm{kpc}$.
3. *Passing through.* At $6\,\mathrm{kpc}$, $\Omega = 36.7$, so material gains on the pattern at $16.7\,\mathrm{km\,s^{-1}\,kpc^{-1}}$, or $100\,\mathrm{km/s}$. It goes from one arm to the next, half a turn, in $\pi/16.7$ in these units, about $184$ million years.
4. *Leaving the arm.* If $\alpha = 15^\circ$, the speed at right angles to the arm is $100\sin15^\circ = 26\,\mathrm{km/s}$. A star born in the arm is $0.26\,\mathrm{kpc}$ from the crest after 10 million years. The most massive stars die within a few million years, so they never get far. This is why arms are traced by blue stars and glowing hydrogen, and why, for a steady pattern, slightly older stars should lie downstream inside corotation.

![Angular speeds in a galaxy with a flat rotation curve of 220 km/s. The solid curve is the orbital rate, the dashed and dotted curves are the orbital rate minus and plus half the epicyclic frequency. A two-armed pattern turning at 20 km/s per kpc (horizontal line) meets them at the inner Lindblad resonance at 3.2 kpc, corotation at 11 kpc and the outer Lindblad resonance at 18.8 kpc.](../../../figures/extragalactic-astronomy/galaxy-types/spiral-pattern-resonances.svg)

## Swing amplification

An open arm behaves differently from a tight one. Shear turns a leading ripple into a trailing one. While it swings through the open position it turns in the same sense as the stars on their epicycles, and at a similar rate. Stars therefore stay in the crest for longer than usual, its gravity has time to pull more of them in, and the ripple grows. This **swing amplification** explains the preference for trailing arms.

Its strength depends on Toomre's $Q$, on the shear, and on the ratio of the arm spacing along the circle to a natural length of the disc:

$$
X = \frac{2\pi R/m}{\lambda_\text{crit}},\qquad \lambda_\text{crit} = \frac{4\pi^2G\Sigma}{\kappa^2} .
$$

For a flat curve and $Q = 1.2$, the gain can exceed $100$ for $X$ between 1 and 2, and is less than 2 for $X>3$. With $\Sigma = 50\,M_\odot\,\mathrm{pc^{-2}}$ at $R = 8\,\mathrm{kpc}$ and $\kappa = \sqrt2\times27.5 = 38.9\,\mathrm{km\,s^{-1}\,kpc^{-1}}$, $\lambda_\text{crit} = 5.6\,\mathrm{kpc}$. Two arms give $X = 4.5$, a feeble response, and five arms $X = 1.8$, a strong one. Heavy discs favour two or three arms, light discs in heavy halos many.

## What makes real arms

**Grand-design** spirals have two long, symmetric arms. **Flocculent** ones have many short, patchy pieces, probably local instabilities of a light, cool layer rich in gas. Many galaxies lie in between.

Some patterns are provoked. The arms of M51 and M81 are responses to a passing companion, and some may be driven by a bar. But simulated discs with neither also grow spirals. In many of these simulations each pattern lasts several rotations and then gives way to others, whose seeds it left at its resonances. The rival view, a single quasi-steady wave that lives for many rotations, was long the standard one and is still defended. Observations of age gradients across arms, which could decide, disagree with one another.

Gas matters in every version. Each episode heats the stellar disc, and simulated heavy discs without gas lose their arms after about ten rotations. Gas radiates its random energy away and forms new stars on cool orbits, which keeps the disc responsive.

## Common mistakes

- **"Arms are where the stars are."** In the near infrared arms are typically two to three times brighter than their surroundings, and the contrast in mass is smaller. Blue images exaggerate it.
- **"Density waves are sound waves."** Pressure is not the main force. The restoring agent is rotation, through $\kappa$, and gravity aids the crowding.
- **"The arms turn with the stars."** A steady pattern does so only at corotation.
- **"Density wave" means "permanent".** A wave may also be short-lived.

## Where this leads

The page rests on the discs of [spiral galaxies](spiral-galaxies.md). *Galactic bars and secular evolution* follows the angular momentum that arms and bars carry outwards, and tidal arms return with *galaxy interactions*.
