---
id: condensed-matter-physics/superfluidity/superfluid-helium-4
title: Superfluid helium-4
summary: Frictionless flow of liquid helium below the lambda point, described by the two-fluid model and quantized vortices.
prerequisites: []
tags: [superfluidity, helium, two-fluid-model, quantized-vortices, rotons]
aliases: [elio-4 superfluido, elio superfluido, elio II]
references:
  - title: Superfluid helium-4
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Superfluid_helium-4
    license: CC-BY-SA-4.0
    note: Checked the discovery, the lambda temperature, the two components, the fountain effect, the 25 bar solidification pressure and the film critical velocity of 20 cm/s.
  - title: Quantum vortex
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_vortex
    license: CC-BY-SA-4.0
    note: Checked Onsager's 1949 prediction, Feynman's 1955 development and the size of the vortex core.
  - title: Joe Vinen
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Joe_Vinen
    license: CC-BY-SA-4.0
    note: Checked the experiments with Hall on rotating helium and the first direct proof that the circulation is quantized.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Helium-4 becomes liquid at about $4.2\unit{K}$ under atmospheric pressure and, unlike every other substance except its isotope helium-3, stays liquid down to absolute zero unless it is compressed above about $25\unit{bar}$. When it is cooled below the **lambda point**, $T_\lambda=2.177\unit{K}$ at its own vapour pressure, it changes character. It flows through channels so narrow that an ordinary liquid would hardly pass, creeps as a film over the rim of its container, conducts heat so well that it stops bubbling, and spouts as a fountain when gently warmed. Pyotr Kapitsa, and independently John Allen and Don Misener, reported the frictionless flow in January 1938. The liquid above $T_\lambda$ is called helium I and the superfluid below it helium II.

## The idea in words

Two pictures explain most of the behaviour.

The first is the **two-fluid model**. Helium II acts as if it were a mixture of two liquids occupying the same space. The *superfluid component* flows without viscosity and carries no entropy. The *normal component* is viscous and carries all the entropy. Cooling converts normal into superfluid. The two components are not two kinds of atoms: all the atoms are identical, and the normal component is really the gas of thermal excitations moving through a background at rest.

The second is a **single quantum wave**. A macroscopic number of atoms share one quantum state, described by a complex function with a definite phase everywhere in the liquid. The superfluid velocity is the slope of that phase. Because the phase must return to itself, up to a multiple of $2\pi$, around any closed loop, the liquid can rotate only in discrete whirls, the **quantized vortices**.

## Precise statement

Let $\rho$ be the mass density of the liquid, about $145\unit{kg/m^3}$. The two-fluid model writes the density and the mass current $\vec j$ as

$$
\rho = \rho_\text{s}+\rho_\text{n},\qquad \vec j = \rho_\text{s}\vec v_\text{s}+\rho_\text{n}\vec v_\text{n},
$$

where $\rho_\text{s}$, $\vec v_\text{s}$ are the density and velocity of the superfluid component and $\rho_\text{n}$, $\vec v_\text{n}$ those of the normal one. With $s$ the entropy per unit mass, the entropy current is $\rho s\,\vec v_\text{n}$: only the normal component transports it. The superfluid is accelerated only by differences of [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) $\mu$, taken here per unit mass:

$$
\frac{\partial\vec v_\text{s}}{\partial t} = -\nabla\Big(\mu+\tfrac12 v_\text{s}^2\Big).
$$

The macroscopic wave function is $\psi=|\psi|\,e^{i\theta}$, with phase $\theta(\vec r)$. For a plane wave the phase is $\vec p\cdot\vec r/\hbar$, so its gradient is the momentum of an atom divided by $\hbar$; dividing by the atomic mass $m=6.646\times10^{-27}\unit{kg}$ gives

$$
\vec v_\text{s} = \frac{\hbar}{m}\nabla\theta .
$$

Elephter Andronikashvili measured the two densities, in work published in 1946, by timing the oscillations of a stack of closely spaced discs hanging in the liquid. The normal component is dragged along and adds to the inertia; the superfluid stays at rest. The figure shows modern recommended values. At $1\unit{K}$ the normal fraction is already below $1\%$.

