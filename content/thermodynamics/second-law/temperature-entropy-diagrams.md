---
id: thermodynamics/second-law/temperature-entropy-diagrams
title: "Temperature-entropy diagrams"
summary: "T-S diagrams, heat as area, and the Carnot cycle as a rectangle."
prerequisites: [thermodynamics/second-law/entropy, thermodynamics/second-law/carnot-cycle]
tags: [thermodynamics, entropy, diagrams]
aliases: [diagrammi temperatura-entropia, diagramma T-S]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
On a pressure–volume diagram the work of a gas can be seen: it is the area under the curve. The heat cannot. Is there a diagram on which *heat* is an area? There is, and it follows from the definition of [entropy](entropy.md). Plot the absolute temperature $T$ upwards and the entropy $S$ to the right, and the heat absorbed in a reversible process is the area beneath its curve. On this **temperature–entropy diagram**, or $T$–$S$ diagram, a Carnot cycle is a plain rectangle, and the reason why every other cycle between the same extremes does no better can be seen without calculation. The picture to keep in mind is a bar chart of heat: the width says how much entropy came along, the height says how hot the heat was.

## Heat as an area

For a small reversible step the heat absorbed is $\delta Q = T\,\dd S$, with $T$ in kelvins, $S$ in $\mathrm{J/K}$ and $Q$ in joules. For a whole reversible process from $A$ to $B$,

$$
Q = \int_A^B T\,\dd S ,
$$

the area between the curve and the axis $T = 0$. A step to the right means heat absorbed, a step to the left heat given out. **Dimensional check:** a kelvin times a joule per kelvin is a joule.

In a cycle the internal energy returns to its starting value, so the net heat equals the net work $W$. The heat absorbed on the way right minus that given out on the way left is the enclosed area:

$$
W = \oint T\,\dd S .
$$

An engine runs clockwise, a refrigerator anticlockwise, just as on the $p$–$V$ diagram. For a reversible cycle of a fluid the two areas are equal, since both are the net work.

## The four basic processes

- **Isothermal:** a horizontal line. The heat is a rectangle, $Q = T\,\Delta S$.
- **Reversible adiabatic:** a vertical line. No heat, no area.
- **Constant volume** and **constant pressure**, for an ideal gas: rising curves.

For $n$ moles of ideal gas with molar heat capacity $C_V$ at constant volume, $\delta Q = nC_V\,\dd T = T\,\dd S$, so the slope is

$$
\left(\frac{\partial T}{\partial S}\right)_V = \frac{T}{nC_V} .
$$

If $C_V$ is constant, this integrates to an exponential, $T = T_0\,e^{(S - S_0)/(nC_V)}$, through the state $(S_0, T_0)$. At constant pressure the same holds with $C_p$ in place of $C_V$.

![Left: the four basic reversible processes of a diatomic ideal gas through one state at 300 K; the constant-volume curve (solid) is steeper than the constant-pressure one (dashed). Right: the Otto cycle with compression ratio 10 and 1800 kJ of heat per kilogram of air. Its area is the net work. Dashed lines mark the mean temperatures at which heat enters, 1711 K, and leaves, 681 K. The dotted rectangle is the Carnot cycle between the same extreme temperatures.](../../../figures/thermodynamics/second-law/ts-processes-and-mean-temperatures.svg)

Through any given state the constant-volume curve is the steeper one, because $C_V < C_p$. The reason is physical: at constant pressure the gas also expands, so it takes in more heat, and more entropy, for the same rise in temperature. For a diatomic gas at $300\unit{K}$ the slopes are $300/20.8 = 14.4$ and $300/29.1 = 10.3$ kelvins per $\mathrm{J/K}$, for one mole.

The curves for different volumes are the same exponential shifted sideways: at a given temperature, going from $V_1$ to $V_2$ adds $nR\ln(V_2/V_1)$ whatever that temperature is ([entropy of an ideal gas](entropy-of-an-ideal-gas.md)).

## The Carnot rectangle

The [Carnot cycle](carnot-cycle.md) consists of two isotherms, at $T_h$ and $T_c$, and two reversible adiabats: a rectangle of width $\Delta S$. The heat absorbed is the whole area under the top side, $Q_h = T_h\,\Delta S$. The heat rejected is the area under the bottom side, $Q_c = T_c\,\Delta S$. The work is the rectangle between them. Hence

$$
\eta = \frac{(T_h - T_c)\,\Delta S}{T_h\,\Delta S} = 1 - \frac{T_c}{T_h} .
$$

