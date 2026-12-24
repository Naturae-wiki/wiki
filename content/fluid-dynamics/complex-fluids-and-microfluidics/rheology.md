---
id: fluid-dynamics/complex-fluids-and-microfluidics/rheology
title: Rheology
summary: "The study of deformation and flow of matter, with constitutive models for viscoelastic and yield-stress materials."
prerequisites: [fluid-dynamics/complex-fluids-and-microfluidics/non-newtonian-fluids]
tags: [fluid-dynamics, rheology, viscoelasticity, yield-stress, constitutive-equations]
aliases: [reologia]
references:
  - title: "Herschel–Bulkley fluid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Herschel%E2%80%93Bulkley_fluid"
    license: "CC-BY-SA-4.0"
    note: "Checked the yield-stress model: rigid below the yield stress, power-law flow above it, and the Newtonian limit."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Roll a lump of silicone putty into a ball and throw it on the floor: it bounces like rubber. Leave it on the table, and after some minutes it has spread into a puddle. Is it a solid or a liquid? The question has no answer until we say how long we are willing to wait. Rheology is the study of how matter deforms and flows, and it deals above all with materials between the ideal elastic solid and the ideal viscous liquid: polymers, gels, pastes, dough, foams, blood.

## The idea in words

An elastic solid remembers its shape for ever. A viscous liquid forgets it at once. Real materials forget *gradually*. Each has a characteristic time $\lambda$ in which its internal structure rearranges. If we push for a time much shorter than $\lambda$, the structure is only stretched and gives the energy back. If we push much longer, it has time to rearrange and flows. The ratio of $\lambda$ to the time of observation is the Deborah number of the page on [non-Newtonian fluids](non-newtonian-fluids.md).

A second family of materials decides by *force* and not by time. In a paste or a foam the particles or bubbles hold each other in place. Below a certain stress they stay there, and above it the structure breaks and the material flows.

A **constitutive equation** is the relation between stress and deformation that belongs to the material. Together with the conservation of mass and momentum it determines the motion.

## Springs and dashpots

Consider a simple shear, uniform in the sample. The shear strain $\gamma$ is a pure number: the displacement of the upper face divided by the thickness. Its rate is $\dot\gamma$, in $\mathrm{s^{-1}}$, and the shear stress is $\tau$, in pascals. We assume *small* strains, for which the response is linear. The two ideal elements are

- the spring, $\tau = G\gamma$, with $G$ the shear modulus in $\mathrm{Pa}$ (not the pressure gradient, which had the same letter on the previous page);
- the dashpot, a piston in a viscous liquid, $\tau = \eta\dot\gamma$, with $\eta$ in $\mathrm{Pa\,s}$.

**Maxwell model: in series.** The stress is the same in both, and the strains add up. Differentiate $\gamma = \gamma_\text{s} + \gamma_\text{d}$ with respect to time:

$$
\dot\gamma = \frac{\dot\tau}{G} + \frac\tau\eta \quad\Leftrightarrow\quad \tau + \lambda\dot\tau = \eta\dot\gamma,\qquad \lambda = \frac\eta G .
$$

This is a *viscoelastic liquid*. Two experiments show it.

*Stress relaxation.* Impose a strain $\gamma_0$ suddenly at $t = 0$ and hold it. In the jump only the spring can respond, so $\tau(0) = G\gamma_0$. Afterwards $\dot\gamma = 0$ and $\dot\tau = -\tau/\lambda$, so

$$
\tau = G\gamma_0\,e^{-t/\lambda} .
$$

*Creep.* Apply a constant stress $\tau_0$. Then $\gamma = \tau_0/G + \tau_0t/\eta$: an immediate elastic jump, then steady flow. When the stress is removed, only the elastic part comes back.

**Kelvin-Voigt model: in parallel.** Now the strain is common and the stresses add, $\tau = G\gamma + \eta\dot\gamma$. Under a constant stress from $\gamma = 0$,

$$
\gamma = \frac{\tau_0}{G}\left(1 - e^{-t/\lambda}\right),
$$

with the same $\lambda = \eta/G$. The strain approaches a finite limit with a delay, and disappears when the stress is removed. This is a *viscoelastic solid*.

**General linear response.** Every small strain can be built up from many small steps. If one unit step at time $t'$ leaves at time $t$ the stress $G(t - t')$, the *relaxation modulus*, then by superposition

$$
\tau(t) = \int_{-\infty}^t G(t - t')\,\dot\gamma(t')\,\dd t' .
$$

