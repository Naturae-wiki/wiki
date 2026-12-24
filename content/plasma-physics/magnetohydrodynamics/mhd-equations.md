---
id: plasma-physics/magnetohydrodynamics/mhd-equations
title: MHD equations
summary: "Single-fluid equations coupling fluid motion to Maxwell's equations for a conducting plasma."
prerequisites: [plasma-physics/magnetohydrodynamics/fluid-description-of-plasmas]
tags: [plasma-physics, plasma, magnetohydrodynamics, induction-equation, magnetic-pressure, ohms-law]
aliases: [equazioni della magnetoidrodinamica, magnetoidrodinamica ideale e resistiva]
references:
  - title: "The effect of anisotropic viscosity on the nonlinear MHD kink instability"
    author: "James Quinn, David MacTaggart, Radostin D. Simitev"
    url: "https://arxiv.org/abs/1912.01076"
    license: "CC-BY-4.0"
    note: "Section 2.1: mass, momentum, induction and energy equations with Ohmic heating, index 5/3, resistivity as inverse Lundquist number."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A loop of glowing gas arches over the surface of the Sun, holds its shape for hours, then erupts. Neither the electron fluid nor the ion fluid alone gives a simple picture of it. On scales of thousands of kilometres and times of minutes the two move together, and what we see is *one* electrically conducting fluid, pushed about by a magnetic field that its own currents help to create. **Magnetohydrodynamics** (MHD) is the theory of that single fluid.

The coupling works both ways. Motion of the fluid across the magnetic field induces electric fields and currents, which change the magnetic field. The field in turn pushes on the currents and so on the fluid. MHD consists of the equations of fluid dynamics with one extra force, and the laws of electromagnetism with one term removed.

## The equations

The unknowns are the mass density $\rho$ ($\mathrm{kg/m^3}$), the flow velocity $\vec u$ ($\mathrm{m/s}$), the total pressure $p$ (Pa), the magnetic field $\vec B$ (T) and the current density $\vec J$ ($\mathrm{A/m^2}$). With $\frac{\dd}{\dd t} = \frac{\partial}{\partial t} + \vec u\cdot\nabla$ the rate of change following the fluid,

$$
\begin{aligned}
\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\vec u) &= 0 &&\text{(mass)}\\
\rho\,\frac{\dd\vec u}{\dd t} &= \vec J\times\vec B - \nabla p &&\text{(momentum)}\\
\frac{\dd}{\dd t}\left(\frac{p}{\rho^\gamma}\right) &= 0 &&\text{(adiabatic closure)}\\
\vec E + \vec u\times\vec B &= \eta\vec J &&\text{(Ohm)}\\
\nabla\times\vec B &= \mu_0\vec J &&\text{(Ampère)}\\
\frac{\partial\vec B}{\partial t} &= -\nabla\times\vec E,\qquad \nabla\cdot\vec B = 0 &&\text{(Faraday, no monopoles)}
\end{aligned}
$$

Here $\eta$ is the electrical resistivity ($\mathrm{\Omega\,m}$), $\mu_0$ the magnetic constant and $\gamma$ the adiabatic index, $5/3$ for a gas with three degrees of freedom. Setting $\eta=0$ gives **ideal MHD**. With $\eta\ne0$ the model is **resistive MHD**, and Joule heating $\eta J^2$ should be added to the energy balance: the closure becomes $\frac{\rho^\gamma}{\gamma-1}\frac{\dd}{\dd t}(p\rho^{-\gamma}) = \eta J^2$. Gravity, viscosity and heat conduction have been left out and can be added when needed.

## Derivation from two fluids

Start from the [fluid equations](fluid-description-of-plasmas.md) of singly charged ions ($m_i$, $+e$, $\vec u_i$) and electrons ($m_e$, $-e$, $\vec u_e$), with isotropic pressures.

**Quasi-neutrality.** On scales much larger than the [Debye length](../basic-concepts/debye-length.md), $n_i\approx n_e = n$. Define

$$
\rho = n(m_i+m_e),\qquad \vec u = \frac{m_i\vec u_i+m_e\vec u_e}{m_i+m_e},\qquad \vec J = en(\vec u_i-\vec u_e) .
$$

Since $m_e\ll m_i$, $\rho\approx nm_i$ and $\vec u\approx\vec u_i$.

**Mass.** Multiply each continuity equation by its mass and add. The result is the first MHD equation, exactly.

