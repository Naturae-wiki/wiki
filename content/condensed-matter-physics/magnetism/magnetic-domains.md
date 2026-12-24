---
id: condensed-matter-physics/magnetism/magnetic-domains
title: Magnetic domains
summary: Regions of uniform magnetization separated by domain walls, accounting for hysteresis in ferromagnets.
prerequisites:
- condensed-matter-physics/magnetism/ferromagnetism-and-antiferromagnetism
tags: [magnetism, magnetic-domains, domain-walls, hysteresis, magnetic-anisotropy]
aliases: [domini magnetici, domini di Weiss, isteresi magnetica]
references:
  - title: Magnetic domain
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magnetic_domain
    license: CC-BY-SA-4.0
    note: Checked why domains form, the balance of wall and field energy, wall motion in an applied field and the pinning of walls at lattice defects.
  - title: Domain wall (magnetism)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Domain_wall_(magnetism)
    license: CC-BY-SA-4.0
    note: Checked Bloch and Néel walls, the exchange-anisotropy balance, a typical width of 100 to 150 atoms, and pinning with Barkhausen noise.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An iron nail at room temperature is far below its Curie temperature, so its moments should be aligned. Yet it does not usually attract another nail. A modest field turns it into a strong magnet, and after the field is removed part of the effect remains. All three facts have one explanation. The moments are aligned locally, in regions called **domains**, but different domains point in different directions. A field does not create the magnetization. It rearranges domains that were already there.

## The idea in words

Exchange acts between neighbouring atoms and wants the whole crystal magnetized in one direction. But a uniformly magnetized body is a magnet with poles on its surface, and it fills the space around it with a field. That field costs energy, in proportion to the volume of the body. If the body divides into regions with opposite magnetization, north and south poles alternate on its surface and the outside field shrinks to a thin layer.

The price is the boundary between regions, the **domain wall**, where neighbouring spins are not parallel. This cost grows only with the area of the walls. In a large body, volume beats area and domains form. In a very small particle, area beats volume and it stays a single domain.

Inside a wall the magnetization does not jump. It turns gradually, over many atoms, because a slow turn is cheap in exchange energy. What stops the wall from spreading without limit is **magnetic anisotropy**: spin–orbit coupling makes the energy depend on the direction of the moments relative to the crystal. A wide wall contains many moments pointing along unfavourable directions.

![Left: magnetization across a wall, along the easy axis (solid) and in the wall plane (dashed). Centre: energy per unit area of a cobalt plate 10 micrometres thick against domain width; the wall energy (dashed) and the stray-field energy (dotted) add up to a curve with a minimum at 0.64 micrometres. Right: calculated loop of a model wall moving through random obstacles, for rising (solid) and falling (dashed) field, with its jumps](../../../figures/condensed-matter-physics/magnetism/wall-domains-and-hysteresis.svg)

## Precise statement

On scales much larger than an atom, describe the magnet by a magnetization of fixed length $M_\text s$, the **saturation magnetization** in $\mathrm{A/m}$, whose direction varies in space. Take a crystal with one **easy axis**, and let $\theta$ be the angle between the magnetization and that axis. For variation along $x$ only, the exchange and anisotropy energies per unit volume are

$$
u = A\left(\frac{\dd\theta}{\dd x}\right)^2+K\sin^2\theta
$$

- $A$ is the **exchange stiffness**, in $\mathrm{J/m}$;
- $K>0$ is the **anisotropy constant**, in $\mathrm{J/m^3}$.

A wall between domains with $\theta = 0$ and $\theta = \pi$ then has the thickness parameter and the energy per unit area

$$
\Delta = \sqrt{\frac AK},\qquad\sigma = 4\sqrt{AK}
$$

The third energy is **magnetostatic**. A surface with its normal along the magnetization carries a density of magnetic poles $M_\text s$. For a wide plate magnetized perpendicular to its faces the resulting energy per unit volume is $K_\text d = \frac12\mu_0M_\text s^2$, where $\mu_0$ is the vacuum permeability.

