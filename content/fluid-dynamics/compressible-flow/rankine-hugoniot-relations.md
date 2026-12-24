---
id: fluid-dynamics/compressible-flow/rankine-hugoniot-relations
title: Rankine-Hugoniot relations
summary: "Conservation laws across a shock that connect the states of the fluid on its two sides."
prerequisites: [fluid-dynamics/compressible-flow/shock-waves]
tags: [fluid-dynamics, shock-waves, compressible-flow, conservation-laws, mach-number]
aliases: [relazioni di Rankine-Hugoniot, equazioni di Rankine-Hugoniot]
references:
  - title: "Rankine–Hugoniot conditions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rankine%E2%80%93Hugoniot_conditions"
    license: "CC-BY-SA-4.0"
    note: "Balances of mass, momentum and energy, Hugoniot equation by eliminating velocities, negative slope of the Rayleigh line, density ratio at most 6 for a diatomic gas."
  - title: "Normal shock tables"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Normal_shock_tables"
    license: "CC-BY-SA-4.0"
    note: "Row for Mach 2 at gamma 1.4: M2 0.577, pressure ratio 4.5, density 2.667, temperature 1.6875, stagnation pressure 0.721."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The inside of a shock is a place of violent friction and conduction, only a few molecular paths thick. It would seem hopeless to say what comes out without following all that happens there. But a shock can neither store nor create anything. Whatever mass, momentum and energy enter on one side must leave on the other. These three statements are the Rankine-Hugoniot relations. Given the gas in front and the speed of the shock, they fix the gas behind it completely.

## The idea in words

Treat the shock like a customs post on a road with steady traffic. We need not know what happens in the building. We count what goes in and what comes out, and in a steady state the two must agree. For this the post must stand still, so we choose the frame that moves with the shock. In it the gas arrives fast from one side, and leaves on the other side slower, denser, hotter and at higher pressure.

## The three balances

We use the frame in which the front is at rest and take $x$ perpendicular to it. Index 1 marks the gas ahead of the shock (upstream) and index 2 the gas behind it (downstream). In each region $\rho$ is the density, $p$ the pressure, $e$ the internal energy per unit mass in $\mathrm{J/kg}$, and $v > 0$ the velocity through the front. If the shock advances at speed $W$ into gas at rest, and the gas behind it follows at $V$, then $v_1 = W$ and $v_2 = W - V$. We assume that

- the front is plane and perpendicular to the flow (a *normal* shock), and steady in its own frame; for a curved or changing front, the relations still hold locally if its thickness is much smaller than the scales on which it curves and changes;
- on both sides, just outside the front, the gas is in local thermal equilibrium and its gradients are so small that friction and heat conduction are negligible;
- no energy is lost by radiation or added by chemical reactions.

Draw a thin box of unit area with one face in each region. In unit time a length $v_1$ of gas enters and a length $v_2$ leaves. The content of the box does not change.

**Mass.** What enters leaves:

$$
\rho_1v_1 = \rho_2v_2 \equiv J .
$$

**Momentum.** The flow carries out $Jv_2$ and brings in $Jv_1$ per unit time. The difference is the net force, $p_1 - p_2$. Hence

$$
p_1 + \rho_1v_1^2 = p_2 + \rho_2v_2^2 .
$$

**Energy.** The gas brings $J(e_1 + \tfrac12v_1^2)$, and the pressure behind it does the work $p_1v_1$. The same expressions with index 2 apply at the exit:

$$
J\left(e_1 + \tfrac12v_1^2\right) + p_1v_1 = J\left(e_2 + \tfrac12v_2^2\right) + p_2v_2 .
$$

Divide by $J$, and use $v_1/J = 1/\rho_1$ and the same for 2. With the enthalpy per unit mass $h = e + p/\rho$,

$$
h_1 + \tfrac12v_1^2 = h_2 + \tfrac12v_2^2 .
$$

These are the **Rankine-Hugoniot relations**. They hold for any fluid. To use them we also need its equation of state, $h(p, \rho)$.

## Eliminating the velocities

From mass and momentum, $p_2 - p_1 = J(v_1 - v_2)$ with $v_1 - v_2 = J(1/\rho_1 - 1/\rho_2)$. So

$$
J^2 = \frac{p_2 - p_1}{1/\rho_1 - 1/\rho_2} .
$$

In a diagram of $p$ against the specific volume $1/\rho$, this is minus the slope of the straight line that joins the two states, the **Rayleigh line**. The faster the shock, the steeper the line.

Also $v_1 + v_2 = J(1/\rho_1 + 1/\rho_2)$. Multiplying this by $v_1 - v_2 = (p_2 - p_1)/J$ gives

$$
v_1^2 - v_2^2 = (p_2 - p_1)\left(\frac1{\rho_1} + \frac1{\rho_2}\right).
$$

