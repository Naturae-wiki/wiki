---
id: plasma-physics/magnetohydrodynamics/frozen-in-flux
title: Frozen-in magnetic flux
summary: "In ideal MHD, magnetic field lines are carried with the fluid flow."
prerequisites: [plasma-physics/magnetohydrodynamics/mhd-equations]
tags: [plasma-physics, plasma, magnetohydrodynamics, magnetic-flux, field-lines, induction-equation]
aliases: [teorema di Alfvén, congelamento del flusso magnetico, campo congelato]
references:
  - title: "Statistical Flux Freezing with Magnetic Path-lines in Turbulence"
    author: "Amir Jafari"
    url: "https://arxiv.org/abs/2603.22526"
    license: "CC-BY-4.0"
    note: "Section I and Appendix B: statement of the ideal theorem, need for smooth fields, resistive induction equation and its expanded form."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Put a drop of ink into slowly moving glycerine and it is drawn out, bent and folded with the liquid, but it never leaves the liquid it started in. In a perfectly conducting fluid the magnetic field behaves in much the same way. If two parcels of fluid lie on the same field line now, they will lie on the same field line later, however the flow has bent, stretched or squeezed the space between them. We say that the field is **frozen** into the fluid. The result is often called **Alfvén's theorem**, after Hannes Alfvén, who recognised it in the early 1940s.

The physical reason is electromagnetic induction. A closed loop of a perfect conductor cannot tolerate a changing flux through it: the slightest change would induce an electromotive force, and with zero resistance an unlimited current. The current that actually flows is just enough to keep the flux constant. In a conducting fluid every closed curve moving with the fluid is such a loop.

## Two statements of the theorem

Let $\vec u$ be the flow velocity ($\mathrm{m/s}$), $\vec B$ the magnetic field (T), $\vec E$ the electric field ($\mathrm{V/m}$) and $\rho$ the mass density ($\mathrm{kg/m^3}$). Assume Ohm's law of ideal MHD, $\vec E+\vec u\times\vec B=0$, and smooth $\vec u$ and $\vec B$.

1. **Flux.** If $C(t)$ is a closed curve that moves with the fluid and $S(t)$ any surface bounded by it, the flux
$$
\Phi=\int_{S(t)}\vec B\cdot\dd\vec A
$$
(in webers, $\mathrm{T\,m^2}$) is constant in time.
2. **Field lines.** Fluid elements that lie on one field line at one time lie on one field line at all times.

The first statement gives numbers, the second gives pictures. The second follows from the first, but it also has a direct proof, given below, which shows how the *strength* of the field changes.

## Proof for the flux

In a short time $\dd t$ the flux through the moving loop changes for two reasons.

- The field itself changes, which contributes $\dd t\int_S\frac{\partial\vec B}{\partial t}\cdot\dd\vec A$.
- The loop moves. An element $\dd\vec\ell$ of $C$ sweeps out the small area $\vec u\,\dd t\times\dd\vec\ell$. Since $\nabla\cdot\vec B=0$, the total flux out of the closed surface formed by the old surface, the new one and the swept strip is zero, so the flux gained is the flux through the strip:
$$
\dd t\oint_C\vec B\cdot(\vec u\times\dd\vec\ell)=-\dd t\oint_C(\vec u\times\vec B)\cdot\dd\vec\ell .
$$

The last step uses the cyclic property $\vec B\cdot(\vec u\times\dd\vec\ell)=(\vec B\times\vec u)\cdot\dd\vec\ell$. For the first contribution use Faraday's law, $\partial_t\vec B=-\nabla\times\vec E$, and Stokes' theorem. Adding the two,

$$
\frac{\dd\Phi}{\dd t}=-\oint_C\left(\vec E+\vec u\times\vec B\right)\cdot\dd\vec\ell .
$$

This is exact, for any fluid. The integrand is the electric field felt by the moving fluid. In [ideal MHD](mhd-equations.md) it vanishes, so $\Phi$ is constant. With a resistivity $\eta$ it equals $\eta\vec J$, with $\vec J$ the current density, and

$$
\frac{\dd\Phi}{\dd t}=-\oint_C\eta\vec J\cdot\dd\vec\ell :
$$

flux leaks through the loop at a rate set by the current along it.

