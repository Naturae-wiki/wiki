---
id: plasma-physics/magnetohydrodynamics/dynamo-theory
title: Dynamo theory
summary: "Generation and maintenance of magnetic fields by the motion of conducting fluids."
prerequisites: [plasma-physics/magnetohydrodynamics/frozen-in-flux]
tags: [plasma-physics, magnetohydrodynamics, dynamo, geomagnetism, magnetic-reynolds-number, induction-equation]
aliases: [teoria della dinamo, geodinamo, effetto dinamo]
references:
- title: Dynamo theory
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Dynamo_theory
  license: CC-BY-SA-4.0
  note: Checked the kinematic problem, the critical magnetic Reynolds number, the sources of core convection, its columns, and a free decay in tens of thousands of years.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A compass works because the Earth is a magnet, but it cannot be a permanent one: a few tens of kilometres down, iron is too hot to stay magnetised. The field must come from electric currents in the liquid iron core. Currents in a resistive metal die out unless something drives them. Left alone, those in the core would vanish in some tens of thousands of years, yet ancient rocks show that the field has existed for billions. Something renews it.

The answer is that the moving metal is its own generator. A bicycle dynamo turns motion into current with the help of a magnet; a **fluid dynamo** goes one better and makes the magnet too. Fluid moving across a weak field induces currents, the currents make more field, and if the motion is of the right kind the field grows from almost nothing. **Dynamo theory** asks which motions can do it. The energy comes from the motion, and the fluid pays for it by being braked.

## The question, precisely

The magnetic field $\vec B$ (T) in a fluid of velocity $\vec u$ ($\mathrm{m/s}$) and uniform magnetic diffusivity $\eta_m=\eta/\mu_0$ ($\mathrm{m^2/s}$) obeys the induction equation of the [MHD equations](mhd-equations.md),

$$
\frac{\partial\vec B}{\partial t}=\nabla\times(\vec u\times\vec B)+\eta_m\nabla^2\vec B .
$$

The first term can stretch and strengthen the field, as [frozen-in lines](frozen-in-flux.md) show; the second makes it decay. The equation is linear in $\vec B$. If $\vec u$ is given and steady, one can look for solutions that vary as $e^{\gamma t}$, and the flow is a **kinematic dynamo** if some solution has a growth rate with positive real part, with no currents or magnets outside the fluid. Two facts follow at once: $\vec B=0$ is always a solution, so a dynamo needs a seed, however weak; and if $\vec B$ is a solution so is $-\vec B$, so a dynamo does not prefer one polarity.

## The rate of decay

**A sphere at rest.** Let a conducting sphere of radius $R$ sit in vacuum. The slowest field to decay is a dipole. Describe it by a vector potential along $\vers\varphi$, $A_\varphi=f(r)\sin\theta\,e^{-\gamma_0t}$. The potential obeys the same diffusion equation, which becomes

$$
f''+\frac2rf'-\frac2{r^2}f+\kappa_0^2f=0,\qquad\kappa_0^2=\frac{\gamma_0}{\eta_m},
$$

with the regular solution $f=j_1(\kappa_0r)$, a spherical Bessel function. Outside, a dipole has $f\propto1/r^2$. Both $f$ and $f'$ must be continuous at $R$. Since $r^2f$ is constant outside, its derivative must vanish at $R^-$. The identity $\frac{\dd}{\dd x}\left[x^2j_1(x)\right]=x^2j_0(x)$ turns this into $j_0(\kappa_0R)=\sin(\kappa_0R)/(\kappa_0R)=0$, so $\kappa_0R=\pi$ and

$$
\tau=\frac1{\gamma_0}=\frac{R^2}{\pi^2\eta_m} .
$$

**A necessary condition.** Now let the fluid move. Take it incompressible and at rest at the surface of the sphere. Multiply the induction equation by $\vec B$ and integrate, including the field in the vacuum outside. The stretching term gives $\int\vec B\cdot(\vec B\cdot\nabla)\vec u\,\dd V\le s\int B^2\dd V$, where $s$ is the greatest rate of stretching anywhere in the flow. The term that carries $B^2$ about integrates to zero. The diffusive term is at least as large as for the slowest free decay. So the magnetic energy $W$ obeys

$$
\frac{\dd W}{\dd t}\le2\left(s-\frac{\pi^2\eta_m}{R^2}\right)W .
$$

