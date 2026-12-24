---
id: thermodynamics/irreversible-thermodynamics/onsager-relations
title: "Onsager reciprocal relations"
summary: "Symmetry of the phenomenological coefficients from microscopic reversibility."
prerequisites: [thermodynamics/irreversible-thermodynamics/fluxes-and-forces]
tags: [thermodynamics, non-equilibrium, symmetry]
aliases: [relazioni di reciprocità di Onsager, relazioni di Onsager]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Push water through a porous plug and a voltage appears across it. Apply a voltage to the same plug and water moves. Nothing in the second law links these two experiments. Yet measure one, and you can predict the other exactly. In 1931 Lars Onsager showed why: if fluxes and forces are properly paired, the influence of force $l$ on flux $k$ equals the influence of force $k$ on flux $l$. The deep reason is that the laws of motion of molecules look the same when a film of them is run backwards. A trace of this symmetry survives in processes that are anything but reversible. Onsager received the 1968 Nobel Prize in Chemistry for the discovery.

## Statement

Near equilibrium, fluxes depend linearly on thermodynamic forces, $J_k = \sum_lL_{kl}X_l$ ([fluxes and forces](fluxes-and-forces.md)). Let them be chosen so that the entropy production is $\sigma = \sum_kJ_kX_k$, and let the quantities that flow be unchanged by reversal of the motion, as energy, mass and charge are. Then, with no magnetic field and no rotation,

$$
L_{kl} = L_{lk} .
$$

With $n$ coupled processes there are $n^2$ coefficients. The relations leave $n(n+1)/2$ independent ones: three instead of four for two processes.

In a magnetic field $\vec B$, or in a frame rotating with angular velocity $\vec\Omega$, a backward film shows the correct motion only if $\vec B$ and $\vec\Omega$ are reversed too. The relations become

$$
L_{kl}(\vec B, \vec\Omega) = L_{lk}(-\vec B, -\vec\Omega) .
$$

Hendrik Casimir extended them in 1945 to variables that change sign under time reversal, such as velocities. A coefficient that links a quantity of one kind with one of the other kind then acquires a minus sign.

## Where it comes from

The proof reads the coefficients in the *spontaneous fluctuations* of a system in equilibrium. Let $\alpha_1, \alpha_2, \dots$ be the deviations of some macroscopic quantities, such as the energy or mass of a part of the system, from their equilibrium values.

**Step 1: forces.** The entropy $S$ is greatest at equilibrium, where all $\alpha_k = 0$. Define $J_k = \dd\alpha_k/\dd t$ and $X_k = \partial S/\partial\alpha_k$. Then $\dd S/\dd t = \sum_kX_kJ_k$, as required.

**Step 2: a correlation at one instant.** The probability of a fluctuation is proportional to $e^{S(\alpha)/k_\text{B}}$, with $k_\text{B}$ the Boltzmann constant: Boltzmann's $S = k_\text{B}\ln\Omega$ read backwards. Write averages over this distribution with an overbar. Since $X_l\,e^{S/k_\text{B}} = k_\text{B}\,\partial(e^{S/k_\text{B}})/\partial\alpha_l$, an integration by parts gives

$$
\overline{\alpha_kX_l} = k_\text{B}\,\frac{\int\alpha_k\,\frac{\partial}{\partial\alpha_l}e^{S/k_\text{B}}\,\dd\alpha}{\int e^{S/k_\text{B}}\,\dd\alpha} = -k_\text{B}\,\delta_{kl} ,
$$

where $\delta_{kl}$ is $1$ if $k = l$ and $0$ otherwise. The boundary terms vanish because large fluctuations are extremely improbable.

**Step 3: reversibility.** Watch $\alpha_k$ now and $\alpha_l$ a time $\tau$ later, and average the product. For each motion the reversed motion is equally probable, and it shows the same values in the opposite order. So

$$
\overline{\alpha_k(0)\,\alpha_l(\tau)} = \overline{\alpha_l(0)\,\alpha_k(\tau)} .
$$

**Step 4: the regression hypothesis.** Onsager assumed that a fluctuation decays, on average, by the same linear laws as a deviation prepared from outside. For $\tau$ short on the scale of the decay, but much longer than a molecular collision,

$$
\alpha_l(\tau) \approx \alpha_l(0) + \tau\sum_mL_{lm}X_m(0) \quad\text{on average.}
$$

**Step 5: combine.** Insert step 4 in both sides of step 3. The terms $\overline{\alpha_k(0)\alpha_l(0)}$ are equal and cancel. With step 2, the left side leaves $\tau\sum_mL_{lm}\,\overline{\alpha_kX_m} = -k_\text{B}\tau L_{lk}$, and the right side leaves $-k_\text{B}\tau L_{kl}$. Hence $L_{lk} = L_{kl}$.