**Where $A$ comes from.** In the Heisenberg model a bond between spins at a small angle $\phi$ costs $JS^2(1-\cos\phi)\approx\frac12JS^2\phi^2$, with each pair counted once. In a simple cubic lattice of spacing $a$ there is one bond along $x$ in each volume $a^3$, and $\phi = a\,\dd\theta/\dd x$. Hence $A = JS^2/2a$. With the convention $-2J'$ per pair, also common, this reads $J'S^2/a$.

## Derivation of the wall

The energy per unit area is $\sigma = \int_{-\infty}^\infty u\,\dd x$, and the best $\theta(x)$ minimizes it. Complete the square:

$$
u = \left(\sqrt A\,\frac{\dd\theta}{\dd x}-\sqrt K\sin\theta\right)^2+2\sqrt{AK}\,\sin\theta\,\frac{\dd\theta}{\dd x}
$$

The last term integrates to $2\sqrt{AK}\int_0^\pi\sin\theta\,\dd\theta = 4\sqrt{AK}$, whatever the shape of the wall. The square is never negative. So $\sigma\ge4\sqrt{AK}$, with equality when the bracket vanishes everywhere:

$$
\frac{\dd\theta}{\dd x} = \frac{\sin\theta}\Delta\quad\Rightarrow\quad\cos\theta = -\tanh\frac x\Delta,\qquad\sin\theta = \frac1{\cosh(x/\Delta)}
$$

for a wall centred at $x = 0$. (The figure shows the mirror image, from $-M_\text s$ to $+M_\text s$.) Differentiating $\cos\theta$ confirms it: $-\sin\theta\,\dd\theta/\dd x = -1/[\Delta\cosh^2(x/\Delta)] = -\sin^2\theta/\Delta$. At the centre the angle changes at the rate $1/\Delta$, so $\pi\Delta$ is the usual measure of the wall width. Exchange and anisotropy contribute equally, $2\sqrt{AK}$ each.

We assumed that the magnetization turns within the plane of the wall. No poles then appear inside the material. This is a **Bloch wall**. In very thin films the spins can instead turn through the wall normal, a **Néel wall**, to avoid poles on the film surfaces.

## How wide are the domains?

Take a plate of thickness $t$ whose easy axis is perpendicular to its faces, divided into stripes of width $w$ magnetized alternately up and down. There is one wall for each width $w$, so the wall energy per unit area of plate is $\sigma t/w$.

The poles on one face form a square wave of height $\pm M_\text s$ and period $2w$. Its Fourier components have wave numbers $k_p = p\pi/w$ and amplitudes $4M_\text s/\pi p$, with $p$ odd. A surface density of poles $m\cos kx$ produces a potential that decays as $e^{-k|z|}$ on both sides, and its energy per unit area is $\mu_0m^2/8k$. Adding all components and both faces, for $t$ larger than $w$ so that the faces do not influence each other,

$$
\frac E{\text{area}} = \frac{\sigma t}w+C\mu_0M_\text s^2w,\qquad
C = \frac4{\pi^3}\sum_{p\ \text{odd}}\frac1{p^3} = 0.136
$$

One term falls with $w$ and the other rises. The minimum is where they are equal:

$$
w = \sqrt{\frac{\sigma t}{C\mu_0M_\text s^2}}
$$

The width grows as the square root of the thickness.

## Worked example: cobalt

Hexagonal cobalt has one easy axis. Rounded values are $A = 3\times10^{-11}\unit{J/m}$, $K = 4.5\times10^5\unit{J/m^3}$ and $M_\text s = 1.44\times10^6\unit{A/m}$.

- **Wall.** $\Delta = 8.2\unit{nm}$ and $\pi\Delta = 26\unit{nm}$, about a hundred atoms. The energy is $\sigma = 4\sqrt{13.5\times10^{-6}} = 1.5\times10^{-2}\unit{J/m^2}$.
- **Plate of $10\unit{\mu m}$.** Here $\mu_0M_\text s^2 = 2.6\times10^6\unit{J/m^3}$, so $w = 0.64\unit{\mu m}$. The energy is $0.46\unit{J/m^2}$. Without domains it would be $K_\text dt = 13\unit{J/m^2}$, almost thirty times more.
- **Small sphere.** A uniformly magnetized sphere of radius $R$ has magnetostatic energy $\frac16\mu_0M_\text s^2\cdot\frac43\pi R^3$. Two opposite halves save roughly half of it and need a wall of area $\pi R^2$. The two balance at $R = 9\sigma/\mu_0M_\text s^2 = 51\unit{nm}$. Smaller particles remain single domains.