Growth is impossible unless $sR^2/\eta_m>\pi^2$. With $s\sim u/R$ this says that the **magnetic Reynolds number** $R_m=uR/\eta_m$ must be at least of order ten. This is necessary, not sufficient.

## The right kind of motion

Large $R_m$ is not enough, because stretching alone tends to produce thin layers of alternating field, which diffusion then destroys.

**Cowling's theorem** (Thomas Cowling, 1933) excludes the simplest candidates: *a steady field symmetric about an axis cannot be maintained by a flow with the same symmetry.* The argument is short. The part of the field in planes through the axis has closed lines, which encircle at least one ring on which that part is zero. By Ampère's law a current $J_\varphi\ne0$ flows along the ring. On the ring only $B_\varphi$ is left, so $\vec u\times\vec B$ has no $\varphi$ component, and Ohm's law gives $E_\varphi=\eta J_\varphi\ne0$ all along it. But the electromotive force round the ring equals minus the rate of change of the flux through it, which is zero in a steady state. This is a contradiction. (If there is no such part, and the field only circles the axis, nothing regenerates it and it decays.) Planar flows, with no component along one fixed direction, fail as well. The field of a dynamo is essentially three-dimensional, which makes the theory hard.

**Stretch, twist, fold.** The picture of a motion that does work is due to Vainshtein and Zeldovich. Take a loop of flux tube. Stretch it to twice its length: at constant volume its cross-section halves and, with the flux conserved, $B$ doubles. Twist it into a figure of eight and fold one half on the other. The two strands now point the *same way*. The loop has its original size and twice the flux. If each cycle takes a time $t_c$, the field grows as $2^{t/t_c}$. The twist is what makes the strands add instead of cancel.

![Left: the stretch, twist and fold cycle on a loop of flux tube. Arrows show the direction of the field; after folding, both strands point the same way and the flux carried round the loop has doubled. Right: computed growth rate in the Roberts flow against the magnetic Reynolds number, for fields varying along z with wavenumber κ equal to k/4 (solid) and k/2 (dashed). Growth starts at about 0.64 and 1.34. With the flow along z removed (dotted) the field always decays](../../../figures/plasma-physics/magnetohydrodynamics/dynamo-stretch-twist-fold.svg)

## Worked example: a dynamo you can calculate

G. O. Roberts studied in the early 1970s a periodic pattern of vertical columns in which the fluid spirals:

$$
\vec u=U\left(\cos ky,\;\sin kx,\;\sin ky+\cos kx\right).
$$

Every column has the same handedness: $\nabla\times\vec u=k\vec u$. Let $R_m=U/(k\eta_m)$ be small, and look for a mean field $\bar{\vec B}(z,t)$ that varies along $z$ over a distance much greater than $1/k$.

**Step 1: the ripple.** Start with $\bar{\vec B}=\bar B\,\uI$, locally uniform. The flow distorts it and creates a small field $\vec b$. For small $R_m$ this is set by diffusion against stretching, $\eta_m\nabla^2\vec b=-\bar B\,\partial_x\vec u$. The right side is $-\bar BUk(0,\cos kx,-\sin kx)$, and $\nabla^2\vec b=-k^2\vec b$, so

$$
\vec b=\frac{\bar BU}{k\eta_m}\,(0,\cos kx,-\sin kx).
$$

**Step 2: the mean electric field.** Average $\vec u\times\vec b$ over $x$ and $y$. Its $x$ component is $u_yb_z-u_zb_y$, where $\langle\sin^2kx\rangle=\langle\cos^2kx\rangle=\tfrac12$:

$$
\langle\vec u\times\vec b\rangle_x=\frac{\bar BU^2}{k\eta_m}\left(-\tfrac12-\tfrac12\right)=\alpha\bar B,\qquad\alpha=-\frac{U^2}{k\eta_m} .
$$

The other components average to zero, and a mean field along $y$ gives the same $\alpha$. So the spiralling motion drives a mean current *along* the mean field. This is the **alpha effect**.

**Step 3: growth.** The mean field obeys $\partial_t\bar{\vec B}=\alpha\nabla\times\bar{\vec B}+\eta_m\nabla^2\bar{\vec B}$. Try the helix $\bar{\vec B}\propto(\cos\kappa z,\sin\kappa z,0)$, for which $\nabla\times\bar{\vec B}=-\kappa\bar{\vec B}$. Then