**Momentum.** Add the two momentum equations. The electric forces $\pm en\vec E$ cancel, the frictions $\pm\vec R$ cancel by Newton's third law, and the magnetic forces add up to $en(\vec u_i-\vec u_e)\times\vec B = \vec J\times\vec B$. On the left the inertia terms combine into $\rho\,\dd\vec u/\dd t$ and a remainder containing $(m_e/n e^2)\,\vec J\vec J$, which is negligible because of the small electron mass. With $p = p_i+p_e$ this is the second equation.

**Ohm's law.** Use the electron equation alone, neglecting the electron inertia:

$$
0 = -en(\vec E+\vec u_e\times\vec B) - \nabla p_e + \vec R_e .
$$

Friction with the ions is proportional to the relative velocity, so write $\vec R_e = \eta en\vec J$, which defines $\eta$. Insert $\vec u_e\approx\vec u-\vec J/(en)$ and divide by $en$:

$$
\vec E+\vec u\times\vec B = \eta\vec J + \frac{\vec J\times\vec B - \nabla p_e}{en} .
$$

This is the **generalized Ohm's law**. MHD drops the last fraction: its first term is the **Hall term**. The size of what is dropped is estimated below.

**Ampère's law.** From Faraday's law and $E\sim uB$, the displacement current $\frac{1}{c^2}\partial_t\vec E$ is of order $\frac{u}{L}\frac{uB}{c^2}$ for changes over a length $L$ and a time $L/u$. Compared with $|\nabla\times\vec B|\sim B/L$ it is smaller by $u^2/c^2$, and is dropped for non-relativistic motion.

## The two forces inside J × B

Eliminate the current with Ampère's law and use the vector identity $(\nabla\times\vec B)\times\vec B = (\vec B\cdot\nabla)\vec B - \nabla(B^2/2)$:

$$
\vec J\times\vec B = -\nabla\left(\frac{B^2}{2\mu_0}\right) + \frac{(\vec B\cdot\nabla)\vec B}{\mu_0} .
$$

The first term acts as a **magnetic pressure** $B^2/(2\mu_0)$: a region of strong field pushes outwards. The second acts as a **tension** along the field lines and tries to straighten bent ones, like stretched strings. The components of the two terms along $\vec B$ cancel, since $\vec J\times\vec B$ is perpendicular to $\vec B$. The ratio

$$
\beta = \frac{p}{B^2/(2\mu_0)}
$$

tells who is in charge: the field for $\beta\ll1$, the gas for $\beta\gg1$.

## The induction equation

Substitute $\vec E = -\vec u\times\vec B+\eta\vec J$ and $\vec J = \nabla\times\vec B/\mu_0$ into Faraday's law. For uniform $\eta$, use $\nabla\times(\nabla\times\vec B) = \nabla(\nabla\cdot\vec B)-\nabla^2\vec B = -\nabla^2\vec B$:

$$
\frac{\partial\vec B}{\partial t} = \nabla\times(\vec u\times\vec B) + \frac{\eta}{\mu_0}\nabla^2\vec B .
$$

The field is carried by the flow (first term) and diffuses through it (second). The electric field and the current have disappeared: given $\vec u$, this equation alone evolves $\vec B$. The ratio of the two terms is of order $(uB/L)/(\eta B/\mu_0L^2)$, which is the **magnetic Reynolds number**

$$
R_m = \frac{\mu_0uL}{\eta} .
$$

For $R_m\gg1$ the field moves with the fluid; for $R_m\ll1$ it slips through. With the characteristic speed $v_A = B/\sqrt{\mu_0\rho}$ in place of $u$, the same number is called the **Lundquist number** $S$.

## Worked examples

**A coronal loop.** Take hydrogen with $n = 10^{15}\unit{m^{-3}}$, $T = 10^6\unit{K}$, $B = 0.01\unit{T}$ and $L = 10^7\unit{m}$, typical orders of magnitude for the solar corona.

- The density is $\rho = 1.7\times10^{-12}\unit{kg/m^3}$, the pressure $p = 2nk_BT = 0.028\unit{Pa}$ and the magnetic pressure $B^2/2\mu_0 = 40\unit{Pa}$. So $\beta = 7\times10^{-4}$: the field shapes the gas.
- The characteristic speed is $v_A = 6.9\times10^6\unit{m/s}$, so the loop responds in $L/v_A = 1.4\unit{s}$.
- The resistivity due to Coulomb collisions is about $1.3\times10^{-6}\unit{\Omega\,m}$, so $S\approx7\times10^{13}$. Diffusion over the whole loop would take $\mu_0L^2/\eta\approx10^{14}\unit{s}$, some three million years.