The second law was not used to get the symmetry, and could not have given it: an antisymmetric part of $L$ contributes nothing to $\sigma$.

## Worked example: water and charge in a porous plug

Let a pressure difference $\Delta p$ and a voltage $\Delta V$ act across a plug soaked in very dilute salt water at uniform temperature. The volume flow $J_V$ (in $\mathrm{m^3/s}$) and the current $I$ (in $\mathrm{A}$) dissipate the power $J_V\Delta p + I\Delta V$, which is $T$ times the entropy production. So these are properly paired, and up to a common factor $T$

$$
J_V = L_{11}\Delta p + L_{12}\Delta V, \qquad I = L_{21}\Delta p + L_{22}\Delta V .
$$

**First experiment, electro-osmosis.** With $\Delta p = 0$, a current of $1.0\unit{mA}$ is seen to carry $2.5\unit{mm^3}$ of water per second. So

$$
\frac{L_{12}}{L_{22}} = \left(\frac{J_V}{I}\right)_{\Delta p = 0} = \frac{2.5\times10^{-9}}{1.0\times10^{-3}} = 2.5\times10^{-6}\unit{m^3/C} .
$$

**Second experiment, streaming potential.** Now push the water with $\Delta p = 1.0\times10^5\unit{Pa}$ and connect only a voltmeter, so that $I = 0$. The second equation gives $\Delta V = -(L_{21}/L_{22})\Delta p$. By reciprocity the ratio is the one already measured:

$$
\Delta V = -2.5\times10^{-6}\times1.0\times10^5 = -0.25\unit{V} .
$$

The prediction needs no knowledge of the pores, the salt or the chemistry of the walls.

**Dimensional check.** $\mathrm{m^3/C}\times\mathrm{Pa} = \mathrm{J/C} = \mathrm{V}$.

## A visible consequence: heat does not spiral

In a crystal, heat need not flow straight down the temperature gradient. Fourier's law becomes $q_i = -\sum_jk_{ij}\,\partial T/\partial x_j$, with a tensor of conductivities $k_{ij}$. Reciprocity says that $k_{ij} = k_{ji}$: a gradient along $y$ drives as much heat along $x$ as an equal gradient along $x$ drives along $y$.

Suppose instead that in a plate $k_{xx} = k_{yy} = k$ and $k_{yx} = -k_{xy} = a$. Around a hot point the isotherms would be circles. The heat flux would have a radial part proportional to $k$ and a sideways part proportional to $a$, so it would cross every circle at the same angle, whose tangent is $a/k$, and wind outwards in a spiral.

![Steady heat flow from a hot point in a crystal plate, seen from above. Left: with a symmetric conductivity tensor, three times larger along one direction, isotherms are ellipses and heat flows outwards in straight lines. Right: an antisymmetric part, here as large as the ordinary conductivity, would make heat wind outwards in spirals.](../../../figures/thermodynamics/irreversible-thermodynamics/heat-spiral-reciprocity.svg)

Some crystal symmetries would permit this, and the second law does not object. Experiments on crystals around 1900 looked for the effect and found none. Onsager's theory explained the absence. In a magnetic field, on the other hand, sideways heat flow *is* allowed, since $k_{xy}(\vec B) = k_{yx}(-\vec B)$ does not force $k_{xy}$ and $k_{yx}$ to be equal at the same field. It is observed, and called the *Righi–Leduc effect*.

## Common mistakes

- **Using badly paired fluxes and forces.** The symmetry holds for the pairs that appear in $\sigma$. The coefficients of $\vec q$ against $\vec E$ and of $\vec j$ against $-\nabla T$ are not equal: they differ by a factor $T$.
- **Forgetting the field.** At fixed $\vec B$ the matrix need not be symmetric. The Hall effect is a familiar example.
- **"The process is reversible."** The microscopic motion is. The heat and matter flows produce entropy as usual.
- **Applying the relations far from equilibrium.** The proof uses linear laws and equilibrium fluctuations. Beyond that regime there is no general symmetry of this form.

## Connections

The page builds on [fluxes and forces](fluxes-and-forces.md) and on the meaning of [entropy](../second-law/entropy.md) as a count of arrangements. In [thermoelectric effects](thermoelectric-effects.md) it proves Kelvin's relation between the Seebeck and Peltier coefficients, which he had proposed in 1854 on incomplete grounds. The symmetry is an essential assumption in [minimum entropy production](minimum-entropy-production.md). Step 4, which links fluctuations to response, grew into the *fluctuation–dissipation theorem*.