![Left: superfluid and normal fractions of helium-4 against temperature, from the recommended values of R. J. Donnelly and C. F. Barenghi, J. Phys. Chem. Ref. Data 27, 1217 (1998), with the normal fraction computed for a gas of phonons and rotons. Right: energy of an excitation against wave number; dashed part interpolated. The dotted line of slope 58 m/s just touches the curve near the roton minimum](../../../figures/condensed-matter-physics/superfluidity/two-fluid-fractions-and-excitations.svg)

## Where the results come from

**Landau's criterion.** Why does the flow meet no friction? Consider liquid at zero temperature moving with velocity $\vec v$ through a tube at rest. To slow it down, the wall must create an excitation in the liquid. Seen from the frame moving with the liquid, let the excitation have energy $\varepsilon(p)$ and momentum $\vec p$. Changing to the frame of the tube, where the liquid of total mass $M$ has energy $\tfrac12Mv^2$ before the event, the energy after it is

$$
E' = \tfrac12Mv^2+\varepsilon(p)+\vec p\cdot\vec v .
$$

The most favourable case is $\vec p$ opposite to $\vec v$, for which the change is $\varepsilon(p)-pv$. The walls are at rest and cold, and can only absorb energy, so the process needs $\varepsilon(p)-pv<0$. Friction is therefore impossible as long as

$$
v < v_\text{L} = \min_p\frac{\varepsilon(p)}{p}.
$$

On the graph of $\varepsilon$ against $p$, $v_\text{L}$ is the slope of the lowest line through the origin that touches the curve. For free particles, $\varepsilon=p^2/2M'$, the slope can be made as small as we like and $v_\text{L}=0$: an ideal gas is not superfluid, even when it is a Bose-Einstein condensate. In helium the low-momentum excitations are sound quanta, **phonons**, with $\varepsilon=cp$ and $c=238\unit{m/s}$. At larger momentum the curve dips to a minimum, whose excitations are called **rotons**: $\varepsilon\approx\Delta+(p-p_0)^2/2\mu_\text{r}$, with $\Delta/k_\text{B}=8.65\unit{K}$, $p_0/\hbar=19.2\unit{nm^{-1}}$ and $\mu_\text{r}\approx0.16\,m$. Rotons set the limit:

$$
v_\text{L}\approx\frac{\Delta}{p_0} = \frac{8.65\times1.381\times10^{-23}\unit{J}}{19.2\times10^{9}\times1.055\times10^{-34}\unit{kg\,m/s}}\approx59\unit{m/s},
$$

or $58\unit{m/s}$ for the exact tangent.

**Quantized circulation.** The circulation of the superfluid around a closed loop is, from $\vec v_\text{s}=(\hbar/m)\nabla\theta$,

$$
\oint\vec v_\text{s}\cdot\dd\vec\ell = \frac\hbar m\,\Delta\theta = \frac\hbar m\,2\pi n = n\kappa,\qquad \kappa=\frac hm = 9.97\times10^{-8}\unit{m^2/s},
$$

with $n$ an integer, because $\psi$ must have a single value at each point. If the liquid inside the loop has no holes and $|\psi|$ vanishes nowhere, the loop can be shrunk to a point and $n=0$: the flow is irrotational. A non-zero $n$ requires a line where $|\psi|=0$, the core of a vortex, a few tenths of a nanometre wide. Around a straight vortex with $n=1$, symmetry gives $2\pi r\,v_\text{s}=\kappa$, so $v_\text{s}=\kappa/2\pi r$. Lars Onsager predicted this quantization in 1949, Richard Feynman developed the idea in 1955, and Joe Vinen gave the first direct proof.

**The fountain effect.** Join two vessels by a tube packed so tightly with fine powder that only the superfluid can pass. In equilibrium the superfluid does not accelerate, so $\mu$ is equal on the two sides. The [Gibbs-Duhem relation](../../thermodynamics/open-and-chemical-systems/euler-relation-and-gibbs-duhem.md) per unit mass, $\dd\mu=-s\,\dd T+\dd P/\rho=0$, gives