For the Maxwell model $G(t) = Ge^{-t/\lambda}$. Real polymers need a sum of such terms with many different $\lambda$. In steady slow shear $\tau = \dot\gamma\int_0^\infty G(s)\,\dd s$, so the area under the relaxation modulus is the viscosity. For one Maxwell element it is $G\lambda = \eta$.

## Oscillating tests

In practice one often shakes the sample gently, $\gamma = \gamma_0\sin\omega t$. In the linear range the stress has the same frequency but a different phase:

$$
\tau = \gamma_0\left(G'\sin\omega t + G''\cos\omega t\right).
$$

The part in phase with the strain, the **storage modulus** $G'$, is elastic. The part in phase with the strain *rate*, the **loss modulus** $G''$, is viscous. Over a cycle, the work done per unit volume is

$$
\oint\tau\,\dd\gamma = \gamma_0^2\,\omega\int_0^{2\pi/\omega}\left(G'\sin\omega t\cos\omega t + G''\cos^2\omega t\right)\dd t = \pi G''\gamma_0^2 ,
$$

which becomes heat. $G'$ does not contribute.

For the Maxwell model, insert $\tau$ in $\tau + \lambda\dot\tau = \eta\gamma_0\omega\cos\omega t$ and compare the coefficients:

$$
\sin\omega t:\; G' - \omega\lambda G'' = 0,\qquad \cos\omega t:\; G'' + \omega\lambda G' = \eta\omega .
$$

With $\eta = G\lambda$ the solution is

$$
G' = G\,\frac{(\omega\lambda)^2}{1 + (\omega\lambda)^2},\qquad G'' = G\,\frac{\omega\lambda}{1 + (\omega\lambda)^2} .
$$

At low frequency $G'' \approx \eta\omega \gg G'$ and the material is a liquid. At high frequency $G' \approx G \gg G''$ and it is a solid. The curves cross at $\omega = 1/\lambda$, which is a direct way of reading the relaxation time.

![Left: strain of the two models when a constant stress is applied and then removed after three relaxation times. The Maxwell model (solid) jumps, flows and recovers only the jump; the Kelvin-Voigt model (dashed) approaches a limit and returns to zero. Right: storage modulus (solid) and loss modulus (dashed) of the Maxwell model against frequency, on logarithmic axes. To the left of the crossing the material behaves as a liquid, to the right as an elastic solid](../../../figures/fluid-dynamics/complex-fluids-and-microfluidics/creep-and-dynamic-moduli.svg)

## Yield-stress fluids

The simplest model for a paste is the **Bingham model**. For steady shear with $\dot\gamma \ge 0$,

$$
\dot\gamma = 0 \;\text{ if }\; \tau \le \tau_\text{y},\qquad
\tau = \tau_\text{y} + \eta_\text{p}\dot\gamma \;\text{ if }\; \tau > \tau_\text{y} ,
$$

with $\tau_\text{y}$ the yield stress and $\eta_\text{p}$ the plastic viscosity. If $\eta_\text{p}\dot\gamma$ is replaced by $K\dot\gamma^n$ it is called the *Herschel-Bulkley model*.

**A paste in a tube.** In a pipe of radius $R$ and length $L$ under a pressure difference $\Delta p$, the balance of forces gives $\tau = \Delta p\,r/2L$ for any fluid. The stress grows from zero on the axis to its maximum at the wall. Hence:

- if $\Delta p\,R/2L \le \tau_\text{y}$ nothing moves;
- otherwise the core with $r < r_0 = 2L\tau_\text{y}/\Delta p$ moves as a rigid plug, and only the ring $r_0 < r < R$ is sheared.

In the ring $-\eta_\text{p}\,\dd v/\dd r = \Delta p\,r/2L - \tau_\text{y} = (\Delta p/2L)(r - r_0)$. Integrating to the wall, where $v = 0$,

$$
v(r) = \frac{\Delta p}{4\eta_\text{p}L}\left[(R - r_0)^2 - (r - r_0)^2\right],\qquad v_\text{plug} = \frac{\Delta p}{4\eta_\text{p}L}(R - r_0)^2 .
$$

Adding the flow of the plug and that of the ring gives, with $x = r_0/R$,

$$
Q = \frac{\pi R^4\Delta p}{8\eta_\text{p}L}\left(1 - \frac43x + \frac13x^4\right).
$$

## Measuring

A **rheometer** should give every part of the sample the same shear rate. In the *cone-and-plate* instrument a very flat cone, with angle $\alpha$ of about a degree between it and the plate, turns at angular speed $\Omega$. At distance $r$ from the axis the speed is $\Omega r$ and the gap $r\alpha$, so $\dot\gamma = \Omega/\alpha$ everywhere. The stress is therefore uniform too, and the torque is $M = \int_0^R\tau r\,2\pi r\,\dd r = \tfrac23\pi R^3\tau$. Hence

$$
\tau = \frac{3M}{2\pi R^3},\qquad \eta = \frac{3M\alpha}{2\pi R^3\Omega} .
$$

## Worked examples

**The putty.** Let us assume $G = 2.0\times10^5\unit{Pa}$, $\lambda = 0.50\unit{s}$ and so $\eta = G\lambda = 1.0\times10^5\unit{Pa\,s}$. A bounce lasts about $5\unit{ms}$, half a cycle at $\omega = \pi/(0.005\unit{s}) = 628\unit{rad/s}$. Then $\omega\lambda = 314$ and $G''/G' = 1/(\omega\lambda) = 0.003$: the material is almost perfectly elastic. On the table, a lump $3\unit{cm}$ high with density $1000\unit{kg/m^3}$ bears a stress of order $\rho gh = 294\unit{Pa}$. It flows at a rate of order $294/10^5 = 3\times10^{-3}\unit{s^{-1}}$ and changes its shape completely in a time of order $340\unit{s}$, some minutes.

**Toothpaste.** Take $\tau_\text{y} = 200\unit{Pa}$, $\eta_\text{p} = 10\unit{Pa\,s}$, density $1300\unit{kg/m^3}$ and a nozzle with $R = 4.0\unit{mm}$, $L = 10\unit{mm}$, and neglect what happens at the two ends.

- It begins to flow at $\Delta p = 2L\tau_\text{y}/R = 1.0\unit{kPa}$.
- At $2.0\unit{kPa}$ the plug has $r_0 = 2.0\unit{mm}$ and moves at $2.0\unit{cm/s}$. $Q = 0.71\unit{mL/s}$.
- At $3.0\unit{kPa}$, $Q = 1.7\unit{mL/s}$: half as much pressure again, and more than twice the flow.
- On a vertical wall a layer of thickness $h$ bears the stress $\rho gh$ at the wall. It stays up to $h = \tau_\text{y}/\rho g = 16\unit{mm}$.

**A cone and plate.** With $R = 25\unit{mm}$, $\alpha = 2^\circ$ and $\Omega = 1.0\unit{rad/s}$, $\dot\gamma = 1/0.0349 = 28.6\unit{s^{-1}}$. A torque of $1.0\unit{mN\,m}$ means $\tau = 30.6\unit{Pa}$ and $\eta = 1.07\unit{Pa\,s}$.

## Checks and limiting cases

- **Dimensions.** $\eta/G$ is in $\mathrm{Pa\,s/Pa = s}$, and $M/R^3$ in $\mathrm{N\,m/m^3 = Pa}$.
- **Maxwell limits.** For slow changes $\lambda\dot\tau \ll \tau$ and $\tau = \eta\dot\gamma$, a Newtonian fluid. For fast ones $\tau \ll \lambda\dot\tau$ and $\dot\tau = G\dot\gamma$, an elastic solid.
- **Bingham limits.** For $\tau_\text{y} = 0$, $x = 0$ and Poiseuille's law returns. For $x = 1$ the bracket is $1 - \tfrac43 + \tfrac13 = 0$.

## Common mistakes and limits

- **Using linear models for large strains.** The Maxwell equation above has a constant viscosity and no normal stresses. For large deformations $\dot\tau$ must be replaced by a derivative that follows the rotation and stretching of the material, as in the *upper-convected Maxwell model*.
- **Taking $\lambda$ for a single number.** Most materials have a wide range of relaxation times.
- **Treating the yield stress as sharp.** The measured value depends on the method and on how long one waits. Some materials creep very slowly below it.
- **Measuring outside the linear range.** $G'$ and $G''$ have the meaning given here only if they do not depend on $\gamma_0$.
- **Extrapolating from one rate to another.** A test at $1\unit{Hz}$ does not say how the material behaves in a bounce that lasts milliseconds, or over a year.

## Connections

The page continues [non-Newtonian fluids](non-newtonian-fluids.md), which treats the dependence of viscosity on the shear rate. The spring alone is the subject of *linear elasticity*, and the dashpot alone leads to the *Navier-Stokes equations*. The same mathematics of relaxation, with phase lag and loss, describes dielectrics and electric circuits with resistors and capacitors. In geophysics the Maxwell model explains how the mantle can carry seismic waves like a solid and yet flow over geological times.