The width cancels, and so does the working substance: the rectangle is the same for a gas, for steam or for a magnet.

## Mean temperatures: why other cycles do worse

Take any reversible cycle made of an upper curve, along which heat enters, and a lower curve, along which it leaves, both spanning the same entropy interval $\Delta S$. Define the **mean temperatures** of the two heats:

$$
\bar T_h = \frac{Q_h}{\Delta S}, \qquad \bar T_c = \frac{Q_c}{\Delta S}, \qquad\text{so}\qquad \eta = 1 - \frac{Q_c}{Q_h} = 1 - \frac{\bar T_c}{\bar T_h} .
$$

They are the heights of rectangles with the same areas as those under the two curves. An average cannot exceed the largest value or lie below the smallest. So $\bar T_h \le T_h$ and $\bar T_c \ge T_c$, where $T_h$ and $T_c$ are the extreme temperatures of the cycle, and therefore

$$
\eta \le 1 - \frac{T_c}{T_h} .
$$

Equality requires both curves to be flat, which is the Carnot rectangle. The practical advice for engineers can be read off at once: add heat as hot as possible, reject it as cold as possible.

**Worked example: the Otto cycle.** Take the numbers of the [Otto cycle](otto-cycle.md) page: corners at $300$, $754$, $3261$ and $1298\unit{K}$, heat supplied $1800$ and rejected $717\unit{kJ/kg}$, specific heat $0.718\unit{kJ/(kg\,K)}$. The entropy taken in along the constant-volume heating is

$$
\Delta s = 0.718\,\ln\frac{3261}{754} = 1.052\unit{kJ/(kg\,K)} .
$$

The mean temperatures are $1800/1.052 = 1711\unit{K}$ and $717/1.052 = 681\unit{K}$, and $\eta = 1 - 681/1711 = 0.602$. This is the value $1 - 10^{-0.4}$ found from the compression ratio. The Carnot rectangle between $300$ and $3261\unit{K}$ would have $\eta = 0.91$. The figure shows what the Otto cycle misses: the empty corner at the top left, where heat enters below the peak temperature, and the corner at the bottom right, where heat leaves above the lowest one.

## Phase changes and steam

When a liquid boils at constant pressure, its temperature stays put while its entropy grows. On the $T$–$S$ diagram this is a horizontal segment. For $1\unit{kg}$ of water at $373\unit{K}$ and $1\unit{atm}$ the latent heat is $2256\unit{kJ}$, so the segment has width $2256/373.15 = 6.05\unit{kJ/K}$. Segments for higher pressures lie higher and are shorter, and they shrink to a point at the critical point. Their ends trace a dome-shaped curve, inside which liquid and vapour coexist.

This is why steam is attractive as a working substance. Boiling and condensing supply two sides of a Carnot rectangle almost for free, as isotherms that are also isobars. A steam power station departs from the rectangle because the water must first be warmed to the boiling point, and because the steam is usually heated further, which raises the mean temperature $\bar T_h$ and keeps the steam drier in the turbine. A vapour-compression [refrigerator](refrigerators-and-heat-pumps.md) follows a similar path in the opposite direction.

## Limits and common mistakes

- **Reading heat from an irreversible process.** Then $T\,\dd S$ is larger than the heat absorbed. In a [free expansion](../first-law/free-expansion.md) of an ideal gas the end point lies to the right of the start at the same temperature. The area under the line joining them is not zero, although no heat has flowed. Such a process is often drawn dashed, since its intermediate states are not in equilibrium.
- **Starting the temperature axis above zero.** The area down to $T = 0$ is the heat. If the axis is cut off, as in the left panel of the figure, areas on the page no longer show the full heat.
- **Using degrees Celsius.** The area under the curve would then have no meaning, although the area *enclosed* by a cycle would be unchanged.
- **Forgetting heat recycled inside the engine.** In a Stirling engine heat given up in one step is returned in another by a *regenerator*. The efficiency then has to be computed from the heat that comes from outside ([Stirling and Brayton cycles](stirling-and-brayton-cycles.md)).

## Connections

This page builds on entropy and on the Carnot cycle. It gives a picture for [Carnot's theorem](carnot-theorem.md) and for comparing engine cycles, as done for the [Diesel cycle](diesel-cycle.md). Engineers also plot enthalpy against entropy, in the *Mollier diagram*, because the work of a steadily flowing, well-insulated turbine is a drop in [enthalpy](../thermodynamic-potentials/enthalpy.md) and can be read off as a vertical distance.
