---
id: fluid-dynamics/instabilities-and-turbulence/turbulence-modeling
title: Turbulence modeling
summary: "Closure approaches such as Reynolds averaging and large-eddy simulation for predicting turbulent flows."
prerequisites: [fluid-dynamics/instabilities-and-turbulence/kolmogorov-cascade]
tags: [fluid-dynamics, turbulence, reynolds-averaging, eddy-viscosity, large-eddy-simulation]
aliases: [modelli di turbolenza, equazioni di Reynolds mediate, simulazione a grandi vortici]
references:
  - title: "Turbulence modeling"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Turbulence_modeling"
    license: "CC-BY-SA-4.0"
    note: "Checked the closure problem, Boussinesq's proposal of 1877, Smagorinsky's formula for large-eddy simulation, the k-epsilon and Reynolds stress models, and the limits of eddy viscosity."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An engineer who designs a pipeline does not want to know where every eddy will be at every instant. The pressure drop is enough, and that is an average. It is tempting, then, to average the equations of motion and solve for the average alone. The attempt fails in an instructive way: the average flow feels the eddies, and the averaged equations do not say how strongly. Turbulence modeling is the craft of supplying the missing information.

## The idea in words

A computation that follows every eddy down to the smallest is called **direct numerical simulation** (DNS). It needs no model, but the [Kolmogorov cascade](kolmogorov-cascade.md) shows its price: about $\mathrm{Re}^{9/4}$ points in space, far too many for a wing or a storm. Two compromises are common.

- **Reynolds averaging** (RANS) computes only the mean flow. The effect of *all* the eddies is modelled.
- **Large-eddy simulation** (LES) computes the large eddies, which depend on the particular flow, and models only the *small* ones, which are nearly universal.

In both cases the eddies left out carry momentum from place to place, as molecules do in ordinary viscosity. The oldest and simplest model takes this likeness literally and gives them a viscosity of their own.

## Averaging the equations

Consider an incompressible fluid with density $\rho$, kinematic viscosity $\nu$ and no body forces. Write the velocity and the pressure as mean plus fluctuation,

$$
v_i = V_i + u_i,\qquad p = P + p',\qquad \langle u_i\rangle = 0,\quad \langle p'\rangle = 0 .
$$

The brackets are an average over many repetitions of the flow or, if its statistics are steady, over a long time. Such an average is linear, commutes with derivatives, and satisfies $\langle V_iu_j\rangle = V_i\langle u_j\rangle = 0$. Repeated indices are summed.

The mean of $\partial v_i/\partial x_i = 0$ is $\partial V_i/\partial x_i = 0$, and by subtraction $\partial u_i/\partial x_i = 0$. Thanks to incompressibility the Navier-Stokes equations can be written

$$
\frac{\partial v_i}{\partial t} + \frac{\partial(v_iv_j)}{\partial x_j} = -\frac1\rho\frac{\partial p}{\partial x_i} + \nu\nabla^2v_i .
$$

The linear terms simply become the same terms for the mean. The product does not:

$$
\langle v_iv_j\rangle = V_iV_j + \langle V_iu_j\rangle + \langle u_iV_j\rangle + \langle u_iu_j\rangle = V_iV_j + \langle u_iu_j\rangle .
$$

The result is the **Reynolds-averaged equation**,

$$
\frac{\partial V_i}{\partial t} + V_j\frac{\partial V_i}{\partial x_j} = -\frac1\rho\frac{\partial P}{\partial x_i} + \frac{\partial}{\partial x_j}\left(\nu\frac{\partial V_i}{\partial x_j} - \langle u_iu_j\rangle\right).
$$

The quantity $-\rho\langle u_iu_j\rangle$, in pascals, acts on the mean flow like an additional stress. It is the **Reynolds stress**: the momentum that the fluctuations carry.

**The closure problem.** The Reynolds stress is a symmetric tensor with six independent components. We have four equations, for $V_i$ and $P$, and ten unknowns. One can derive an exact equation for $\langle u_iu_j\rangle$ from that for $u_i$, but the nonlinear term brings in $\langle u_iu_ju_k\rangle$, whose equation contains products of four, and so on. The chain does not close. At some point an assumption must be made that does not follow from the equations of motion.

## Eddy viscosity

In 1877 Joseph Boussinesq proposed to relate the turbulent stresses to the mean flow through an increased viscosity. In modern form, with the mean strain rate $S_{ij} = \tfrac12(\partial V_i/\partial x_j + \partial V_j/\partial x_i)$ and the kinetic energy of the fluctuations per unit mass $K = \tfrac12\langle u_iu_i\rangle$,

$$
-\langle u_iu_j\rangle = 2\nu_\text{t}S_{ij} - \tfrac23K\delta_{ij} .
$$

