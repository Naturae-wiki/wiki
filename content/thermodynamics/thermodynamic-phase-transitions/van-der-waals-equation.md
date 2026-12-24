---
id: thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation
title: "Van der Waals equation"
summary: "The van der Waals equation of state, its constants and its critical point."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/real-gases]
tags: [thermodynamics, real-gases, equation-of-state, critical-point]
references:
  - title: "Van der Waals equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Van_der_Waals_equation"
    license: "CC-BY-SA-4.0"
    note: "1873 thesis, 1910 Nobel Prize; b as excluded volume, four times the volume of the particles; limits of the model."
  - title: "Van der Waals constants (data page)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Van_der_Waals_constants_(data_page)"
    license: "CC-BY-SA-4.0"
    note: "Values of a and b for helium, nitrogen, carbon dioxide and water."
aliases: [equazione di van der Waals]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An ideal gas can be compressed for ever without becoming a liquid, because its molecules have no size and do not attract each other. In his doctoral thesis of 1873 Johannes van der Waals repaired both omissions with two constants, and found that the repaired equation condenses. The picture to keep in mind is a crowd in a room: each person takes up space, so there is less room to move than the floor area suggests, and people who like each other push less hard against the walls. This page builds the equation from these two ideas, finds its critical point and says how far it can be trusted.

## The equation

For $n$ moles in a volume $V$ at absolute temperature $T$,

$$
\left(p + \frac{an^2}{V^2}\right)(V - nb) = nRT ,
$$

or, with the molar volume $v = V/n$ and solved for the pressure,

$$
p = \frac{RT}{v - b} - \frac{a}{v^2} .
$$

Here $p$ is the pressure in pascals, $v$ is in $\mathrm{m^3/mol}$ and $R = 8.314\unit{J/(mol\,K)}$. The constant $b$, in $\mathrm{m^3/mol}$, accounts for the size of the molecules, and $a$, in $\mathrm{Pa\,m^6/mol^2}$, for their attraction. Both depend on the gas.

| Gas | $a$ ($\mathrm{Pa\,m^6/mol^2}$) | $b$ ($10^{-5}\,\mathrm{m^3/mol}$) |
|---|---|---|
| helium | $0.0035$ | $2.4$ |
| nitrogen | $0.137$ | $3.9$ |
| carbon dioxide | $0.364$ | $4.3$ |
| water | $0.554$ | $3.0$ |

The values of $b$ are similar, since small molecules have similar sizes. The values of $a$ differ by a factor of more than $100$: helium atoms hardly attract, water molecules attract strongly.

## Where the two terms come from

**Size.** Treat molecules as hard spheres of diameter $d$. The centres of two spheres cannot come closer than $d$, so around each molecule there is a sphere of volume $\frac43\pi d^3$ closed to the centre of another. This belongs to the *pair*, so half of it is charged to each molecule. Per mole, with $N_\text{A}$ the Avogadro constant,

$$
b = \frac12 N_\text{A}\cdot\frac43\pi d^3 = 4\,N_\text{A}\cdot\frac{\pi d^3}{6} ,
$$

four times the actual volume of the molecules. For carbon dioxide $b = 4.27\times10^{-5}\unit{m^3/mol}$ gives $d = 0.32\unit{nm}$, a sensible molecular size. The space open to motion is $V - nb$, and the ideal pressure becomes $nRT/(V - nb)$.

![Left: two hard spheres of diameter $d$ in contact; the centre of the second cannot enter the dashed sphere of radius $d$ around the first. Right: pressure of carbon dioxide at 320 K against molar volume. Counting only the size of the molecules raises the pressure above that of an ideal gas; the attraction, marked by the arrow, then lowers it far below.](../../../figures/thermodynamics/thermodynamic-phase-transitions/van-der-waals-two-corrections.svg)

**Attraction.** Each molecule feels the pull of those around it, and their number is proportional to the density $n/V$. Its potential energy is thus proportional to $-n/V$, and that of all $n$ moles is $-an^2/V$, which defines $a$. Adding it to the [Helmholtz free energy](../thermodynamic-potentials/helmholtz-free-energy.md) of a gas moving in the free volume gives

$$
F = -nRT\ln(V - nb) - \frac{an^2}{V} + nf(T) ,
$$

where $f(T)$ does not depend on the volume. (For a fixed amount $n$, terms depending only on $n$ and $T$ do not affect the pressure.) The pressure follows from $p = -(\partial F/\partial V)_T$:

$$
p = \frac{nRT}{V - nb} - \frac{an^2}{V^2} ,
$$

which is the van der Waals equation. The step that makes it approximate is replacing the actual neighbours of each molecule by an average density: it is a **mean-field** theory.

## Worked example: dense carbon dioxide

Take $1.00\unit{mol}$ of CO₂ in $0.200\unit{L}$ at $320\unit{K}$, the marked volume in the figure, with $a = 0.364\unit{Pa\,m^6/mol^2}$ and $b = 4.27\times10^{-5}\unit{m^3/mol}$.

