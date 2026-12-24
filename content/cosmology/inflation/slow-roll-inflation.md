---
id: cosmology/inflation/slow-roll-inflation
title: Slow-roll inflation
summary: Inflation driven by a scalar field rolling slowly down a flat potential, characterized by slow-roll parameters.
prerequisites: [cosmology/inflation/inflationary-expansion]
tags: [cosmology, inflation, scalar-field, inflaton, slow-roll-parameters]
aliases: [inflazione slow-roll, inflazione a rotolamento lento]
references:
  - title: Cosmic inflation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cosmic_inflation
    license: CC-BY-SA-4.0
    note: Checked the flat-potential condition, reheating failure of Guth's model, new inflation (Linde; Albrecht, Steinhardt), r at most 0.06 (2018).
  - title: Lambda-CDM model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lambda-CDM_model
    license: CC-BY-SA-4.0
    note: "Planck 2018 spectral index, 0.965 +/- 0.004; r below 0.06."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Inflation needs a substance with negative pressure that lasts long enough to stretch space by a factor of about $10^{26}$, and then goes away. A cosmological constant has the right pressure but never ends. A scalar field can do both. Picture a ball on a very gentle slope, moving through thick honey. While it creeps along, its height, which stands for potential energy, hardly changes, and an almost constant energy density makes space expand almost exponentially. When the slope steepens the ball runs down, rocks about at the bottom, and its energy turns into heat. The honey is the expansion itself, which acts on the field as friction.

This is **slow-roll inflation**. The field is called the **inflaton**. Nobody knows what it is, or whether it exists. The theory is a framework that turns an assumed potential into numbers that can be compared with the sky.

## The field and its equations

Let $\phi(t)$ be a scalar field with the same value everywhere in space, and $V(\phi)$ its potential energy density. This page uses natural units, $\hbar = c = 1$, usual in this subject: masses, energies, $\phi$ and $H$ are all in $\mathrm{GeV}$, and energy densities in $\mathrm{GeV^4}$. Gravity enters through the **reduced Planck mass**

$$
M = \frac{1}{\sqrt{8\pi G}} = 2.435\times10^{18}\unit{GeV}.
$$

Assume an ordinary kinetic term, no interaction with other fields during inflation, and flat space. A uniform field then has the energy density and pressure

$$
\rho = \tfrac12\dot\phi^2 + V,\qquad p = \tfrac12\dot\phi^2 - V,
$$

which follow from its [energy-momentum tensor](../../mechanics/classical-field-theory/energy-momentum-tensor.md). When the potential term dominates, $p \approx -\rho$, as inflation requires.

**Friedmann equation.** In these units $H^2 = 8\pi G\rho/3$ becomes

$$
H^2 = \frac{1}{3M^2}\left(\tfrac12\dot\phi^2 + V\right).
$$

**Equation of motion.** Energy conservation is $\dot\rho = -3H(\rho + p)$. Here $\dot\rho = \dot\phi\ddot\phi + V'\dot\phi$, with $V' = \dd V/\dd\phi$, and $\rho + p = \dot\phi^2$. Dividing by $\dot\phi$,

$$
\ddot\phi + 3H\dot\phi + V'(\phi) = 0 .
$$

This is the equation of a particle in the potential $V$ with friction coefficient $3H$, as for a [damped oscillator](../../mechanics/oscillations/damped-oscillator.md).

**How fast $H$ changes.** The [previous page](inflationary-expansion.md) found $\dot H = -4\pi G(\rho + p)$, which is now $\dot H = -\dot\phi^2/2M^2$. The parameter that decides whether space accelerates is therefore

$$
\epsilon \equiv -\frac{\dot H}{H^2} = \frac{\dot\phi^2}{2M^2H^2},\qquad \ddot a > 0 \iff \epsilon < 1 .
$$

These results are exact under the stated assumptions.

## The slow-roll approximation

Two conditions make the motion simple:

1. the kinetic energy is small, $\frac12\dot\phi^2 \ll V$, so that $H^2 \approx V/3M^2$;
2. the acceleration is small, $|\ddot\phi| \ll 3H|\dot\phi|$, so that friction balances the slope: $3H\dot\phi \approx -V'$.

The second makes the first last. When both hold, the state of the field depends on the shape of $V$ alone. Insert the second into $\epsilon$, and then use the first:

$$
\epsilon \approx \frac{1}{2M^2H^2}\,\frac{V'^2}{9H^2} = \frac{V'^2}{18M^2H^4} \approx \frac{M^2}{2}\left(\frac{V'}{V}\right)^2 \equiv \epsilon_V .
$$

For the other condition, differentiate $3H\dot\phi \approx -V'$ in time: $3\dot H\dot\phi + 3H\ddot\phi \approx -V''\dot\phi$. Dividing by $3H^2\dot\phi$,

$$
\frac{\ddot\phi}{H\dot\phi} \approx -\frac{V''}{3H^2} - \frac{\dot H}{H^2} \approx \epsilon_V - \eta_V,
\qquad \eta_V \equiv M^2\,\frac{V''}{V} .
$$

The numbers $\epsilon_V$ and $\eta_V$ are the **slow-roll parameters**. The first measures the slope of the potential, the second its curvature, both in units set by the Planck mass. Slow roll requires

$$
\epsilon_V \ll 1,\qquad |\eta_V| \ll 1 .
$$

These are conditions on the potential. They are necessary, but the field must also be moving slowly. Usually this takes care of itself. If $\dot\phi$ starts too large, the slope is negligible, $\ddot\phi \approx -3H\dot\phi$, and $\dot\phi$ falls as $a^{-3}$. After a few e-folds only the slow motion is left. The slow-roll solution is an *attractor*, provided that the potential is flat over a long enough range.

**Counting e-folds.** While the field moves from $\phi$ to $\phi_e$, where inflation ends,

$$
N = \int H\,\dd t = \int_\phi^{\phi_e}\frac{H}{\dot\phi}\,\dd\phi \approx \frac{1}{M^2}\int_{\phi_e}^{\phi}\frac{V}{V'}\,\dd\phi ,
$$

because $H/\dot\phi \approx -3H^2/V' \approx -V/(M^2V')$. The end is set by $\epsilon_V \approx 1$.

## Worked example: a quadratic potential

Take $V = \frac12m^2\phi^2$, the potential of a free particle of mass $m$. Then $V'/V = 2/\phi$ and $V''/V = 2/\phi^2$, so

$$
\epsilon_V = \eta_V = \frac{2M^2}{\phi^2} .
$$

**End and beginning.** $\epsilon_V = 1$ gives $\phi_e = \sqrt2\,M$. The number of e-folds is $N = (\phi^2 - \phi_e^2)/4M^2$, so $\phi^2 = (4N + 2)M^2$. For $N = 60$, $\phi = 15.6\,M = 3.8\times10^{19}\unit{GeV}$ and $\epsilon_V = 1/121 = 0.0083$.

**The motion.** $H \approx m\phi/(\sqrt6\,M)$ and $\dot\phi = -m^2\phi/3H = -\sqrt{2/3}\,mM$. The field falls at constant speed.

**How good is it?** The figure compares this with a numerical solution of the full equations, started at $\phi = 15.6\,M$ with the slow-roll velocity. Inflation ends at $\phi = 1.01\,M$ rather than $1.41\,M$, after $61.1$ e-folds rather than $60$. The approximation fails only in the last e-fold or so.

![(a) The quadratic potential, in units of the squared field mass times the squared Planck mass. The dots show the field when 60, 50 and so on down to 0 e-folds of inflation remain, and the shaded strip is where the slope is too steep for slow roll. (b) The field against time. The numerical solution (solid) follows the slow-roll line (dotted) during inflation (shaded), then oscillates about the minimum with decreasing amplitude.](../../../figures/cosmology/inflation/slow-roll-quadratic-potential.svg)

**Energy scale.** Quantum fluctuations of the field produce density perturbations. Their squared amplitude, derived on the next page, is $A_s = V/(24\pi^2M^4\epsilon_V)$, and the observed value is about $2.1\times10^{-9}$. So

$$
V = 24\pi^2\times0.0083\times2.1\times10^{-9}\,M^4 = 4.1\times10^{-9}\,M^4 = (1.95\times10^{16}\unit{GeV})^4 .
$$

This gives $m = \sqrt{2V}/\phi = 1.4\times10^{13}\unit{GeV}$ and $H = 9.0\times10^{13}\unit{GeV}$, or $1.4\times10^{38}\unit{s^{-1}}$. The inflation shown in the figure lasts $18.1/m \approx 8\times10^{-37}\unit{s}$. Although $\phi$ is larger than the Planck mass, the energy density is far below $M^4$. This is the usual argument for neglecting quantum gravity, though not a proof that such a potential stays flat.

## Confronting observation

The same fluctuations have a strength that varies slightly with scale, described by a spectral index $n_s$, and are accompanied by gravitational waves, described by the tensor-to-scalar ratio $r$. For a single slow-rolling field,

$$
n_s - 1 \approx 2\eta_V - 6\epsilon_V,\qquad r \approx 16\,\epsilon_V ,
$$

evaluated about 50 to 60 e-folds before the end. The derivation belongs to *primordial perturbations from inflation*.

- **Quadratic potential**, $N = 60$: $n_s = 0.967$ and $r = 0.13$.
- **Plateau potential**, $V = V_0\left(1 - e^{-b\phi/M}\right)^2$ with $b = \sqrt{2/3}$. For large $\phi$, $V'/V \approx 2b\,e^{-b\phi/M}/M$ and $N \approx e^{b\phi/M}/2b^2$. Eliminating the exponential, $\epsilon_V \approx 1/(2b^2N^2) = 3/4N^2$ and $\eta_V \approx -1/N$. To first order in $1/N$, $n_s \approx 1 - 2/N$ and $r \approx 12/N^2$. For $N = 60$, $n_s \approx 0.967$ and $r \approx 0.003$.

The Planck analysis published in 2018 gives $n_s = 0.965 \pm 0.004$, which fits both. The gravitational waves have not been seen. The limit was about $r < 0.06$ in 2018, and the BICEP/Keck result of 2021 lowered it to $r < 0.036$, at $95\%$ confidence. The quadratic model, the simplest of all, is therefore excluded in this basic form, while plateau models pass this test. (Analyses of 2025 that add other data give a somewhat higher $n_s$, so the ranking of the plateau models is not settled.) The data thus test particular potentials. They do not single out one.

## The end of inflation

When $\epsilon$ reaches 1 the friction can no longer hold the field. It falls to the minimum and oscillates. For a quadratic minimum, kinetic and potential energy are equal on average, so the mean pressure $\langle\frac12\dot\phi^2 - V\rangle$ vanishes and the field dilutes like matter, $\rho \propto a^{-3}$. Its couplings to other particles, however weak, then let it decay into a hot plasma. This is **reheating**. It is the step that Guth's original model could not complete, and that the new inflation of Linde, and of Albrecht and Steinhardt, made possible.

## Checks

- **Dimensions.** In natural units $V'/V$ is an inverse energy and $M$ an energy, so $\epsilon_V$, $\eta_V$ and $N$ are pure numbers. $H^2 = V/3M^2$ is $\mathrm{GeV^4/GeV^2}$.
- **Flat limit.** For $V' \to 0$ with $V$ fixed, $\epsilon \to 0$ and expansion becomes exactly exponential, but inflation never ends.
- **No gravity.** For $M \to \infty$ the friction $H$ vanishes and $\epsilon_V \to \infty$: the field simply oscillates. Slow roll is an effect of gravity.

## Common mistakes

- **Confusing $\epsilon$ with $\epsilon_V$.** The first describes the actual expansion, the second the potential. They agree only in slow roll.
- **Setting $\dot\phi = 0$.** The slow motion is essential, because it ends inflation.
- **Reading the figure as motion in space.** The field moves in the space of its values. It has the same value everywhere.
- **Forgetting the factor in the Planck mass.** Texts that use $1/\sqrt G = 1.22\times10^{19}\unit{GeV}$ have extra factors of $8\pi$.
- **Mixing definitions.** Some authors use $\eta$ for other combinations, such as $-\ddot\phi/H\dot\phi$.

## Connections

The page supplies the mechanism that [inflationary expansion](inflationary-expansion.md) assumed. The particles of a field with $V = \frac12m^2\phi^2$ are described in [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md). *Primordial perturbations from inflation* adds small quantum variations to the uniform $\phi(t)$ found here, and *dark energy and the cosmological constant* discusses whether a similar field could drive the acceleration today.
