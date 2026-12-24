---
id: plasma-physics/waves-and-instabilities/mhd-instabilities
title: MHD instabilities
summary: "Macroscopic instabilities of magnetized plasmas such as kink, sausage and interchange modes."
prerequisites: [plasma-physics/magnetohydrodynamics/mhd-equations]
tags: [plasma-physics, plasma, magnetohydrodynamics, instability, kink, interchange, magnetic-confinement]
aliases: [instabilità magnetoidrodinamiche, instabilità a salsiccia e a kink, instabilità di scambio]
references:
  - title: "Magnetic kink instability of jet-wind outflows. I. Static column configuration"
    author: "Krishna Kumar, Serguei S. Komissarov"
    url: "https://arxiv.org/abs/2611.18268"
    license: "CC-BY-4.0"
    note: "Section on the equilibrium model: Kruskal-Shafranov criterion, kink unstable for wavelengths above 2 pi times the magnetic pitch. Kink only."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A pencil balanced on its tip is in equilibrium: the forces on it add to zero. Nobody expects it to stay there. A plasma held by a magnetic field has the same problem. It is easy to find arrangements in which $\vec J\times\vec B$ balances $\nabla p$ at every point. It is hard to find one in which a small deformation does not grow, and grow quickly: hot plasmas move at the Alfvén or sound speed, so a column a centimetre thick can be destroyed in about a microsecond.

This page treats the large-scale instabilities, those contained in the [MHD equations](../magnetohydrodynamics/mhd-equations.md). They draw on two reserves of energy: the magnetic energy of the **current** flowing in the plasma, and the **pressure** of a gas that would like to expand. The first drives the *sausage* and the *kink*, the second the *interchange*.

## The energy test

Displace each element of a static plasma by a small vector $\vec\xi(\vec r)$, in metres, and let $\delta W[\vec\xi]$ be the resulting change of potential energy, magnetic plus thermal, to second order in $\vec\xi$. In ideal MHD energy is conserved, so the kinetic energy of the motion can only come from $\delta W$. The equilibrium is stable if and only if

$$
\delta W[\vec\xi]\ge0\quad\text{for every allowed displacement.}
$$

One displacement with $\delta W<0$ is enough to prove instability. To prove stability one must test them all.

Two contributions are always stabilising: bending or compressing magnetic field lines, and compressing the plasma. The most dangerous displacements therefore avoid both as far as they can.

## Sausage: squeezing a column

Let a current $I$ flow along a column of radius $a$, on its surface. Outside, the field is azimuthal, $B_\theta=\mu_0I/(2\pi r)$, and its pressure confines the plasma. Suppose that there is also an axial field $B_z$ inside the column, and none outside.

At some point the radius shrinks from $a$ to $a(1-\epsilon)$, with $\epsilon\ll1$, over a length much greater than $a$.

- Outside, the current is the same, so $B_\theta\propto1/a$ and the inward pressure rises by $2\epsilon\,\frac{B_\theta^2}{2\mu_0}$.
- Inside, the flux of $B_z$ is conserved, so $B_z\propto1/a^2$ and the outward pressure rises by $4\epsilon\,\frac{B_z^2}{2\mu_0}$.
- The plasma pressure hardly changes, because gas can escape along the column to the wider parts.

The neck closes further if the inward change wins. Under these assumptions the column is stable to long necks if

$$
B_z^2>\tfrac12B_\theta^2 .
$$

Without an axial field nothing resists, and the column pinches into a string of beads, the **sausage instability**.

## Kink: bending a column

If a straight column bends, the rings of $B_\theta$ crowd together on the concave side and spread apart on the convex side. The excess magnetic pressure on the concave side pushes the bend outwards, so the bend grows. An axial field opposes it with its tension. The competition can be calculated exactly for a long wave.

**Assumptions.** Ideal MHD, uniform density $\rho$, current uniform across the column, uniform $B_z$ inside and outside, vacuum outside with no wall nearby, and wavelength $2\pi/k\gg a$. Then $B_\theta$ is proportional to $r$ inside; write $G=B_\theta(a)/a$. The equilibrium field is $\vec B_0=G\,\uK\times\vec r+B_z\uK$.

**Displacement.** Shift every cross-section rigidly, in a direction that turns along $z$, so that the axis becomes a helix:

$$
\vec\xi=\xi_0(\uI+i\uJ)\,e^{i(kz-\omega t)},\qquad\text{for which}\quad\uK\times\vec\xi=-i\vec\xi .
$$

