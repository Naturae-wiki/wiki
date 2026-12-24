---
id: statistical-mechanics/stochastic-and-nonequilibrium-processes/green-kubo-relations
title: Green-Kubo relations
summary: Transport coefficients expressed as time integrals of equilibrium correlation functions.
prerequisites:
- statistical-mechanics/stochastic-and-nonequilibrium-processes/fluctuation-dissipation-theorem
- statistical-mechanics/kinetic-theory/transport-coefficients
tags: [statistical-mechanics, green-kubo-relations, transport-coefficients, viscosity, molecular-dynamics]
aliases: [relazioni di Green-Kubo, formule di Green-Kubo]
references:
  - title: Green–Kubo relations
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Green%E2%80%93Kubo_relations
    license: CC-BY-SA-4.0
    note: Checked the 1954 and 1957 dates, the stress formula for viscosity, the order of limits, the finite-size effect on diffusion and the long-time tails.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The viscosity of a liquid describes what happens when it is stirred. It can nevertheless be found by watching the liquid at rest. The Green-Kubo relations express each transport coefficient as the area under the time correlation of a spontaneously fluctuating flux. Unlike the estimates of [kinetic theory](../kinetic-theory/transport-coefficients.md), they do not need a dilute gas, and they are a standard way to compute transport in liquids on a computer.

## The idea in words

In a fluid at rest there is no net flow of momentum, heat or charge on average. At any instant, however, the flux is not exactly zero. More molecules may happen to move one way than the other. Such an accidental flux lasts for a short time and then disappears through collisions.

Two properties decide how well the fluid conducts. One is the size of the accidental fluxes. The other is how long they persist. A weak external gradient only gives a small bias to fluxes that already come and go by themselves. If a flux survives for long, the bias accumulates and the steady flow is large. The coefficient is therefore, roughly, the mean square of the flux multiplied by its memory time. The exact version replaces this product by the integral of the correlation function.

## Precise statement

Averages $\langle\cdot\rangle$ are taken in equilibrium at temperature $T$, without any applied gradient, for $N$ particles in a volume $V$. The Boltzmann constant is $k_\text{B}$. For an isotropic fluid,

$$
D = \int_0^\infty\langle v_x(t)\,v_x(0)\rangle\,\dd t
$$

$$
\sigma = \frac{1}{Vk_\text{B}T}\int_0^\infty\langle J_x(t)\,J_x(0)\rangle\,\dd t
$$

$$
\eta = \frac{V}{k_\text{B}T}\int_0^\infty\langle\Pi_{xz}(t)\,\Pi_{xz}(0)\rangle\,\dd t
$$

$$
\kappa = \frac{V}{k_\text{B}T^2}\int_0^\infty\langle q_x(t)\,q_x(0)\rangle\,\dd t
$$

- $D$ is the self-diffusion coefficient ($\mathrm{m^2/s}$) and $v_x$ one velocity component of one particle.
- $\sigma$ is the electrical conductivity ($\mathrm{S/m}$) and $J_x = \sum_iq_iv_{ix}$ the total current of the charges $q_i$, in $\mathrm{A\,m}$.
- $\eta$ is the shear viscosity ($\mathrm{Pa\,s}$) and $\Pi_{xz}$ the flux along $z$ of momentum along $x$, averaged over the volume, in $\mathrm{Pa}$.
- $\kappa$ is the thermal conductivity ($\mathrm{W/(m\,K)}$) and $q_x$ the volume average of the heat flux, in $\mathrm{W/m^2}$.

For particles of mass $m$ with pair forces, the momentum flux is

$$
\Pi_{xz} = \frac1V\left[\sum_im\,v_{ix}v_{iz}+\sum_{i<j}x_{ij}\,F_{ij,z}\right]
$$

where $x_{ij}$ is the $x$ component of the separation $\vec r_i-\vec r_j$ and $\vec F_{ij}$ the force on $i$ due to $j$. The first term is momentum carried by moving particles, the only one present in a dilute gas. The second is momentum passed on by forces, which dominates in a liquid. The relations are due to Melville Green (1954) and Ryogo Kubo (1957).

## Derivation for a mechanical force

