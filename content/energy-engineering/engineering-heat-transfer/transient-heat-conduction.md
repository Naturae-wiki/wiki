---
id: energy-engineering/engineering-heat-transfer/transient-heat-conduction
title: "Transient heat conduction"
summary: "The Biot and Fourier numbers, lumped bodies that cool exponentially, and the semi-infinite solid."
prerequisites: [energy-engineering/engineering-heat-transfer/thermal-resistance-networks, differential-equations/partial-differential-equations/heat-equation]
tags: [heat-transfer, biot-number, fourier-number, transient-conduction]
aliases: [conduzione termica in regime variabile, numero di Biot, solido semi-infinito]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Biot number"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Biot_number
    license: CC-BY-SA-4.0
    note: "Compared: definition as a ratio of resistances, k of the solid against the Nusselt number, V/A as length, criterion Bi < 0.1, exponential solution and time constant."
  - title: "Lumped-element model"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lumped-element_model
    license: CC-BY-SA-4.0
    note: "Compared: lumped-capacitance equation, time constant C/(hA), analogy with a resistor and capacitor, diameter/6 for a sphere. The semi-infinite solid is not covered."
---

Take a hot steel ball and a hot potato out of an oven. The ball cools as a whole: at any moment its centre and its surface are at almost the same temperature. The potato has a warm skin and a very hot centre, because its interior conducts heat to the surface poorly compared with steel. Both are cases of **transient conduction**, in which temperatures change with time because the body stores or releases heat.

Two questions decide which method to use. Is the resistance to heat flow mainly inside the body or mainly at its surface? And has the change had time to reach the far side of the body? Two dimensionless numbers answer them.

## The Biot and Fourier numbers

A solid has thermal conductivity $k$ in $\mathrm{W/(m\,K)}$, density $\rho$ in $\mathrm{kg/m^3}$ and specific heat capacity $c$ in $\mathrm{J/(kg\,K)}$. Its surface exchanges heat with a fluid through a coefficient $h$ in $\mathrm{W/(m^2\,K)}$. Let $L$ be a length that measures how far heat travels inside, in metres.

In the language of [thermal resistance](thermal-resistance-networks.md), an area $A$ of the body has an internal resistance of about $L/(kA)$ and a surface film resistance $1/(hA)$. Their ratio is the **Biot number**:

$$
\mathrm{Bi} = \frac{L/(kA)}{1/(hA)} = \frac{hL}{k} .
$$

Here $k$ belongs to the *solid*. The Nusselt number of convection looks the same, but uses the conductivity of the fluid.

The [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) contains the diffusivity $D = k/(\rho c)$, in $\mathrm{m^2/s}$. Heat needs a time of order $L^2/D$ to diffuse across a distance $L$. The **Fourier number** is the elapsed time $t$ measured in that unit:

$$
\mathrm{Fo} = \frac{Dt}{L^2} .
$$

- If $\mathrm{Bi} \ll 1$, the film controls the process and the body is nearly uniform. It can be **lumped** into one temperature.
- If $\mathrm{Bi}$ is not small and $\mathrm{Fo} \ll 1$, the change is still confined near the surface. The body behaves as if it were infinitely deep.
- Otherwise the full heat equation must be solved in the body, by [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md) or numerically.

## Lumped bodies cool exponentially

Let a body of volume $V$ and surface $A$ have the uniform temperature $T(t)$, starting at $T_0$, in a fluid at constant $T_\infty$. In a time $\dd t$ its internal energy changes by $\rho cV\,\dd T$, and this equals minus the heat lost through the film:

$$
\rho cV\,\frac{\dd T}{\dd t} = -hA\,(T - T_\infty) .
$$

Let $\theta = T - T_\infty$ be the excess temperature. Since $T_\infty$ is constant, $\dd\theta/\dd t = \dd T/\dd t$. Separating the variables gives $\dd\theta/\theta = -\dd t/\tau$, and integrating from $0$ to $t$,

$$
\frac{T - T_\infty}{T_0 - T_\infty} = e^{-t/\tau}, \qquad \tau = \frac{\rho cV}{hA} .
$$

The time constant $\tau$ is a heat capacity $\rho cV$ times a resistance $1/(hA)$, like the product $RC$ of a [discharging capacitor](../../electromagnetism/circuits/rc-and-rl-circuits.md).

The natural length for a lumped body is $L_c = V/A$. With it, $\tau = \rho cL_c/h$, and the exponent is the product of the two numbers:

$$
\frac{t}{\tau} = \frac{ht}{\rho cL_c} = \frac{hL_c}{k}\cdot\frac{k\,t}{\rho cL_c^2} = \mathrm{Bi}\,\mathrm{Fo} .
$$

**When is it accurate?** The usual criterion is $\mathrm{Bi} < 0.1$ with $L_c = V/A$. The left panel of the figure shows why. For a plate cooled on both faces $L_c$ is the half-thickness. After an initial period the temperature excess has a fixed cosine shape that only shrinks in time. At $\mathrm{Bi} = 0.1$ the surface excess is still $95\%$ of the central one. At $\mathrm{Bi} = 1$ it is $65\%$, and at $\mathrm{Bi} = 10$ it is $14\%$.

![Left: late-time temperature excess across a plate cooled on both faces, divided by its value at the centre, for three Biot numbers based on the half-thickness L. Right: soil initially at 15 °C whose surface is held at -10 °C, after 5, 20 and 60 days; the dotted line marks 0 °C.](../../../figures/energy-engineering/engineering-heat-transfer/biot-profiles-and-semi-infinite-solid.svg)

## Worked example: a steel ball in air

