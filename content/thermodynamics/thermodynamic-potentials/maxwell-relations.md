---
id: thermodynamics/thermodynamic-potentials/maxwell-relations
title: "Maxwell relations"
summary: "The four Maxwell relations from the equality of mixed second derivatives."
prerequisites: [thermodynamics/thermodynamic-potentials/gibbs-free-energy]
tags: [thermodynamics, potentials, partial-derivatives]
aliases: [relazioni di Maxwell]
references:
  - title: "Maxwell relations"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Maxwell_relations"
    license: "CC-BY-SA-4.0"
    note: "Derivation from the symmetry of second derivatives, and the equal-area argument for cycles."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
How much does the entropy of water fall when it is squeezed at constant temperature? No instrument reads entropy, and measuring the small heat given off is delicate. Yet the answer can be read from a thermometer and a ruler: it is fixed by how much water expands when warmed. The **Maxwell relations** are four identities of this kind. Each says that two rates of change, which look unrelated, are equal, and in the two most useful ones one side contains entropy while the other contains only pressure, volume and temperature. The idea behind them is simple. On a smooth landscape, the way the eastward slope changes as you walk north equals the way the northward slope changes as you walk east. Thermodynamic potentials are such landscapes, and their slopes are $T$, $p$, $S$ and $V$.

## The four relations

Let $U$, $H$, $F$ and $G$ be the internal energy, [enthalpy](enthalpy.md), [Helmholtz free energy](helmholtz-free-energy.md) and [Gibbs free energy](gibbs-free-energy.md) of a closed system of fixed composition, $T$ its absolute temperature, $S$ its entropy (in $\mathrm{J/K}$), $p$ its pressure and $V$ its volume. A subscript on a derivative names the variable held fixed.

| Potential | Differential | Maxwell relation |
|---|---|---|
| $U(S, V)$ | $\dd U = T\,\dd S - p\,\dd V$ | $\left(\dfrac{\partial T}{\partial V}\right)_S = -\left(\dfrac{\partial p}{\partial S}\right)_V$ |
| $H(S, p)$ | $\dd H = T\,\dd S + V\,\dd p$ | $\left(\dfrac{\partial T}{\partial p}\right)_S = \left(\dfrac{\partial V}{\partial S}\right)_p$ |
| $F(T, V)$ | $\dd F = -S\,\dd T - p\,\dd V$ | $\left(\dfrac{\partial S}{\partial V}\right)_T = \left(\dfrac{\partial p}{\partial T}\right)_V$ |
| $G(T, p)$ | $\dd G = -S\,\dd T + V\,\dd p$ | $\left(\dfrac{\partial S}{\partial p}\right)_T = -\left(\dfrac{\partial V}{\partial T}\right)_p$ |

**Dimensions.** $S/V$ has units $\mathrm{J/(K\,m^3)}$, and $p/T$ has $\mathrm{Pa/K} = \mathrm{J/(m^3\,K)}$: the same. In all four relations, cross-multiplying gives $TS$ on one side and $pV$ on the other, both energies.

## Derivation from mixed second derivatives

If $f(x, y)$ has continuous second derivatives, the order of differentiation does not matter: $\partial^2f/\partial y\,\partial x = \partial^2f/\partial x\,\partial y$. So if $\dd f = A\,\dd x + B\,\dd y$, then $A = \partial f/\partial x$, $B = \partial f/\partial y$, and

$$
\left(\frac{\partial A}{\partial y}\right)_x = \left(\frac{\partial B}{\partial x}\right)_y .
$$

Apply this to $\dd F = -S\,\dd T - p\,\dd V$, with $x = T$, $y = V$, $A = -S$ and $B = -p$:

$$
-\left(\frac{\partial S}{\partial V}\right)_T = \frac{\partial^2F}{\partial V\,\partial T} = \frac{\partial^2F}{\partial T\,\partial V} = -\left(\frac{\partial p}{\partial T}\right)_V .
$$

The minus signs cancel, which gives the third relation. For $\dd G$, $A = -S$ and $B = V$, so only one side carries a minus sign, and it survives in the fourth. The first two follow in the same way from $\dd U$ and $\dd H$.

This is also the safest way to remember them. Write the differential of the potential whose natural variables are the ones you need, and cross-differentiate.

## A picture: equal areas

There is a second way to see the relations, with no potentials at all. Take a system round a reversible cycle. Its internal energy returns to the same value, so the net heat equals the net work:

$$
\oint T\,\dd S = \oint p\,\dd V .
$$

The same cycle, drawn on the $T$–$S$ plane and on the $p$–$V$ plane, encloses **equal areas**.

![A reversible cycle of 1 mol of monatomic ideal gas between two isotherms, 300 K and 330 K, and two constant-volume lines, 20 L and 30 L. Left: on the pressure–volume plane its area is the work done. Right: on the temperature–entropy plane its area is the net heat absorbed. The shapes differ but both areas are 101 J.](../../../figures/thermodynamics/thermodynamic-potentials/cycle-areas.svg)

Now shrink the cycle in the figure until the isotherms are $\dd T$ apart and the volumes $\dd V$ apart. On the left, the strip has width $\dd V$ and height $(\partial p/\partial T)_V\,\dd T$, the rise in pressure at fixed volume. On the right, the parallelogram has height $\dd T$ and base $(\partial S/\partial V)_T\,\dd V$, the entropy gained along an isotherm. Setting the areas equal,