These are estimates. In particular, $K$ is smaller than $K_\text d$ here, so the magnetization near the faces tilts and reduces the poles, which the calculation ignores. In thick plates the stripes also branch into finer ones near the surface.

## Hysteresis

Apply a field $H$ along the easy axis. Moving a wall by $\dd x$ reverses a layer of that thickness and gains the energy $2\mu_0M_\text sH\,\dd x$ per unit area. So the field presses on the wall with a pressure $2\mu_0M_\text sH$, and favourable domains grow.

In a perfect crystal an infinitely weak field would be enough to set the wall in motion, until the growing stray field stopped it. In a real one the wall energy depends on position, because impurities, grain boundaries and strains make $A$ and $K$ vary. The wall sits in a minimum of $\sigma(x)$ and leaves it only when

$$
2\mu_0M_\text sH>\left(\frac{\dd\sigma}{\dd x}\right)_\text{max}
$$

Then it jumps to the next obstacle, and the energy released becomes heat. The jumps can be heard as noise in a coil around the sample, the **Barkhausen effect**. When the field is reduced, the walls are held by new obstacles and do not retrace their path. This lag is **hysteresis**:

- the magnetization left at $H = 0$ is the **remanence**;
- the reverse field that brings the magnetization to zero is the **coercive field** $H_\text c$;
- the area of the loop, $\mu_0\oint H\,\dd M$, is the energy per unit volume turned into heat in each cycle.

Transformer cores need movable walls and narrow loops. Permanent magnets need the opposite: high anisotropy and either strong obstacles or grains in which reversed domains hardly form. Without walls all moments would have to turn together, which for a field along the easy axis requires $\mu_0H = 2K/M_\text s$, or $0.625\unit T$ for cobalt. Real coercive fields are usually well below this bound, because reversal begins at some defect and spreads.

## Checks

**Dimensions.** $\sqrt{A/K}$ is $\sqrt{\mathrm{(J/m)/(J/m^3)}} = \mathrm m$, and $\sqrt{AK}$ is in $\mathrm{J/m^2}$.

**Weak anisotropy.** For $K\to0$ the width diverges and the energy vanishes: a turn can be spread as thinly as one likes, as on the [Heisenberg model](heisenberg-and-ising-models.md) page.

**Strong anisotropy.** When $\Delta$ falls below the lattice spacing the continuum formula fails, and one returns to the sharp wall of the Ising model.

**Loss.** A nearly rectangular loop with $M_\text s = 1.7\times10^6\unit{A/m}$ and $H_\text c = 80\unit{A/m}$, values of the size found in iron, has area $4\mu_0M_\text sH_\text c = 0.7\unit{kJ/m^3}$. At $50\unit{Hz}$ this is $34\unit{kW/m^3}$.

## Common mistakes

- **Thinking that an unmagnetized piece of iron has disordered moments.** Each domain carries the full spontaneous magnetization of that temperature. This order within a domain is lost at $T_\text c$.
- **Confusing domains with crystal grains.** One grain can hold many domains.
- **Attributing domains to exchange.** Exchange opposes them. The magnetic field energy, negligible between two atoms, wins because it has long range.
- **Speaking of the loop of a material as a constant.** Remanence and coercive field depend on shape, grain size and treatment. $T_\text c$ and $M_\text s$ do not, or hardly.

## Connections

The page applies the exchange coupling of [ferromagnetism](ferromagnetism-and-antiferromagnetism.md) to scales of nanometres and more. The exchange stiffness is the same quantity that fixes the energy of long *spin waves*. The competition between a surface energy and a field energy returns in *type-II superconductors*, where the field enters as a lattice of *vortices*.