$$
\frac{\dd P}{\dd T} = \rho s .
$$

The warmer side has the higher pressure, and the liquid flows *towards* the heat.

## Worked example

**A rotating bucket.** Let a cylinder of helium turn at $\Omega=1\unit{rad/s}$. A normal liquid would rotate rigidly, with $v=\Omega r$ and circulation $2\pi r\cdot\Omega r=2\Omega\cdot\pi r^2$ around a circle of radius $r$. The superfluid imitates this on average with $N$ parallel vortices, whose circulation is $N\kappa$. The number per unit area is

$$
n_\text{v}=\frac{2\Omega}{\kappa} = \frac{2}{9.97\times10^{-8}}\unit{m^{-2}} = 2.0\times10^{7}\unit{m^{-2}},
$$

that is 20 vortices per square millimetre, about $0.22\unit{mm}$ apart. A quantum effect fixes a distance visible to the naked eye.

**A fountain.** At $1.4\unit{K}$ the phonon and roton formulas give $s\approx116\unit{J/(kg\,K)}$, somewhat below the true value. Then $\dd P/\dd T=145\times116\approx1.7\times10^4\unit{Pa/K}$. A difference of one millikelvin supports $17\unit{Pa}$, a column $17/(145\times9.81)=1.2\unit{cm}$ high.

## Checks

**Dimensions.** $h/m$ has units $\mathrm{J\,s/kg=m^2/s}$, as a velocity times a length should. $\rho s$ has units $\mathrm{(kg/m^3)(J/(kg\,K))=Pa/K}$.

**Excitation gas.** If the normal component is the gas of excitations, its density should follow from $\varepsilon(p)$ alone. Landau's formula for the roton part is

$$
\rho_\text{n}^\text{rot} = \frac{2\sqrt{\mu_\text{r}}\;p_0^4}{3(2\pi)^{3/2}\hbar^3\sqrt{k_\text{B}T}}\,e^{-\Delta/k_\text{B}T}.
$$

With the parameters above, $\rho_\text{n}/\rho$ is $0.0066$ at $1.0\unit{K}$ and $0.094$ at $1.5\unit{K}$, phonons included, against recommended values of $0.0070$ and $0.111$. Near $T_\lambda$ the calculation fails (see the figure): excitations are then so dense that they interact and are no longer an ideal gas.

**Limits.** As $T\to0$ all of the liquid is superfluid; as $T\to T_\lambda$, $\rho_\text{s}\to0$ continuously and the liquid becomes ordinary.

## Common mistakes and limits

- **Equating the superfluid fraction with the condensate fraction.** At $T=0$ the superfluid fraction is $100\%$, but less than $10\%$ of the atoms are in the zero-momentum state. Interactions push the others out, yet they still take part in the superflow.
- **Expecting superflow up to $58\unit{m/s}$.** Flow usually breaks down far earlier, near $0.2\unit{m/s}$ in the creeping film, because creating vortices needs less than creating rotons. The scale is $(\kappa/2\pi d)\ln(d/\xi)$ for a channel of width $d$ and core size $\xi$: about $0.15\unit{m/s}$ for $d=1\unit{\mu m}$ and $\xi=0.1\unit{nm}$.
- **Saying that helium II has no viscosity, full stop.** Flow through a fine channel shows none, but an object oscillating in the bulk is damped, because it drags the normal component.
- **Treating the transition as ideal Bose-Einstein condensation.** The formula for an ideal gas at the density of helium gives $3.13\unit{K}$. That is close enough to suggest the connection, first proposed by Fritz London in 1938, but the shape of the transition is different.

## Connections

The page uses [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) and [entropy](../../thermodynamics/second-law/entropy.md). In the two-fluid model the components can also oscillate against each other, which makes heat travel as a wave, *second sound*, instead of diffusing. *Superfluid helium-3* needs a different mechanism, since its atoms are fermions and must pair first. *Superfluidity in atomic gases* shows the same vortices in a system where the interactions can be tuned. Superconductors are the charged counterpart: there too the phase of a macroscopic wave function leads to quantized *vortices*, carrying magnetic flux.