Insert this in the balance of energy:

$$
h_2 - h_1 = \tfrac12(p_2 - p_1)\left(\frac1{\rho_1} + \frac1{\rho_2}\right)
\quad\Leftrightarrow\quad
e_2 - e_1 = \tfrac12(p_1 + p_2)\left(\frac1{\rho_1} - \frac1{\rho_2}\right).
$$

(The second form follows by subtracting $p_2/\rho_2 - p_1/\rho_1$ from the first.) This is the **Hugoniot equation**. It contains no velocity. It describes a curve, the set of all states that can be reached from state 1 by a single shock. The second form has a simple reading: the internal energy gained equals the work that a constant pressure, the *mean* of $p_1$ and $p_2$, would do in the same compression. A slow adiabatic compression to the same density follows the changing pressure instead, and needs less work.

## The ideal gas

For an ideal gas with constant ratio $\gamma$ of the heat capacities, $h = \dfrac{\gamma}{\gamma - 1}\dfrac p\rho = \dfrac{c^2}{\gamma - 1}$, where $c^2 = \gamma p/\rho$ is the square of the speed of sound.

**Prandtl's relation.** Let $c_*$ be the speed at which the gas would move if it were brought, without loss, to exactly the local speed of sound. The conserved energy is then $c_*^2/(\gamma - 1) + \tfrac12c_*^2$, so on both sides

$$
\frac{c^2}{\gamma - 1} + \frac{v^2}{2} = \frac{\gamma + 1}{2(\gamma - 1)}\,c_*^2
\quad\Rightarrow\quad
c^2 = \frac{\gamma + 1}{2}\,c_*^2 - \frac{\gamma - 1}{2}\,v^2 .
$$

The momentum balance divided by $J$ says that $v + p/(\rho v) = v + c^2/(\gamma v)$ is the same on both sides. Inserting $c^2$, this quantity is $\dfrac{\gamma + 1}{2\gamma}\left(v + \dfrac{c_*^2}{v}\right)$. Therefore

$$
v_1 + \frac{c_*^2}{v_1} = v_2 + \frac{c_*^2}{v_2}
\quad\Rightarrow\quad
(v_1 - v_2)\left(1 - \frac{c_*^2}{v_1v_2}\right) = 0 .
$$

Either nothing happens, or $v_1v_2 = c_*^2$. One velocity is above $c_*$ and the other below: **one side is supersonic and the other subsonic**.

**The jumps.** Let $M_1 = v_1/c_1$ be the Mach number ahead. The expression for $c^2$ gives $c_*^2 = [2c_1^2 + (\gamma - 1)v_1^2]/(\gamma + 1)$. Since $\rho_2/\rho_1 = v_1/v_2 = v_1^2/c_*^2$,

$$
\frac{\rho_2}{\rho_1} = \frac{v_1}{v_2} = \frac{(\gamma + 1)M_1^2}{(\gamma - 1)M_1^2 + 2} .
$$

From momentum, $p_2/p_1 = 1 + (\rho_1v_1^2/p_1)(1 - v_2/v_1)$. Here $\rho_1v_1^2/p_1 = \gamma M_1^2$ and $1 - v_2/v_1 = 2(M_1^2 - 1)/[(\gamma + 1)M_1^2]$, so

$$
\frac{p_2}{p_1} = 1 + \frac{2\gamma}{\gamma + 1}\left(M_1^2 - 1\right).
$$

The temperature follows from $T \propto p/\rho$, as $T_2/T_1 = (p_2/p_1)(\rho_1/\rho_2)$. Finally $M_2^2 = \rho_2v_2^2/(\gamma p_2)$, and

$$
M_2^2 = \frac{(\gamma - 1)M_1^2 + 2}{2\gamma M_1^2 - (\gamma - 1)} .
$$

![Ideal gas with a ratio of heat capacities of 1.4. Left: states that a shock can reach from state 1 (Hugoniot curve), compared with a slow adiabatic compression (isentrope). The Rayleigh line drawn is that of a shock at Mach 2, which leads to state 2. The vertical dotted line is the limit of compression. Right: jumps against the Mach number ahead. Pressure and temperature grow without limit, density does not](../../../figures/fluid-dynamics/compressible-flow/hugoniot-curve-and-jumps.svg)

## Which way round?

The algebra is symmetric under exchange of 1 and 2. A jump from subsonic, dense gas to supersonic, rarefied gas would also balance the books. The second law decides. With $R_\text{s}$ the gas constant per unit mass, the change of entropy per unit mass is

$$
s_2 - s_1 = \frac{R_\text{s}}{\gamma - 1}\,\ln\left[\frac{p_2}{p_1}\left(\frac{\rho_1}{\rho_2}\right)^\gamma\right].
$$

Expanding for $M_1$ close to 1 gives