![Size of each term of the generalized Ohm's law relative to the u × B term, against the length over which flow and field vary, for the coronal plasma of the example with flow at the characteristic speed. The Hall term (solid sloping line) falls below u × B at the ion skin depth, 7 m. Beyond that length electron inertia (dashed) and collisional resistivity (dotted) are smaller still. Ideal MHD becomes a better approximation the further one goes to the right into the shaded region, and a coronal loop lies far inside it](../../../figures/plasma-physics/magnetohydrodynamics/ohms-law-terms.svg)

**The neglected terms.** With $J\sim B/(\mu_0L)$ and $u\sim v_A$, the Hall term divided by $uB$ is $\frac{B}{\mu_0enLv_A} = d_i/L$, where $d_i = \sqrt{m_i/(\mu_0ne^2)}$ is the **ion skin depth**, here $7.2\unit{m}$. For the loop the ratio is $7\times10^{-7}$. In this plasma ideal MHD breaks down only where the field varies over a few metres, as in thin current sheets, and it is in such places that field lines can reconnect.

**Mercury in a laboratory.** A stirred vessel with $L = 0.1\unit{m}$, $u = 1\unit{m/s}$ and $\eta\approx9.6\times10^{-7}\unit{\Omega\,m}$ has $R_m = 0.13$. The equations are the same, but the field slips through the metal almost freely.

**Holding a fusion plasma.** In equilibrium with straight field lines, tension is absent and the momentum equation gives $p + B^2/2\mu_0 = \text{const}$ across the field. To confine $p = 2.8\times10^5\unit{Pa}$ (deuterium plasma with $n=10^{20}\unit{m^{-3}}$ and $T = 10^8\unit{K}$) the field must satisfy at least $B^2/2\mu_0 = p$, so $B = 0.83\unit{T}$. Tokamaks need several times more, because stability limits their $\beta$ to a few per cent in most cases.

## Checks

- **Dimensions.** $\vec J\times\vec B$ is $\mathrm{(A/m^2)\,T = N/m^3}$, like $\nabla p$. $B^2/\mu_0$ is $\mathrm{T^2/(T\,m/A)} = \mathrm{T\,A/m} = \mathrm{N/m^2}$, a pressure. $\eta/\mu_0$ is in $\mathrm{m^2/s}$, a diffusivity.
- **No field.** With $\vec B=0$ the first three equations are those of an ideal gas flow, with the *Euler equation* for the momentum.
- **Fluid at rest.** With $\vec u=0$ the induction equation is the heat equation for $\vec B$: the field decays in a time of order $\mu_0L^2/\eta$.
- **Consistency.** The divergence of Faraday's law gives $\partial_t(\nabla\cdot\vec B)=0$. If $\nabla\cdot\vec B=0$ holds at the start, it holds always.

## Common mistakes and limits

- **Setting $\vec E=0$ because the plasma conducts perfectly.** What vanishes in ideal MHD is the field in the frame *moving with the fluid*, $\vec E+\vec u\times\vec B$.
- **Thinking that the current drives the field.** In MHD the logic runs the other way: the flow determines how $\vec B$ evolves, and $\vec J$ follows from the shape of $\vec B$.
- **Neglecting $\vec J$ because $\vec u_i\approx\vec u_e$.** The difference is small: in the loop $J/(en)\approx5\unit{m/s}$ against $v_A\sim10^7\unit{m/s}$. But it carries the whole magnetic force.
- **Using MHD outside its range.** It requires lengths much greater than $\lambda_D$, $d_i$ and the ion Larmor radius, and times much longer than the ion gyration period. An isotropic pressure further assumes frequent collisions, which hot, thin plasmas often lack. MHD is then used as a guide, best for motions across the field.

## Connections

This page adds up the two fluids of the [fluid description of plasmas](fluid-description-of-plasmas.md) into one. *Frozen-in magnetic flux* studies the induction equation for $R_m\to\infty$, and *Alfven waves* are the vibrations produced by the tension, travelling at $v_A$. *Magnetic reconnection* and *dynamo theory* depend on the small diffusive term, *MHD instabilities* on the competition between $\nabla p$ and $\vec J\times\vec B$. The *solar wind* is an MHD flow on the scale of the Solar System.