- Ideal gas: $RT/v = 8.314\times320/(2.00\times10^{-4}) = 133\unit{bar}$.
- Size only: $RT/(v - b) = 8.314\times320/(1.573\times10^{-4}) = 169\unit{bar}$.
- Attraction: $a/v^2 = 0.364/(4.00\times10^{-8}) = 91\unit{bar}$.

The van der Waals pressure is $169 - 91 = 78\unit{bar}$, little more than half the ideal value. Each correction is a large fraction of the answer, so this state is far from ideal.

**Check (limit and dimensions).** When $v \gg b$ and $v \gg a/(RT)$ both corrections vanish and $p \to RT/v$. The term $a/v^2$ has units $\mathrm{Pa\,m^6\,mol^{-2}/(m^6\,mol^{-2})} = \mathrm{Pa}$.

## Isotherms

![Van der Waals isotherms: above $T_c$ monotonic, below $T_c$ with an unstable loop; the critical isotherm has an inflection point with zero slope.](../../../figures/thermodynamics/thermodynamic-phase-transitions/van-der-waals-isotherms.svg)

At high temperature the first term dominates and $p$ falls steadily as $v$ grows. Below a **critical temperature** $T_c$ the curve has a minimum and a maximum, and between them $(\partial p/\partial v)_T > 0$: a small compression would *lower* the pressure, and the fluid would collapse further. This breaks the [stability conditions](../thermodynamic-potentials/stability-conditions.md), so no uniform fluid exists there. It separates into liquid and vapour, and the loop is replaced by a horizontal line whose height is fixed by the [Maxwell construction](maxwell-construction.md).

## The critical point

At $T_c$ the minimum and the maximum merge into an inflection point with a horizontal tangent, where the first and second derivatives both vanish:

$$
\frac{\partial p}{\partial v} = -\frac{RT}{(v - b)^2} + \frac{2a}{v^3} = 0, \qquad \frac{\partial^2p}{\partial v^2} = \frac{2RT}{(v - b)^3} - \frac{6a}{v^4} = 0 .
$$

Move the terms in $a$ to the right-hand sides and divide the first equation by the second: $(v - b)/2 = v/3$, so $v_c = 3b$. The first equation then gives $RT_c = 2a(2b)^2/(3b)^3 = 8a/(27b)$, and the equation of state gives $p_c = \frac{8a}{27b}\cdot\frac{1}{2b} - \frac{a}{9b^2}$. Altogether

$$
v_c = 3b, \qquad T_c = \frac{8a}{27Rb}, \qquad p_c = \frac{a}{27b^2} .
$$

**Constants from measurements.** Inverting the last two, $b = RT_c/(8p_c)$ and $a = 27R^2T_c^2/(64p_c)$. For CO₂, with $T_c = 304.1\unit{K}$ and $p_c = 7.38\unit{MPa}$, these give $b = 4.28\times10^{-5}\unit{m^3/mol}$ and $a = 0.365\unit{Pa\,m^6/mol^2}$, within half a per cent of the table. This is how such constants are usually obtained.

## How far to trust it

The three critical constants depend on only two parameters, so one combination is a prediction:

$$
Z_c = \frac{p_cv_c}{RT_c} = \frac{a}{27b^2}\cdot 3b\cdot\frac{27b}{8a} = \frac38 = 0.375 ,
$$

for every gas. Real values are lower: $0.29$ for argon, $0.27$ for carbon dioxide, $0.23$ for water. For CO₂ the model puts $v_c$ at $1.28\times10^{-4}\unit{m^3/mol}$, against a measured $0.94\times10^{-4}$. The equation is good for understanding and for rough estimates in moderately dense gases, and poor for the densities of liquids. Very close to the critical point any mean-field theory fails, because large fluctuations of the density can no longer be averaged away.

## Common mistakes

- **"$b$ is the volume of the molecules."** It is about four times that volume.
- **"The corrections always lower the pressure."** The two terms have opposite signs, and at high temperature or density the size term wins.
- **Using the loop literally.** Its middle part is unstable. The outer parts, near the horizontal line, can describe real metastable states, such as superheated liquid.
- **Using $v < b$.** The equation has no meaning there, although the formula returns numbers.
- **Mixing units.** Tables often give $a$ in $\mathrm{L^2\,bar/mol^2}$, where $1\unit{L^2\,bar/mol^2} = 0.1\unit{Pa\,m^6/mol^2}$.

## Connections

The two effects are introduced in [real gases](real-gases.md). Expanding the equation in powers of $1/v$ links it to the [virial equation of state](virial-equation-of-state.md), and writing it in units of $p_c$, $v_c$, $T_c$ removes $a$ and $b$ altogether, which is the [law of corresponding states](law-of-corresponding-states.md). Van der Waals had shown that liquid and gas are two states of one fluid, and received the Nobel Prize in Physics in 1910.