## Proof for the field lines

Start from the ideal induction equation, $\partial_t\vec B=\nabla\times(\vec u\times\vec B)$, and expand the curl with $\nabla\cdot\vec B=0$:

$$
\frac{\partial\vec B}{\partial t}=(\vec B\cdot\nabla)\vec u-(\vec u\cdot\nabla)\vec B-\vec B\,(\nabla\cdot\vec u) .
$$

Move $(\vec u\cdot\nabla)\vec B$ to the left to form the derivative following the fluid, $\frac{\dd}{\dd t}=\frac{\partial}{\partial t}+\vec u\cdot\nabla$. Conservation of mass gives $\nabla\cdot\vec u=-\frac1\rho\frac{\dd\rho}{\dd t}$. Then

$$
\frac{\dd\vec B}{\dd t}-\frac{\vec B}{\rho}\frac{\dd\rho}{\dd t}=(\vec B\cdot\nabla)\vec u ,
$$

and dividing by $\rho$, the left side is the derivative of a quotient:

$$
\frac{\dd}{\dd t}\left(\frac{\vec B}{\rho}\right)=\left(\frac{\vec B}{\rho}\cdot\nabla\right)\vec u .
$$

Compare this with the short vector $\delta\vec\ell$ joining two neighbouring fluid elements. Its ends move with slightly different velocities, so $\frac{\dd}{\dd t}\delta\vec\ell=(\delta\vec\ell\cdot\nabla)\vec u$. That is the same linear equation. If $\delta\vec\ell=\epsilon\,\vec B/\rho$ at the start, with $\epsilon$ a constant, the two sides have the same initial value and the same law of evolution, so they stay equal. Hence two neighbouring elements on a field line stay on a field line, and chaining neighbours together gives statement 2. As a bonus,

$$
\frac{B}{\rho}\propto\delta\ell :
$$

**the field strength per unit density grows in proportion to the stretching of the fluid along the line.** Some special cases:

| Motion | Change of the field |
|---|---|
| Stretching along $\vec B$ at constant density | $B\propto\delta\ell$ |
| Compression across $\vec B$ only | $B\propto\rho$ |
| Compression along $\vec B$ only | $B$ unchanged |
| Equal compression in all directions | $B\propto\rho^{2/3}$ |

The last line follows from $\delta\ell\propto\rho^{-1/3}$.

## Worked example: a shear flow, exactly

A uniform field $B_0$ points along $y$, across an incompressible flow $u_x=U\sin ky$ that is kept steady by external forces. The $y$ component of the field does not change, and the $x$ component obeys

$$
\frac{\partial B_x}{\partial t}=B_0\frac{\dd u_x}{\dd y}+\eta_m\frac{\partial^2B_x}{\partial y^2},\qquad\eta_m=\frac{\eta}{\mu_0},
$$

where $\eta_m$ is the magnetic diffusivity ($\mathrm{m^2/s}$). Try $B_x=B_0A(t)\cos ky$. Then $\dot A=kU-\eta_mk^2A$, and with $A(0)=0$

$$
A=R_m\left(1-e^{-Ukt/R_m}\right),\qquad R_m=\frac{U}{k\eta_m} .
$$

Here $R_m$ is the magnetic Reynolds number, with $1/k$ as the length scale. A field line has slope $\dd x/\dd y=B_x/B_0$, so it is the curve $x=x_0+(A/k)\sin ky$.

**Ideal case.** As $R_m\to\infty$, $A\to Ukt$, and the line is displaced by exactly $Ut\sin ky$: the displacement of the fluid itself. The dots in the figure stay on the line.

**Resistive case.** While $Ukt\ll R_m$ the solution is still $A\approx Ukt$. Later the line lags behind the fluid, and the field saturates at $R_mB_0$. At $Ukt=6$ and $R_m=5$, $A=3.49$ instead of $6$.

![Left: a field line, straight at the start (dotted), after a shear flow has acted for a time 6/(Uk). In ideal MHD (solid) it is carried along exactly with the fluid elements that started on it (dots); with magnetic Reynolds number 5 (dashed) it lags behind them. Right: the field component created along the flow grows without limit in the ideal case and saturates near the magnetic Reynolds number times the initial field when there is resistivity. The dotted vertical line marks the time of the left panel](../../../figures/plasma-physics/magnetohydrodynamics/field-lines-in-shear-flow.svg)