Let a constant force $F$ be switched on, adding $-FA$ to the energy. We want the steady value of the rate $\dot A$. The [linear response](linear-response.md) formula with $B = \dot A$ gives the response function

$$
\chi_{\dot AA}(t) = -\frac{1}{k_\text{B}T}\,\frac{\dd}{\dd t}\langle\dot A(t)\,A(0)\rangle
$$

In equilibrium only the time difference matters, so $\langle\dot A(t)A(0)\rangle = \langle\dot A(0)A(-t)\rangle$. Its derivative with respect to $t$ is $-\langle\dot A(0)\dot A(-t)\rangle = -\langle\dot A(t)\dot A(0)\rangle$. The two minus signs cancel:

$$
\chi_{\dot AA}(t) = \frac{1}{k_\text{B}T}\langle\dot A(t)\,\dot A(0)\rangle
$$

Long after the force has been switched on, the mean rate is $F$ times the integral of the response function,

$$
\langle\dot A\rangle = \frac{F}{k_\text{B}T}\int_0^\infty\langle\dot A(t)\,\dot A(0)\rangle\,\dd t
$$

**Diffusion.** Push one particle with $F$ along $x$, so $A = x$ and $\dot A = v_x$. The ratio $\langle v_x\rangle/F$ is the mobility, and the Einstein relation says that $D$ is the mobility times $k_\text{B}T$. The first formula follows.

**Conductivity.** An electric field $\mathcal E$ along $x$ adds $-\mathcal E\sum_iq_ix_i$ to the energy. Hence $\dot A = J_x$, and $\sigma = \langle J_x\rangle/(V\mathcal E)$ is the second formula.

## Derivation for the viscosity

No simple force in the energy produces a velocity gradient, so we compare two descriptions of the same spontaneous fluctuation. Consider the wave of transverse momentum

$$
g_k(t) = \sum_im\,v_{ix}\,e^{-\mathrm ikz_i}
$$

with a very small wavenumber $k$. At a given instant the velocities are independent with $\langle v_{ix}^2\rangle = k_\text{B}T/m$, so $\langle|g_k|^2\rangle = Nmk_\text{B}T$.

**Macroscopic description.** Momentum diffuses with the kinematic viscosity $\nu = \eta/(nm)$, where $n = N/V$. A wave decays on average as $e^{-\nu k^2t}$, and spontaneous waves follow the same law. Then

$$
\langle|g_k(t)-g_k(0)|^2\rangle = 2Nmk_\text{B}T\left(1-e^{-\nu k^2t}\right)\simeq2Nmk_\text{B}T\,\nu k^2t
$$

for times much shorter than $1/\nu k^2$, which can be made as long as we like by reducing $k$.

**Microscopic description.** Momentum is conserved, so $g_k$ changes only through the flux: $\dot g_k = -\mathrm ikV\,\Pi_{xz}$ for $k\to0$. Integrating and squaring gives a double time integral. As on the [Langevin equation](langevin-equation.md) page, for $t$ much longer than the memory of $\Pi_{xz}$,