**Change of the field inside.** For an incompressible displacement the induction equation gives

$$
\vec b=(\vec B_0\cdot\nabla)\vec\xi-(\vec\xi\cdot\nabla)\vec B_0=ikB_z\vec\xi-G\,\uK\times\vec\xi=iF\vec\xi,\qquad F=kB_z+G .
$$

**Motion.** Let $P$ be the change of total pressure, gas plus magnetic. The tension force is $\frac1{\mu_0}[(\vec B_0\cdot\nabla)\vec b+(\vec b\cdot\nabla)\vec B_0]=\frac1{\mu_0}(-kB_zF+GF)\vec\xi$, so

$$
-\rho\omega^2\vec\xi=-\frac{F(F-2G)}{\mu_0}\vec\xi-\nabla P .
$$

Since $\vec\xi$ is uniform across the column, $P$ is linear in $x+iy=re^{i\varphi}$. At the surface

$$
P(a)=\left[\rho\omega^2-\frac{F(F-2G)}{\mu_0}\right]a\,\xi_0e^{i\varphi},
$$

leaving out the common factor $e^{i(kz-\omega t)}$.

**Outside.** In vacuum $\vec b=\nabla\chi$, with $\chi=Ce^{i\varphi}/r$ the solution that vanishes far away. The surface remains a magnetic surface if $b_r=iF\xi_r$ at $r=a$, which gives $C=-iFa^2\xi_0$. The change of magnetic pressure is $\vec B_0\cdot\nabla\chi/\mu_0=iF\chi/\mu_0=F^2a\,\xi_0e^{i\varphi}/\mu_0$.

**Matching.** The total pressure must be equal on the two sides of the moving surface. The equilibrium total pressure has the same slope, $-B_\theta^2/(\mu_0a)$, on both sides, so the displacement of the surface adds nothing. Hence $P(a)=F^2a\,\xi_0e^{i\varphi}/\mu_0$, and

$$
\mu_0\rho\,\omega^2=2F(F-G)=2kB_z\left(kB_z+\frac{B_\theta(a)}{a}\right).
$$

The column is unstable, $\omega^2<0$, when $kB_z$ lies between $-B_\theta/a$ and $0$: for helices with one handedness only, and long enough:

$$
\frac{2\pi}{|k|}>\frac{2\pi aB_z}{B_\theta(a)} .
$$

The right side is the length over which a field line at the surface winds once round the column. With $v_\theta=B_\theta(a)/\sqrt{\mu_0\rho}$, the fastest growth occurs at half the critical $k$ and has the rate $\gamma_\text{max}=v_\theta/(\sqrt2\,a)$.

![Left: three deformations of a plasma column. Lines across the first two are the rings of the azimuthal field. In the sausage the field is stronger round the neck; in the kink the rings crowd on the concave side. Arrows show the extra magnetic pressure, which increases the deformation in both cases. Flutes ripple the surface without bending field lines that run along the column. Right: growth rate of the long-wave kink against wavenumber, for a uniform current; vθ is the Alfvén speed computed with the azimuthal field at the surface](../../../figures/plasma-physics/waves-and-instabilities/pinch-instabilities.svg)

**A limit on the current.** In a torus of major radius $R$ the wave must close on itself, so the smallest $|k|$ is about $1/R$. The unstable range is empty if

$$
q(a)=\frac{aB_z}{RB_\theta(a)}>1,
$$

the **Kruskal-Shafranov condition**. The number $q$ is the **safety factor**: how many times a field line goes round the long way for each turn the short way.

## Interchange: swapping flux tubes

Take two neighbouring tubes of field with equal magnetic flux and exchange them, plasma included. No field line is bent, and when $\beta\ll1$ the magnetic energy does not change. What changes is the thermal energy $pV/(\gamma_a-1)$, with $\gamma_a$ the adiabatic index and

$$
V=\int\frac{\dd\ell}{B}
$$

the volume of a tube per unit flux. The plasma of tube 1 ($p$, $V$) goes adiabatically into the volume $V+\delta V$, and that of tube 2 ($p+\delta p$, $V+\delta V$) into $V$. Expanding to second order, the first-order terms cancel and

$$
\delta W=\delta V\left(\delta p+\gamma_ap\frac{\delta V}{V}\right).
$$

