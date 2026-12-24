---
id: thermodynamics/open-and-chemical-systems/osmotic-pressure
title: "Osmotic pressure"
summary: "Van 't Hoff's law for the osmotic pressure of a dilute solution."
prerequisites: [thermodynamics/open-and-chemical-systems/colligative-properties]
tags: [thermodynamics, solutions, osmosis]
aliases: [pressione osmotica]
references:
  - title: "Reverse osmosis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Reverse_osmosis"
    license: "CC-BY-SA-4.0"
    note: "Osmotic pressure of sea water (27 bar), working pressures and energy use of desalination plants."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Put a solution on one side of a membrane that lets only the solvent through, and pure solvent on the other. Solvent flows into the solution, although nothing seems to push it. It can even climb: the solution rises in its tube until the extra weight of liquid stops the flow. This is **osmosis**, and the pressure difference that just stops it is the **osmotic pressure** $\Pi$. The reason is the one behind the other [colligative properties](colligative-properties.md): the solute lowers the chemical potential of the solvent. Here the balance is restored not by a change of temperature but by pressure. The picture to keep in mind is two connected tanks whose levels must match, where the "level" is the chemical potential of the solvent and squeezing the solution raises it.

## Definition

A **semipermeable membrane** is one that the solvent can cross and the solute cannot. Let both sides be at the same temperature $T$, the pure solvent at pressure $p$ and the solution at $p + \Delta p$. The osmotic pressure $\Pi$ of the solution, in pascals, is the value of $\Delta p$ at which there is no net flow. If $\Delta p < \Pi$, solvent enters the solution; if $\Delta p > \Pi$, it is driven out.

![Osmosis: solvent flows through a semipermeable membrane into the solution until the hydrostatic pressure difference equals the osmotic pressure $\Pi$.](../../../figures/thermodynamics/open-and-chemical-systems/osmosis.svg)

$\Pi$ is a property of the solution. A solution in a bottle has an osmotic pressure without being under any extra pressure: the number says what *would* be needed if it were put behind a membrane.

## Derivation of van 't Hoff's law

At equilibrium the [chemical potential](chemical-potential.md) of the solvent is the same on both sides. Let $x$ be the mole fraction of the solvent in the solution, taken as ideal or dilute, and $\mu^*(T, p)$ the chemical potential of the pure solvent in $\mathrm{J/mol}$. Then

$$
\mu^*(T, p) = \mu^*(T, p + \Pi) + RT\ln x ,
$$

with $R = 8.314\unit{J/(mol\,K)}$. At constant temperature $\dd\mu^* = v\,\dd p$, where $v$ is the molar volume of the solvent in $\mathrm{m^3/mol}$. Liquids are nearly incompressible, so $v$ is constant and $\mu^*(T, p + \Pi) - \mu^*(T, p) = v\,\Pi$. Therefore

$$
v\,\Pi = -RT\ln x .
$$

The pressure term makes up for just what the solute took away. Now let the solution be dilute, with $n_s$ moles of dissolved particles and $n$ of solvent, $n_s \ll n$. Then $-\ln x = -\ln(1 - x_s) \approx x_s \approx n_s/n$, and $nv$ is nearly the volume $V$ of the solution. Multiplying by $n$,

$$
\Pi V = n_sRT, \qquad\text{or}\qquad \Pi = cRT ,
$$

where $c = n_s/V$ is the concentration of dissolved particles in $\mathrm{mol/m^3}$. This is **van 't Hoff's law**.

**Checks.** With no solute, $\Pi = 0$. The units are $\mathrm{(mol/m^3)\cdot J/mol} = \mathrm{J/m^3} = \mathrm{Pa}$. Neither the kind of solvent nor that of solute appears, as befits a colligative property.

The law looks like that of an ideal gas, and in both cases the source is the entropy of a few particles spread through a large volume. But the solute is not a gas pressing on the membrane from inside. The molecules are in a dense liquid and collide with solvent all the time. The derivation speaks only of the *solvent* and its chemical potential.

## How large it is

**Sugar water.** A $0.10\unit{mol/L}$ solution has $c = 100\unit{mol/m^3}$. At $298\unit{K}$

$$
\Pi = 100\times8.314\times298 = 2.5\times10^5\unit{Pa} ,
$$

or $2.5\unit{bar}$, enough to hold up a column of water $25\unit{m}$ high. The same solution has its freezing point lowered by only about $0.2\unit{K}$.

**Sea water** contains about $1.15\unit{mol/L}$ of ions, counted one by one. The law gives $28.5\unit{bar}$ at $298\unit{K}$. The measured value is lower, about $26\unit{bar}$, because the ions attract each other and are slightly less effective than independent particles. The round figure usually quoted, and used below, is $27\unit{bar}$. It corresponds to a column of some $270\unit{m}$.