$$
\langle|g_k(t)-g_k(0)|^2\rangle = k^2V^2\int_0^t\!\!\int_0^t\langle\Pi_{xz}(s)\,\Pi_{xz}(s')\rangle\,\dd s\,\dd s'\simeq2t\,k^2V^2\int_0^\infty\langle\Pi_{xz}(s)\,\Pi_{xz}(0)\rangle\,\dd s
$$

Equating the two and using $Nm\nu = V\eta$ gives the stated formula. The same reasoning for the energy, with $\langle\delta E^2\rangle\propto k_\text{B}T^2$, gives the one for $\kappa$. This explains the extra factor $T$ in its denominator.

## Worked example: liquid argon on a computer

We simulated $108$ argon atoms, without any flow, by solving Newton's equations in a periodic cube of side $1.83\unit{nm}$. The atoms interact through the Lennard-Jones force, a standard model of a short-range repulsion and a weaker attraction. The density was $1176\unit{kg/m^3}$ and the mean temperature $124\unit K$, a state of the liquid.

![Left: normalized correlation of the velocity (solid) and of the shear stress (dashed) in simulated liquid argon; both vanish within about one picosecond. Right: the viscosity integral as a function of its upper limit; it reaches a plateau near 0.11 mPa s, close to the measured value (dotted)](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/liquid-argon-green-kubo.svg)

**Viscosity.** Stopping the integral at $2\unit{ps}$, on the plateau, gives $\eta = 0.108\unit{mPa\,s}$. A reference correlation of laboratory measurements gives $0.114\unit{mPa\,s}$ at the same temperature and density. The statistical error of this short run is about $4\%$. Runs more than twenty times longer give $0.109\unit{mPa\,s}$, so a real difference of about $4\%$ remains. The simplified force and the small box can both contribute to it.

**Diffusion.** The velocity integral gives $D = 5.4\times10^{-9}\unit{m^2/s}$. This value is too low because the box is small: with $500$ atoms it rises by about $9\%$. The correction is known to be proportional to the inverse of the box side.

**Reading the result.** At time zero $V\langle\Pi_{xz}^2\rangle/k_\text{B}T$ is about $0.63\unit{GPa}$. This is the stiffness with which the liquid resists a very fast shear, before the atoms have time to rearrange. Dividing the viscosity by it gives a memory time of $0.17\unit{ps}$. Viscosity is stiffness multiplied by memory.

## Checks

**Dimensions.** For $\eta$: $\mathrm{m^3\,J^{-1}\,Pa^2\,s} = \mathrm{Pa\,s}$, because $\mathrm{Pa} = \mathrm{J/m^3}$. For $\kappa$: $\mathrm{m^3\,(J\,K)^{-1}\,(W/m^2)^2\,s} = \mathrm{W/(m\,K)}$.

**Langevin particle.** With $\langle v_x(t)v_x(0)\rangle = (k_\text{B}T/m)\,e^{-\gamma t/m}$, where $\gamma$ is the friction coefficient, the integral is $D = k_\text{B}T/\gamma$, the Einstein relation.

**Dilute gas.** Only the first term of $\Pi_{xz}$ counts. Different molecules are uncorrelated, so $\langle\Pi_{xz}^2\rangle = Nm^2\langle v_x^2\rangle\langle v_z^2\rangle/V^2 = N(k_\text{B}T)^2/V^2$. If the memory decays as $e^{-t/\tau_\text{R}}$, the formula gives $\eta = nk_\text{B}T\,\tau_\text{R}$. This is the result of the Boltzmann equation with a single relaxation time $\tau_\text{R}$. For free flight between collisions $\tau_\text{R}\propto1/n$, and $\eta$ does not depend on density, as Maxwell found.

## Common mistakes and limits

- **Integrating to infinity in a finite system.** In a closed box a particle cannot travel for ever, and the exact integral of $\langle v_xv_x\rangle$ over all times is zero. The volume must be made large first and the time long afterwards. In practice one looks for a plateau.
- **Extending the integral into the noise.** Beyond the memory time a computed correlation contains only statistical noise, and its integral wanders. A longer upper limit makes the result worse.
- **Assuming exponential decay.** In fluids the correlations have a weak tail proportional to $t^{-d/2}$ in $d$ dimensions, found in simulations by Alder and Wainwright. A moving particle sets up a slow vortex in the fluid that pushes it from behind. In three dimensions the integral converges. In two it diverges logarithmically, and a transport coefficient independent of the size of the system does not exist.
- **Leaving a mean value in the flux.** The formulas need fluxes with zero average. For the bulk viscosity, for instance, the mean pressure must be subtracted.
- **Expecting nonlinear effects.** The relations give the coefficients for vanishing gradients. The dependence of viscosity on a strong shear is outside them.

## Connections

The relations are the zero-frequency limit of the [fluctuation-dissipation theorem](fluctuation-dissipation-theorem.md). They replace the mean-free-path picture of [transport coefficients](../kinetic-theory/transport-coefficients.md) when the density is high. If two different fluxes are correlated, the same formula gives the cross coefficients, and time-reversal symmetry of the correlation yields the [Onsager relations](../../thermodynamics/irreversible-thermodynamics/onsager-relations.md).