$$
s_2 - s_1 \approx \frac{2\gamma R_\text{s}}{3(\gamma + 1)^2}\left(M_1^2 - 1\right)^3 ,
$$

which is positive only for $M_1 > 1$. The exact expression has the same sign for every $M_1$. The gas must therefore enter supersonic and leave subsonic: only compression shocks exist in such a gas. Near state 1 the Hugoniot curve and the isentrope touch so closely that they differ only from the third order on, as the figure shows.

## Worked examples

**A shock at Mach 2 in air.** Ahead, $T_1 = 293\unit{K}$, $p_1 = 101.3\unit{kPa}$ and $\rho_1 = 1.205\unit{kg/m^3}$, so $c_1 = 343\unit{m/s}$ and $v_1 = 686\unit{m/s}$. With $\gamma = 1.4$:

- $\rho_2/\rho_1 = 2.4\times4/(0.4\times4 + 2) = 2.67$, so $\rho_2 = 3.21\unit{kg/m^3}$ and $v_2 = 257\unit{m/s}$;
- $p_2/p_1 = 1 + (2.8/2.4)\times3 = 4.5$, so $p_2 = 456\unit{kPa}$;
- $T_2/T_1 = 4.5/2.667 = 1.69$, so $T_2 = 494\unit{K}$; $M_2 = \sqrt{3.6/10.8} = 0.58$.

*Control.* The momentum balance: $J(v_1 - v_2) = 827\times429\unit{Pa} = 355\unit{kPa}$, equal to $p_2 - p_1$. For an observer at rest in the gas ahead, the shock passes at $686\unit{m/s}$ and is followed by a wind of $v_1 - v_2 = 429\unit{m/s}$.

**The speed of a blast from its pressure.** A gauge records a sudden rise of $50\unit{kPa}$ in the same air. Then $p_2/p_1 = 1.49$, and $M_1^2 = 1 + 0.493\times2.4/2.8$ gives $M_1 = 1.19$. The front moves at $409\unit{m/s}$, the wind behind it at $101\unit{m/s}$, and the air is heated to $329\unit{K}$. One pressure reading has given everything.

## Limiting cases and checks

- **Weak shock.** For $M_1 \to 1$ all ratios tend to 1, and the shock becomes a sound wave.
- **Strong shock.** For $M_1 \to \infty$,

$$
\frac{\rho_2}{\rho_1} \to \frac{\gamma + 1}{\gamma - 1},\qquad p_2 \to \frac{2}{\gamma + 1}\,\rho_1v_1^2,\qquad M_2^2 \to \frac{\gamma - 1}{2\gamma} .
$$

The density ratio is $6$ for $\gamma = 1.4$ and $4$ for a monatomic gas, $\gamma = \tfrac53$. In the second case, with mean mass $m$ per particle and Boltzmann's constant $k_\text{B}$, $k_\text{B}T_2 = mp_2/\rho_2 = \tfrac3{16}mv_1^2$. A shock of $1000\unit{km/s}$ in gas that is already ionized, with $m = 0.6$ atomic mass units, and with magnetic forces neglected and ions and electrons at one temperature, heats it to $1.4\times10^7\unit{K}$.
- **Dimensions.** $\rho v^2$ is in pascals, and $v^2$ in $\mathrm{m^2/s^2 = J/kg}$, like $h$.

## Oblique shocks

If the front is inclined to the stream, there is also a velocity $v_\text{t}$ along it. The pressure has no component in that direction, so $Jv_{\text{t}1} = Jv_{\text{t}2}$, and $v_\text{t}$ does not change. Its kinetic energy cancels in the energy balance. All the formulas remain valid, provided that $v$ and $M_1$ are computed with the component *perpendicular* to the front. Since only this component is reduced, the stream is bent towards the front, and it may still be supersonic behind it.

## Common mistakes and limits

- **Using velocities relative to the ground.** The relations in this form hold only in the frame of the front.
- **Using $p \propto \rho^\gamma$ between the two sides.** At Mach 2 it would give a density ratio of $2.93$ instead of $2.67$.
- **Taking the Hugoniot curve for a path.** The gas does not pass through its points. It is the list of possible *final* states.
- **Forgetting that the total enthalpy is conserved but the pressure of the gas brought to rest is not.** Behind a shock at Mach 2 the pressure obtained by bringing the gas to rest without loss is only $72$ per cent of its value ahead.
- **Applying constant $\gamma$ to very hot gas.** Dissociation, ionization and radiation change the energy balance or the equation of state. If the gas cools by radiation, the compression can be much greater than $4$ or $6$.

## Connections

The page completes [shock waves](shock-waves.md), where the speed of the front was found for a gas pushed by a piston; the two sets of formulas agree. Used across normal and oblique fronts, these relations are the main tool of *supersonic flow*. With an added release of chemical energy they describe detonations, and with a magnetic field the shocks of space plasmas.