**Large molecules.** Take $1.0\unit{g}$ of a protein of molar mass $50\,000\unit{g/mol}$ in a litre: $c = 0.020\unit{mol/m^3}$ and $\Pi = 50\unit{Pa}$, a water column of $5\unit{mm}$. That can be measured. The freezing point would shift by $4\times10^{-5}\unit{K}$, which is very hard to detect. *Osmometry* is therefore a good way to find the molar mass of proteins and polymers. In practice $\Pi/c$ is measured at several concentrations and extrapolated to $c = 0$, because large molecules disturb each other even when few in number.

## Osmosis in living cells

Cell membranes let water pass much more easily than most dissolved substances. Blood plasma holds about $0.30\unit{mol/L}$ of dissolved particles, which at body temperature, $310\unit{K}$, gives $\Pi = 300\times8.314\times310 = 7.7\times10^5\unit{Pa}$. The inside of a red blood cell is close to balance with it. Placed in pure water, the cell takes in water, swells and bursts. In strong salt solution it loses water and shrivels. A solution in which it does neither is called *isotonic*.

A plant cell has a stiff wall. Water enters until the wall pushes back, and the resulting internal pressure, called *turgor*, keeps leaves and soft stems firm. When the plant dries out the pressure falls and it wilts.

What matters for such effects is the difference in concentration of particles that *cannot* cross. A small molecule that passes through the membrane contributes to the total count, but in the long run it does not hold water on either side.

## Reverse osmosis and the cost of fresh water

Press on the solution harder than $\Pi$ and the flow turns round: water leaves the solution and the solute stays behind. For many membranes the flow is nearly proportional to $\Delta p - \Pi$, as in the left panel below. This is **reverse osmosis**, widely used to desalinate sea water.

![Left: flow of water through a membrane against the applied pressure difference, for sea water with osmotic pressure 27 bar. Below 27 bar water enters the solution (osmosis), above it water leaves (reverse osmosis). Right: osmotic pressure of the remaining brine against the fraction of water recovered. It doubles to 54 bar when half the water has been extracted. The shaded area is the least work per volume of sea water; the dashed rectangle is the work at a constant 54 bar.](../../../figures/thermodynamics/open-and-chemical-systems/reverse-osmosis-flow-and-energy.svg)

What is the least energy it can cost? Pushing a small volume $\dd V$ of water out against $\Pi$ takes work $\Pi\,\dd V$. For the first drops, $\Pi_0 = 27\unit{bar}$ means $2.7\times10^6\unit{J}$ per cubic metre, or $0.75\unit{kWh}$. But as water leaves, the salt is concentrated. When a fraction $f$ of the water has been recovered, $\Pi = \Pi_0/(1 - f)$ in the dilute approximation. The work per volume of *fresh* water, up to a recovery $R_w$, is then

$$
w = \frac{1}{R_w}\int_0^{R_w}\frac{\Pi_0}{1 - f}\,\dd f = \frac{\Pi_0}{R_w}\ln\frac{1}{1 - R_w} .
$$

As $R_w \to 0$ this returns $\Pi_0$. For $R_w = 0.5$ it is $2\ln2\,\Pi_0 = 3.7\times10^6\unit{J/m^3}$, or $1.04\unit{kWh/m^3}$. To reach it, the pressure would have to follow the curve exactly. For the same recovery, a plant that applies a constant pressure in a single stage needs at least $54\unit{bar}$ throughout, hence $1.5\unit{kWh/m^3}$, even if the energy of the pressurized brine is fully recovered. Real plants work at $40$ to $82\unit{bar}$ and use roughly $2.3$ to $5.5\unit{kWh/m^3}$, more than twice the minimum. The minimum itself is the price of undoing the [entropy of mixing](entropy-of-mixing.md).

## Limits and common mistakes

- **Counting molecules instead of particles.** One mole of NaCl gives nearly two moles of particles.
- **Forgetting the litre.** $c$ must be in $\mathrm{mol/m^3}$ to give pascals: $1\unit{mol/L} = 1000\unit{mol/m^3}$.
- **Using $\Pi = cRT$ for concentrated solutions.** It is the first term of a series, $\Pi = RT(c + B_2c^2 + \dots)$, where $B_2$, in $\mathrm{m^3/mol}$, describes interactions between solute particles. The series resembles the [virial equation](../thermodynamic-phase-transitions/virial-equation-of-state.md) of gases.
- **"Water flows towards the higher water pressure."** It flows towards the lower *chemical potential of water*. At the start of the experiment the pressures are equal.
- **Thinking that the flow stops because the concentrations become equal.** With pure solvent on one side they never can. Pressure stops it.

## Connections

This page builds on the lowering of the solvent's chemical potential in [solutions](solutions.md). It has the structure of a [phase equilibrium](../thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md) in which one component can cross and the pressures differ. Osmosis is also one of the forces acting on lipid [membranes](../../condensed-matter-physics/soft-matter/membranes.md).