A steel ball of diameter $20\unit{mm}$ leaves a furnace at $300^\circ\mathrm{C}$ and cools in moving air at $25^\circ\mathrm{C}$. Take $h = 60\unit{W/(m^2\,K)}$, $k = 45\unit{W/(m\,K)}$, $\rho = 7850\unit{kg/m^3}$ and $c = 470\unit{J/(kg\,K)}$. When does it reach $60^\circ\mathrm{C}$?

1. **Length.** For a sphere of diameter $d$, $V/A = (\pi d^3/6)/(\pi d^2) = d/6 = 3.33\unit{mm}$.
2. **Biot number.** $\mathrm{Bi} = 60\times0.00333/45 = 0.0044$, far below $0.1$, so the ball can be lumped.
3. **Time constant.** $\tau = 7850\times470\times0.00333/60 = 205\unit{s}$.
4. **Time.** $t = \tau\ln\dfrac{300-25}{60-25} = 205\times2.061 = 423\unit{s}$, about $7$ minutes.

The late-time solution of the heat equation in the sphere gives $424\unit{s}$ for the centre and $423\unit{s}$ for the surface, so lumping costs less than half a percent here. A nylon ball of the same size, with $k = 0.25\unit{W/(m\,K)}$, has $\mathrm{Bi} = 0.8$ at the same $h$, and one temperature would no longer describe it.

## The semi-infinite solid

Now consider a thick body, such as the ground, at uniform temperature $T_i$. At $t = 0$ its surface $x = 0$ is brought to $T_s$ and held there. The body occupies $x > 0$. As long as the change has not reached the far side, no length appears in the problem except $\sqrt{Dt}$. So we look for a solution that depends on one combined variable:

$$
\frac{T - T_s}{T_i - T_s} = f(\eta), \qquad \eta = \frac{x}{2\sqrt{Dt}} .
$$

Since $\partial\eta/\partial t = -\eta/(2t)$ and $\partial\eta/\partial x = 1/(2\sqrt{Dt})$, the heat equation $\partial T/\partial t = D\,\partial^2T/\partial x^2$ becomes

$$
-\frac{\eta}{2t}\,f' = D\cdot\frac{1}{4Dt}\,f''
\quad\Longrightarrow\quad
f'' = -2\eta f' .
$$

This is a first-order equation for $f'$, with solution $f' = Ce^{-\eta^2}$. The surface condition is $f(0) = 0$. Deep inside, and at $t = 0$, $f(\infty) = 1$. Because $\int_0^\infty e^{-s^2}\,\dd s = \sqrt\pi/2$, we need $C = 2/\sqrt\pi$, and

$$
\frac{T - T_s}{T_i - T_s} = \operatorname{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right), \qquad
\operatorname{erf}(\eta) = \frac{2}{\sqrt\pi}\int_0^\eta e^{-s^2}\,\dd s .
$$

The heat flux entering at the surface follows from Fourier's law, using $f'(0) = 2/\sqrt\pi$:

$$
q_s = -k\left.\frac{\partial T}{\partial x}\right|_{x=0} = \frac{k\,(T_s - T_i)}{\sqrt{\pi Dt}} .
$$

It falls as $1/\sqrt t$. The infinite value at $t = 0$ comes from the idealised jump in surface temperature: a real film limits the flux to $h$ times the temperature difference.

**Frost in the ground.** Soil with $D = 0.5\times10^{-6}\unit{m^2/s}$ is at $15^\circ\mathrm{C}$ when its surface drops to $-10^\circ\mathrm{C}$ for $60$ days. How deep does $0^\circ\mathrm{C}$ reach? The ratio is $(0+10)/(15+10) = 0.4$, and $\operatorname{erf}(\eta) = 0.4$ gives $\eta = 0.371$. With $\sqrt{Dt} = 1.61\unit{m}$, the depth is $x = 2\times0.371\times1.61 = 1.19\unit{m}$. This ignores the latent heat released by freezing water, which slows the frost, so in wet soil the estimate is too deep.

## Checks, limits and common mistakes

**Dimensions.** $\rho cL_c/h$ has units $\mathrm{(J\,m^{-2}\,K^{-1})/(W\,m^{-2}\,K^{-1}) = s}$. **Limiting cases.** At $t \to 0$ the lumped solution gives $T_0$, and at $t \to \infty$ it gives $T_\infty$. In the semi-infinite solid, doubling the depth requires four times the time: $0^\circ\mathrm{C}$ would reach $2.39\unit{m}$ after $240$ days, not $120$.

- **Using the conductivity of the fluid in $\mathrm{Bi}$.** That gives a Nusselt number, which says nothing about how uniform the body is.
- **Lumping because the body is small or metallic.** Size, $k$ and $h$ act together. Quenching in water raises $h$ greatly, and the same part may no longer be uniform.
- **Mixing lengths.** Charts for plates, cylinders and spheres often use the half-thickness or the radius, while the lumped criterion uses $V/A$. For a sphere they differ by a factor of three.
- **Using the error function for too long.** At $x = 3.64\sqrt{Dt}$ the change is $1\%$ of the surface step. A plate heated on one face can be treated as semi-infinite while its thickness exceeds this.
- **Treating $h$ as constant.** Radiation and natural convection make $h$ vary with temperature, and the decay is then not exactly exponential.

The value of $h$ usually comes from [forced convection correlations](forced-convection-correlations.md) or, at high temperature, partly from [radiation between surfaces](radiation-between-surfaces.md). The same error-function solution describes [diffusion of atoms in solids](../../materials-engineering/microstructure-and-metals/solid-state-diffusion.md), with concentration in place of temperature.