The last term makes the traces agree, since $S_{ii} = 0$: both sides give $-2K$. The **eddy viscosity** $\nu_\text{t}$, in $\mathrm{m^2/s}$, is a property of the *flow*, not of the fluid. It is of the order of the speed times the size of the eddies that carry the momentum. Models differ in how they estimate these two.

**Mixing length.** Take a mean flow $V(y)$ parallel to a wall at $y = 0$. In Ludwig Prandtl's picture, a lump of fluid moves across the stream by a length $\ell_\text{m}$ and arrives with a velocity that differs from its surroundings by about $\ell_\text{m}|\dd V/\dd y|$. That is the speed of the eddies, so

$$
\nu_\text{t} = \ell_\text{m}^2\left|\frac{\dd V}{\dd y}\right| .
$$

**The $k$-$\varepsilon$ model.** Here $\nu_\text{t}$ is built from two quantities carried by the flow: $K$ (the $k$ of the name) and the dissipation rate $\varepsilon$, each with its own modelled transport equation. The only combination with the right units is

$$
\nu_\text{t} = C_\mu\frac{K^2}\varepsilon ,
$$

usually with $C_\mu = 0.09$. This number can be understood. In a simple shear flow $\tau = -\langle u_xu_y\rangle = \nu_\text{t}\,\dd V/\dd y$, and the mean flow feeds the fluctuations with the power $\tau\,\dd V/\dd y$ per unit mass. Where this equals $\varepsilon$, multiplying the two relations gives $\tau^2 = \nu_\text{t}\varepsilon = C_\mu K^2$. In many shear layers $\tau \approx 0.3\,K$, and so $C_\mu \approx 0.09$.

## The logarithmic profile near a wall

The mixing length already gives an important result. Let $\tau_\text{w}$ be the friction stress on a smooth wall, and define the **friction velocity** $u_* = \sqrt{\tau_\text{w}/\rho}$. We assume that

- close to the wall, compared with the size of the flow, the total stress is nearly constant and equal to $\tau_\text{w}$;
- we are nevertheless at many times $\nu/u_*$ from the wall, so that ordinary viscosity is negligible;
- the size of the eddies is limited by the distance from the wall, $\ell_\text{m} = \kappa y$, with $\kappa$ a pure number.

Then $\nu_\text{t}\,\dd V/\dd y = u_*^2$ becomes

$$
\kappa^2y^2\left(\frac{\dd V}{\dd y}\right)^2 = u_*^2
\quad\Rightarrow\quad \frac{\dd V}{\dd y} = \frac{u_*}{\kappa y}
\quad\Rightarrow\quad \frac V{u_*} = \frac1\kappa\ln\frac{u_*y}\nu + B .
$$

The constant of integration $B$ depends on the viscous layer below. Experiments on smooth walls give about $\kappa = 0.41$ and $B = 5$. This is the **law of the wall**.

![Left: artificial velocity signal at one point, built from waves with the five-thirds spectrum. DNS follows all of it, LES only the slow part, and RANS only the mean. Right: velocity between two walls for the same average speed. The turbulent profile, computed with a mixing length, is much flatter than the laminar parabola and much steeper at the walls](../../../figures/fluid-dynamics/instabilities-and-turbulence/averaged-signal-and-channel-profile.svg)

## Large-eddy simulation

LES replaces the average by a **filter**: a local mean over a region of width $\Delta$, usually close to the spacing of the computational grid. Denote it by a tilde. If $\Delta$ is uniform, the filter commutes with derivatives, and the same steps as before give the Navier-Stokes equations for $\tilde v_i$ with a **subgrid stress** $-\rho\left(\widetilde{v_iv_j} - \tilde v_i\tilde v_j\right)$. It represents what is lost below $\Delta$. In the model of Joseph Smagorinsky it has the same form as the Boussinesq formula, with $\tilde S_{ij}$, the strain rate of $\tilde v_i$, in place of $S_{ij}$ (the part proportional to $\delta_{ij}$ is simply added to the pressure), and with the eddy viscosity

$$
\nu_\text{t} = (C_\text{s}\Delta)^2\,S,\qquad S = \sqrt{2\tilde S_{ij}\tilde S_{ij}} ,
$$

which is a mixing length $C_\text{s}\Delta$ in three dimensions.

**The constant from the five-thirds law.** Suppose that the filter removes exactly the wavenumbers above $k_\text{c} = \pi/\Delta$, that $k_\text{c}$ lies in the inertial range, and that the subgrid model must drain the power $\varepsilon$ of the cascade. For isotropic turbulence the mean of $S^2$ is twice the integral of $k^2E(k)$. With $E = C\varepsilon^{2/3}k^{-5/3}$, extended down to $k = 0$ at little cost because the integrand is concentrated at large $k$,

$$
\langle S^2\rangle = 2\int_0^{k_\text{c}}k^2E\,\dd k = 2C\varepsilon^{2/3}\cdot\tfrac34k_\text{c}^{4/3} = \tfrac32C\varepsilon^{2/3}k_\text{c}^{4/3} .
$$