$$
\left(\frac{\partial p}{\partial T}\right)_V\dd T\,\dd V = \left(\frac{\partial S}{\partial V}\right)_T\dd V\,\dd T ,
$$

which is the third relation. Small cycles bounded by other pairs of lines give the other three. All four thus express one fact: passing from $(p, V)$ to $(T, S)$ preserves areas.

For the finite cycle of the figure the numbers are easily checked. The work is $R(330 - 300)\ln(30/20) = 8.314\times30\times0.4055 = 101\unit{J}$. The area on the right is $30\unit{K}$ times $\Delta S = R\ln1.5 = 3.37\unit{J/K}$, again $101\unit{J}$.

## Measuring entropy with a thermometer

The relations from $F$ and $G$ express the change of entropy with volume or pressure through the equation of state. With the expansion coefficient $\beta = \frac1V(\partial V/\partial T)_p$, in $\mathrm{K^{-1}}$, the fourth becomes

$$
\left(\frac{\partial S}{\partial p}\right)_T = -V\beta .
$$

**Ideal gas.** From $p = nRT/V$, $(\partial p/\partial T)_V = nR/V$. Hence $(\partial S/\partial V)_T = nR/V$, and integrating at constant temperature $\Delta S = nR\ln(V_2/V_1)$, as found from the heat in [entropy of an ideal gas](../second-law/entropy-of-an-ideal-gas.md).

**Water under pressure.** At $25^\circ\mathrm{C}$ water has $\beta = 2.57\times10^{-4}\unit{K^{-1}}$ and molar volume $1.807\times10^{-5}\unit{m^3}$. Raise the pressure by $10\unit{MPa}$ (about 100 atmospheres) at constant temperature. Treating $V\beta$ as constant,

$$
\Delta S = -1.807\times10^{-5}\times2.57\times10^{-4}\times10^7 = -0.0464\unit{J/(mol\,K)} ,
$$

so the water gives off $T\,|\Delta S| = 13.8\unit{J/mol}$ of heat. The work needed to compress it is only about $0.4\unit{J/mol}$. The rest of the heat comes out of its internal energy, a result hard to guess without the relation.

If the same squeeze is done quickly, with no heat exchange, the water warms instead. The second relation, from the enthalpy, says by how much. Dividing $(\partial V/\partial T)_p = V\beta$ by $(\partial S/\partial T)_p = C_p/T$ gives $(\partial V/\partial S)_p$, so

$$
\left(\frac{\partial T}{\partial p}\right)_S = \left(\frac{\partial V}{\partial S}\right)_p = \frac{TV\beta}{C_p} .
$$

With the molar heat capacity $C_p = 75.3\unit{J/(mol\,K)}$, a rise of $10\unit{MPa}$ warms the water by $0.18\unit{K}$. This is why sea water brought up from great depth without exchanging heat arrives slightly colder than it was below.

**Testing the relation on steam.** Tables of steam properties list entropy and volume separately. Around $1.2\unit{MPa}$ and $300^\circ\mathrm{C}$ they give, per kilogram, $s = 7.1246$ and $6.9552\unit{kJ/(kg\,K)}$ at $1.0$ and $1.4\unit{MPa}$, so $\Delta s/\Delta p = -0.4235\unit{kJ/(kg\,K\,MPa)}$. At $1.2\unit{MPa}$ the volume is $0.19241\unit{m^3/kg}$ at $250^\circ\mathrm{C}$ and $0.23455$ at $350^\circ\mathrm{C}$, so $-\Delta v/\Delta T = -4.214\times10^{-4}\unit{m^3/(kg\,K)}$. Since $1\unit{m^3} = 1000\unit{kJ/MPa}$, this is $-0.4214\unit{kJ/(kg\,K\,MPa)}$. The two sides agree to $0.5\,\%$, and the remaining gap comes from using finite steps.

## Beyond fluids: a rubber band

Any pair of conjugate variables gives its own relation. For a band of length $L$ under tension $f$, the work done on it is $f\,\dd L$. The analogue of $G$ has $\dd G = -S\,\dd T - L\,\dd f$, and cross-differentiating gives

$$
\left(\frac{\partial S}{\partial f}\right)_T = \left(\frac{\partial L}{\partial T}\right)_f .
$$

A well-stretched rubber band under constant load *shortens* when heated, so the right side is negative. Therefore pulling on it at constant temperature lowers its entropy, and it gives off heat. This fits the molecular picture: stretching lines up tangled polymer chains, which leaves them fewer arrangements. A steel wire, which lengthens when heated, does the opposite.

## Common mistakes

- **Dropping the subscripts.** $(\partial S/\partial V)_T$ and $(\partial S/\partial V)_p$ are different quantities. A relation holds only with the variables of its own potential.
- **Losing the sign.** Check it against something known. Compressing a gas at constant temperature lowers its entropy, so $(\partial S/\partial p)_T$ must be negative when $\beta > 0$.
- **Taking them for laws about processes.** They compare derivatives at one equilibrium state. No process needs to follow them.
- **Using them across a phase transition.** At a boiling point the volume and entropy jump and the second derivatives of $G$ do not exist. Along the coexistence curve, the equal-area argument leads instead to the [Clausius–Clapeyron equation](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md).

The relations are used at once in the [energy equation](energy-equation.md), which finds how $U$ depends on volume, and in the links between [response functions](response-functions.md).
