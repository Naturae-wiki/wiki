---
id: continuum-mechanics/stress-and-constitutive-laws/plasticity
title: "Plasticity"
summary: "Permanent deformation beyond the elastic limit, with yield criteria and hardening."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/elastic-moduli]
tags: [continuum-mechanics, plasticity, yield-criterion, von-mises, tresca, hardening]
aliases: [plasticità, criteri di snervamento, criterio di von Mises]
references:
  - title: "Von Mises yield criterion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Von_Mises_yield_criterion"
    license: "CC-BY-SA-4.0"
    note: "Checked the yield value in pure shear for von Mises (0.577) and Tresca (0.5), the plane-stress ellipse and the distortion-energy interpretation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Bend a paper clip slightly and it springs back. Bend it further and it keeps a new shape. Somewhere in between a threshold was crossed: below it the metal is elastic, above it part of the deformation stays when the force is removed. That permanent deformation is **plastic**, and the threshold is the **yield stress**.

Plasticity is what allows metals to be rolled, drawn and forged, and what makes a steel structure give a warning before it breaks. The theory must answer three questions. When does yielding begin, if the stress has six components rather than one? In what direction does the material then flow? And how does the threshold change as it flows?

## The tensile test

Pull a metal bar with stress $\sigma$, in pascals. At first $\sigma=Y\varepsilon$, with $Y$ [Young's modulus](elastic-moduli.md). At the **yield stress** $\sigma_y$ the curve bends over. When the load is then reduced, the stress falls along a line with the *same* slope $Y$, not back along the curve. So the strain splits into a part that is recovered and one that is not:

$$
\varepsilon=\varepsilon^e+\varepsilon^p,\qquad \varepsilon^e=\frac{\sigma}{Y} .
$$

The stress is fixed by the elastic part only. The plastic strain $\varepsilon^p$ remembers what has been done, so the same stress can correspond to many strains. The curve usually has no sharp corner; a common convention takes as $\sigma_y$ the stress that leaves a permanent strain of $0.2\%$.

This page assumes an isotropic metal, small strains (except where stated), and no dependence on the rate. That is reasonable for many metals at temperatures well below melting.

The microscopic process is a sliding of crystal planes over one another. It has two consequences, confirmed by experiment to good accuracy in dense metals at ordinary pressures: the plastic strain does not change the volume, $\varepsilon^p_{kk}=0$, and a uniform pressure does not cause yielding. What counts is shear.

## Yield criteria

Let $\sigma_1\ge\sigma_2\ge\sigma_3$ be the principal stresses. A **yield criterion** says for which combinations yielding starts. By isotropy it can depend only on these three numbers, and by insensitivity to pressure only on their differences.

**Tresca** (greatest shear). The greatest shear stress on any plane is $\tfrac12(\sigma_1-\sigma_3)$. In a tensile test at yield it is $\tfrac12\sigma_y$. If this value is the threshold in all cases,

$$
\sigma_1-\sigma_3=\sigma_y .
$$

**Von Mises** (distortion energy). Split the stress into its mean and its deviator, $s_{ij}=\sigma_{ij}-\tfrac13\sigma_{kk}\delta_{ij}$. Hooke's law splits in the same way: the mean stress gives $\varepsilon_{kk}=\sigma_{kk}/(3K)$, the deviator gives a change of shape $s_{ij}/(2G)$, with $K$ and $G$ the bulk and shear moduli. In the energy density $W=\tfrac12\sigma_{ij}\varepsilon_{ij}$ the cross terms contain $s_{kk}=0$ and vanish:

$$
W=\frac{\sigma_{kk}^2}{18K}+\frac{s_{ij}s_{ij}}{4G} .
$$

The first term is the energy of the change of volume. The criterion says that yielding starts when the second, the energy of *distortion*, reaches a critical value. In a tensile test $s=\sigma\,\mathrm{diag}(\tfrac23,-\tfrac13,-\tfrac13)$, so $s_{ij}s_{ij}=\tfrac23\sigma^2$. It is then convenient to define the **equivalent stress**

$$
\sigma_\text{eq}=\sqrt{\tfrac32\,s_{ij}s_{ij}}=\sqrt{\tfrac12\left[(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2\right]} ,
$$

which equals $\sigma$ in simple tension. The criterion is $\sigma_\text{eq}=\sigma_y$. With general axes and $\sigma_{33}=\sigma_{13}=\sigma_{23}=0$ (plane stress),

$$
\sigma_\text{eq}^2=\sigma_{11}^2-\sigma_{11}\sigma_{22}+\sigma_{22}^2+3\sigma_{12}^2 .
$$

**How much they differ.** In pure shear $\tau$ the principal stresses are $\tau,0,-\tau$. Tresca gives yielding at $\tau=\sigma_y/2=0.500\,\sigma_y$, von Mises at $\tau=\sigma_y/\sqrt3=0.577\,\sigma_y$, or $15\%$ more. This is the greatest difference possible, and in tension they agree by construction. Tests on ductile metals generally lie closer to von Mises; Tresca is simpler and errs on the safe side.

![Left: computed stress-strain cycle of a metal with linear hardening, loaded to 1.6 per cent strain, unloaded along a line with the elastic slope, and reloaded; yielding resumes at the stress reached before, higher than the original one. The strain left at zero stress is plastic. Right: yield limits in plane stress, with the two in-plane principal stresses divided by the yield stress. Inside the ellipse (von Mises) or the hexagon (Tresca) the material is elastic; the two differ most in pure shear, marked with a dot on each](../../../figures/continuum-mechanics/stress-and-constitutive-laws/hardening-cycle-and-yield-loci.svg)

## The direction of flow

When the metal yields under a complex stress, which way does it deform? The **flow rule** associated with von Mises states that the increment of plastic strain is proportional to the deviatoric stress:

$$
\dd\varepsilon^p_{ij}=\dd\Lambda\,s_{ij},\qquad \dd\Lambda\ge0 .
$$

It is an assumption, but a well-tested one. It gives $\dd\varepsilon^p_{kk}=0$ because $s_{kk}=0$, and it makes the plastic work $\sigma_{ij}\,\dd\varepsilon^p_{ij}=\dd\Lambda\,s_{ij}s_{ij}$ positive: plastic flow dissipates. Note that the stress fixes the *increment* of the strain, not the strain. For a bar in tension the rule gives $\dd\varepsilon^p_{22}=-\tfrac12\dd\varepsilon^p_{11}$: in plastic flow the bar contracts as if Poisson's ratio were $\tfrac12$.

The multiplier $\dd\Lambda$ is not free. During flow the stress must stay on the yield limit. That condition, together with the imposed deformation or with the hardening law of the next section, determines it.

## Hardening

A paper clip bent back and forth becomes harder to bend at the same place. In **isotropic hardening** the elastic region grows in all directions as plastic strain accumulates. A linear law in tension, valid for small strains, is

$$
\sigma=\sigma_y+H\,\varepsilon^p,
$$

with $H$, in pascals, the hardening modulus. Add the increments $\dd\sigma/Y$ and $\dd\sigma/H$ of the two strains: the slope of the curve past yield is $YH/(Y+H)$. With $H=0$ the material is **perfectly plastic** and flows at constant stress.

After unloading, the metal remains elastic up to the greatest stress it has already borne. This is why cold-drawn wire is stronger than annealed wire. Real metals pulled into the plastic range also yield *earlier* when they are then compressed, the **Bauschinger effect**. It is described by **kinematic hardening**, in which the elastic region shifts instead of growing.

**Necking.** At large strain one must use the true stress $\sigma=F/A$ and the logarithmic strain $\varepsilon=\ln(L/L_0)$. With the small elastic strain neglected the volume is constant, so $A=A_0e^{-\varepsilon}$ and $F=\sigma A_0e^{-\varepsilon}$. The force stops growing when $\dd F=0$, that is

$$
\frac{\dd\sigma}{\dd\varepsilon}=\sigma .
$$

Beyond that point a slightly thinner section can no longer make up by hardening for its loss of area, so all further strain concentrates there: a **neck** forms. For a power law $\sigma=C\varepsilon^n$ the condition gives $\varepsilon=n$.

## Worked examples

Take a mild steel with $\sigma_y=250\unit{MPa}$ and $Y=200\unit{GPa}$, treated as perfectly plastic.

**Springback.** A bar is stretched to a strain of $1.00\%$ and released. The elastic part is $250/200\,000=0.125\%$. A permanent strain of $0.875\%$ remains.

**A shaft bent and twisted.** At the surface of a shaft of diameter $40\unit{mm}$, a bending moment of $600\unit{N\,m}$ gives $\sigma_{11}=32M/(\pi d^3)=95.5\unit{MPa}$ and a torque of $800\unit{N\,m}$ gives $\sigma_{12}=16T/(\pi d^3)=63.7\unit{MPa}$. Then $\sigma_\text{eq}=\sqrt{95.5^2+3\cdot63.7^2}=146\unit{MPa}$, a safety factor of $1.71$. Tresca gives $\sigma_1-\sigma_3=\sqrt{95.5^2+4\cdot63.7^2}=159\unit{MPa}$ and a factor of $1.57$.

**A beam at its limit.** A bar of rectangular section, $b=20\unit{mm}$ wide and $h=40\unit{mm}$ deep, is bent. While it is elastic, the stress grows in proportion to the distance from the middle. The surface yields at the moment $M_y=\sigma_y\,bh^2/6=1.33\unit{kN\,m}$. The bar does not collapse: the interior is still elastic. If the bending continues, the yielded zone spreads towards the middle until the whole of one half pulls with $\sigma_y$ and the whole of the other pushes. Each half carries $\sigma_ybh/2$, and their centres are $h/2$ apart, so

$$
M_p=\sigma_y\,\frac{bh}2\cdot\frac h2=\sigma_y\,\frac{bh^2}4=2.00\unit{kN\,m} .
$$

This is $1.5$ times $M_y$. Yielding at one point is not yet the failure of the structure, and engineers use this reserve.

## Checks

- **Pressure.** Adding the same number to all principal stresses changes neither criterion.
- **Tension.** With $\sigma_2=\sigma_3=0$ both give $\sigma_1=\sigma_y$.
- **No hardening, infinite hardening.** The slope $YH/(Y+H)$ goes to $0$ for $H\to0$ and to $Y$ for $H\to\infty$, where no plastic strain occurs.

## Common mistakes and limits

- **Comparing each stress component with $\sigma_y$.** The components depend on the axes; the criteria use invariants.
- **Forgetting the third principal stress in Tresca.** For $\sigma_1=\sigma_2=\sigma$ in a thin sheet the greatest shear is $\sigma/2$, not zero.
- **Reading a stress from a strain.** After plastic flow that needs the whole history.
- **Using these criteria for soil, concrete or polymers.** There the resistance depends on the pressure, often because of friction or voids.
- **Ignoring rate and temperature.** Hot metal under constant load creeps, with no sharp threshold.
- **Confusing yielding with fracture.** Ductile metals yield long before they break; glass and other brittle solids at room temperature normally break first, at a flaw.

## Connections

The page starts where the [elastic moduli](elastic-moduli.md) stop being enough, and uses the principal and deviatoric stresses of the [stress tensor](stress-tensor.md). *Dislocations* explain why crystals slide at stresses far below those needed to shift a whole plane at once, and why they harden. *Fracture mechanics* deals with the other way to fail, and there the plastic zone at the tip of a crack is what makes metals tough. *Viscoelasticity* describes time-dependent response without a threshold.