Go outwards, where the pressure falls: $\delta p<0$. If $V$ *decreases* outwards, both terms are positive and the plasma is stable. If $V$ increases outwards, the plasma is unstable as soon as the pressure falls faster than $|\delta p|/p=\gamma_a\,\delta V/V$. Roughly, the field should grow stronger away from the plasma: the plasma should sit in a **magnetic well**.

There is a mechanical picture. On a field line with radius of curvature $R_c$, the parallel motion of the particles gives a centrifugal force $p/R_c$ per unit volume. At low $\beta$ the field weakens away from the centre of curvature over the same length $R_c$, and the force $-\mu\nabla B$ on the gyrating particles, with $\mu$ their magnetic moment, adds another $p/R_c$. The sum $2p/R_c$ is equivalent to a gravity $g\approx2p/(\rho R_c)$ pointing away from the centre of curvature. If the lines curve round the plasma, this gravity points from dense plasma to vacuum, and the plasma "falls" out in flutes, as water falls out of an overturned glass. As in that case, the growth rate is about $\sqrt{g/L_p}$ for wavelengths no longer than the thickness $L_p$ of the boundary.

## Worked examples

**A bare pinch.** A current of $100\unit{kA}$ in a deuterium column with $a=1\unit{cm}$ and $n=10^{23}\unit{m^{-3}}$. The surface field is $B_\theta=2.0\unit{T}$, $\rho=3.3\times10^{-4}\unit{kg/m^3}$ and $v_\theta=9.8\times10^4\unit{m/s}$. The characteristic time is $a/v_\theta=0.10\unit{\mu s}$. Without an axial field, sausages and kinks destroy the column in a few such times.

**A tokamak-like torus.** With $R=1.65\unit{m}$, $a=0.5\unit{m}$ and $B_z=2.5\unit{T}$, the condition $q(a)>1$ allows at most

$$
I=\frac{2\pi a^2B_z}{\mu_0R}=1.9\unit{MA} .
$$

At $0.6\unit{MA}$, $B_\theta=0.24\unit{T}$ and $q(a)=3.2$. Real machines keep $q(a)$ above about 2, usually near 3, because kinks with more complicated shapes appear at higher $q$. The formula ignores the curvature of the torus and assumes a circular section.

**A simple mirror.** Between two coils the lines bulge outwards, the unfavourable curvature. For a deuterium plasma with both temperatures at $k_BT=100\unit{eV}$, $R_c=1\unit{m}$ and $L_p=0.1\unit{m}$, $g=4k_BT/(m_iR_c)=1.9\times10^{10}\unit{m/s^2}$ and $1/\gamma\approx2.3\unit{\mu s}$. In that time an ion of thermal speed $\sqrt{k_BT/m_i}=7\times10^4\unit{m/s}$ travels only $16\unit{cm}$. In a machine several metres long, the deformation grows many times over before a typical ion has made one trip from end to end.

## Checks

- **Dimensions.** $v_\theta/a$ and $\sqrt{g/L_p}$ are in $\mathrm{s^{-1}}$; $\delta p\,\delta V$ per unit flux is in $\mathrm{J/Wb}$.
- **No current.** With $B_\theta=0$ the kink formula gives $\omega^2=2k^2v_A^2$, with $v_A=B_z/\sqrt{\mu_0\rho}$: a stable wave. The factor 2, instead of the 1 of a uniform medium, is due to the vacuum field, which is also bent but has no mass.
- **Uniform field.** With $\delta V=0$, $\delta W=0$: interchange costs nothing and gains nothing.

## Common mistakes and limits

- **Equating equilibrium with stability.** $\nabla p=\vec J\times\vec B$ says nothing about small deformations.
- **Taking stability in ideal MHD as final.** Resistivity lets field lines break and reconnect, which permits slower instabilities (tearing modes) in plasmas that are ideally stable.
- **Reading $q>1$ as a guarantee.** It excludes one mode, for one model of the column. Pressure, current profile and shape all matter.
- **Applying MHD to fine-scale turbulence.** Instabilities with wavelengths near the ion Larmor radius need a kinetic treatment.

## Connections

The page tests the equilibria of the [MHD equations](../magnetohydrodynamics/mhd-equations.md), and the restoring force is the tension that produces *Alfven waves*. *Magnetic confinement and tokamaks* is largely an answer to these results: a strong toroidal field against kinks, and twisted lines that average the curvature. The *two-stream instability* belongs to a different family, driven by the shape of the velocity distribution, which a single fluid cannot see. *Magnetic reconnection* explains how field lines can break.