The power drained is $\varepsilon = \langle\nu_\text{t}S^2\rangle \approx (C_\text{s}\Delta)^2\langle S^2\rangle^{3/2}$, where we have neglected the fluctuations of $S$. Inserting the first formula, $\varepsilon$ cancels:

$$
C_\text{s}\Delta = \left(\frac2{3C}\right)^{3/4}\frac1{k_\text{c}}
\quad\Rightarrow\quad C_\text{s} = \frac1\pi\left(\frac2{3C}\right)^{3/4} \approx 0.17
$$

for $C = 1.5$. In flows with strong mean shear and near walls this value drains too much, and smaller ones, around $0.1$, are often used.

## Worked examples

**Air between two plates.** The plates are $2h = 10\unit{cm}$ apart. Let $\nu = 1.5\times10^{-5}\unit{m^2/s}$, $\rho = 1.2\unit{kg/m^3}$ and $u_* = 0.30\unit{m/s}$. The stress on the wall is $\rho u_*^2 = 0.108\unit{Pa}$. A balance of forces on the air gives a pressure drop of $\rho u_*^2/h = 2.2\unit{Pa}$ per metre.

At $y = 1\unit{cm}$ we have $u_*y/\nu = 200$, and the law of the wall gives $V = 0.30\,(\ln200/0.41 + 5)\unit{m/s} = 5.4\unit{m/s}$. With the same formulas the eddy viscosity is $\kappa u_*y = 1.2\times10^{-3}\unit{m^2/s}$, about $80$ times that of air. Integrating the mixing-length model across the channel, with a correction that shortens $\ell_\text{m}$ in the viscous layer, gives an average speed of $5.7\unit{m/s}$. If the flow could stay laminar, the same pressure drop would drive it at $u_*^2h/(3\nu) = 100\unit{m/s}$.

**LES of the wind.** On the page on the cascade, a wind with eddies of $L = 100\unit{m}$ and $\varepsilon = 0.010\unit{W/kg}$ needed some $2\times10^{15}$ points. Choose instead $\Delta = 5\unit{m}$, that is $20^3 = 8000$ points in a cube of side $L$. The filter then cuts at $k_\text{c} = \pi/\Delta$, ten times $2\pi/L$. By the estimate made there, eddies smaller than this cut hold about $22$ per cent of the energy, so the simulation follows nearly $80$ per cent.

With $C_\text{s}\Delta = 0.85\unit{m}$, the balance $\varepsilon = (C_\text{s}\Delta)^2S^3$ gives $S = 0.24\unit{s^{-1}}$ and $\nu_\text{t} = 0.17\unit{m^2/s}$, some ten thousand times the viscosity of air. The length $(\nu_\text{t}^3/\varepsilon)^{1/4}$ is now $0.85\unit{m}$. It equals $C_\text{s}\Delta$ exactly, since $\nu_\text{t}^3 = (C_\text{s}\Delta)^6S^3$. The model has moved the end of the cascade from a millimetre to a size that the grid can almost resolve.

## Checks

- **Dimensions.** $K^2/\varepsilon$ is in $\mathrm{(m^2/s^2)^2/(m^2/s^3) = m^2/s}$, as is $\Delta^2S$.
- **Fine grid.** As $\Delta \to 0$, $\nu_\text{t} \to 0$: LES becomes DNS.
- **No fluctuations.** With $u_i = 0$ the averaged equation is the Navier-Stokes equation.

## Common mistakes and limits

- **Thinking that averaging is itself an approximation.** The averaged equations are exact. The approximation is the closure.
- **Treating $\nu_\text{t}$ as a constant of the fluid.** It changes from point to point and vanishes at a solid wall.
- **Trusting the likeness with molecules too far.** Molecular paths are tiny compared with the flow; the large eddies are as wide as the flow itself. The stress may then depend on conditions elsewhere and upstream. Eddy-viscosity models are often poor in strongly curved, rotating or separated flows. **Reynolds stress models** drop the assumption and solve modelled equations for all six components.
- **Using the law of the wall where its assumptions fail**, for instance near a separation point, where $u_* = 0$.
- **Expecting LES to be cheap near walls.** There the "large" eddies are themselves small.
- **Taking agreement in one flow as proof.** The coefficients are fitted to a set of simple flows, and a model should be tested on cases like the one of interest.

## Connections

The page uses the energy budget and the spectrum of the [Kolmogorov cascade](kolmogorov-cascade.md), and answers the question of cost raised there. The mean profile near a wall is the turbulent counterpart of the laminar *boundary layer*, and enters the estimate of *lift and drag*. Averaged equations with modelled fluxes are also the working basis of *climate models* and weather forecasts, whose grids are much wider than most eddies.