$$
\gamma=|\alpha|\kappa-\eta_m\kappa^2 .
$$

The field grows if $\kappa<|\alpha|/\eta_m=R_m^2k$. A numerical solution of the full equation for $R_m=0.2$ and $\kappa=0.02k$ gives $92\%$ of this rate. At larger $R_m$ the formula fails, but the dynamo persists, as the figure shows.

**Numbers.** Liquid sodium has $\eta_m\approx0.1\unit{m^2/s}$. With $k=15\unit{m^{-1}}$ and $U=2\unit{m/s}$, $R_m=1.33$. (It is built here on the short length $1/k$, so it can't be compared with the bound of ten, which refers to the radius of a whole sphere.) For $\kappa=k/4$ the computed rate is $0.092\,kU=2.8\unit{s^{-1}}$: the field would grow tenfold in $0.8\unit{s}$, if the pattern were wide enough for its edges not to matter. An experiment in Karlsruhe used an array of spiral flows of this kind in sodium. It and one in Riga were the first to show self-excitation in a flowing liquid metal, around the year 2000.

## Worked example: the Earth and the Sun

**The core.** With $R=3.48\times10^6\unit{m}$ and $\eta_m\approx1\unit{m^2/s}$, $\tau=1.2\times10^{12}\unit{s}$, about $39\,000$ years. The field near the top of the core drifts at about $0.5\unit{mm/s}$. If that is the speed of the metal, $R_m\approx1700$, far above the lower bound of ten. The flow is thought to be driven mainly by cooling and by light elements released as the inner core freezes. The Earth's rotation organises it into spiralling columns.

**The Sun.** The same formula with $R=6.96\times10^8\unit{m}$ and $\eta_m\sim1\unit{m^2/s}$ gives over a billion years. The age of the field is therefore no proof of a dynamo. Much stronger evidence is that the field *reverses* every 11 years or so, much faster than any decay. The standard picture is a cycle: rotation, faster at the equator than at the poles, winds north–south field into strong east–west field, and helical motions turn part of it back into north–south field.

## What stops the growth

A kinematic dynamo grows exponentially, without limit. In reality, once the field is strong enough, $\vec J\times\vec B$ changes the flow. Taking the scalar product of the force with $\vec u$, the energy balance for the volume $V$ of a fluid in vacuum is

$$
\frac{\dd W}{\dd t}=-\int_V\vec u\cdot(\vec J\times\vec B)\,\dd V-\int_V\eta J^2\,\dd V .
$$

Growth requires the fluid to do work against the magnetic force. The field saturates when that work just pays for the Joule heat. How strong the field is then depends on the balance of forces in the fluid and has no simple general answer.

## Checks

- **Dimensions.** $R^2/\eta_m$ is $\mathrm{m^2/(m^2/s)=s}$. $\alpha$ is a speed, so $\alpha\kappa$ is in $\mathrm{s^{-1}}$.
- **No motion.** With $U=0$, $\gamma=-\eta_m\kappa^2$: plain decay.
- **No flow along $z$.** Then $u_z=0$, and so is the ripple $b_z\propto\partial_xu_z$. Both terms of $u_yb_z-u_zb_y$ vanish and $\alpha=0$, in agreement with the dotted curve.

## Common mistakes and limits

- **Creating field from nothing.** A dynamo amplifies a seed. In MHD the seed must be supplied; in nature small currents, for instance from uneven electron pressure, are enough.
- **Equating strong stretching with a dynamo.** The shear flow of the previous page strengthens a field that is imposed from outside. Remove that field and all decays.
- **Reading Cowling's theorem as a ban on nearly symmetric fields.** The Earth's field is almost a dipole along the axis. The theorem forbids only *exact* symmetry; the asymmetric parts, even if small, are essential.
- **Trusting the alpha effect everywhere.** Its derivation needs small $R_m$ or a clear separation of scales. For turbulence at large $R_m$, $\alpha$ is a model parameter, and its value is debated.

## Connections

The page uses the stretching of [frozen-in field lines](frozen-in-flux.md) against the diffusion of the [MHD equations](mhd-equations.md). At high $R_m$, *magnetic reconnection* takes part in smoothing the folded field. The fields made by dynamos in planets support the *planetary magnetospheres*, and that of the Sun is carried off by the *solar wind*.