**Numbers.** For the coronal plasma of the previous page, $\eta_m\approx1.0\unit{m^2/s}$. With $U=1\unit{km/s}$ and a wavelength $2\pi/k=10^7\unit{m}$, $R_m\approx1.5\times10^9$. In mercury ($\eta_m=0.76\unit{m^2/s}$) with $U=1\unit{m/s}$ and a wavelength of $0.1\unit{m}$, $R_m=0.02$: the field hardly bends at all.

## Worked example: squeezing flux

**An imploding liner.** A copper tube of inner radius $50\unit{mm}$ holds a field of $5\unit{T}$ along its axis. It is imploded to a radius of $10\unit{mm}$ in $10\unit{\mu s}$. The inner wall is a loop that moves with the conductor, so $B\pi R^2$ is conserved and

$$
B=5\unit{T}\times\left(\frac{50}{10}\right)^2=125\unit{T} .
$$

*Is the assumption good?* In a time $t$ the field diffuses a distance of order $\sqrt{\eta_mt}$. With the cold resistivity $1.7\times10^{-8}\unit{\Omega\,m}$ this is $0.37\unit{mm}$, small compared with $10\unit{mm}$. Heating raises the resistivity, so real devices lose more. *Where does the energy come from?* Per metre of tube, the field energy $\frac{B^2}{2\mu_0}\pi R^2$ rises from $78\unit{kJ}$ to $1.95\unit{MJ}$. The liner supplies it by working against the magnetic pressure.

**A collapsing star.** If a conducting sphere shrinks uniformly from $7\times10^8\unit{m}$ to $10^4\unit{m}$, $B$ grows by the square of the ratio, $4.9\times10^9$, and $0.01\unit{T}$ becomes $4.9\times10^7\unit{T}$. This crude estimate shows how compact objects may acquire huge fields. It ignores the mass lost in a real collapse and any field generated during it.

## Checks

- **Dimensions.** $\oint\vec E\cdot\dd\vec\ell$ is in volts, and $1\unit{V}=1\unit{Wb/s}$, the unit of $\dd\Phi/\dd t$. $U/(k\eta_m)$ is $\mathrm{(m/s)\,m/(m^2/s)}$, a pure number.
- **Rigid motion.** If $\vec u$ is a uniform translation, $(\vec B\cdot\nabla)\vec u=0$ and $\rho$ is constant, so each element keeps its field.
- **Motion along the field.** If $\vec u\parallel\vec B$, then $\vec u\times\vec B=0$ and $\partial_t\vec B=0$: plasma can stream freely along field lines without disturbing them.

## Common mistakes and limits

- **Thinking the plasma always drags the field.** The theorem says only that they move *together*. If $\beta=2\mu_0p/B^2$ is small and the flow is slow, the field resists bending and guides the plasma; if the fluid is dense or fast, it carries the field.
- **Treating field lines as material objects.** Only $\vec B$ at each point is measurable. Saying that a line "moves" is a consistent way of labelling lines, made possible by the theorem. Where $\vec E$ has a component along $\vec B$, the labelling can fail.
- **Forgetting that small scales break the theorem.** $R_m$ is defined with the length over which the field varies. A flow that folds the field creates ever thinner layers, until diffusion acts there even if $R_m$ is enormous for the whole system.
- **Assuming the ions carry the field at every scale.** Below the ion skin depth the Hall term matters. The field is then frozen into the *electron* flow, provided that resistivity and electron inertia are negligible and the electron pressure depends only on the density.

## Connections

The theorem is the integral form of the induction equation in the [MHD equations](mhd-equations.md), for $R_m\to\infty$. The equation for $\vec B/\rho$ has the same form as the one for vorticity in an ideal fluid, where *Kelvin's circulation theorem* plays the role of flux conservation. Two later pages start here. *Magnetic reconnection* studies the thin layers where the theorem fails and field lines change partners. *Dynamo theory* uses the stretching of field lines to amplify a field against its own decay. A field line under tension that is loaded with frozen-in plasma also vibrates like a string, which gives the *Alfven waves*.
