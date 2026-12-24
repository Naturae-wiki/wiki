---
id: botany/plant-physiology/water-potential
title: "Water potential"
summary: "One quantity that predicts where water moves in plants, from solute and pressure terms, with worked cells and tissues."
prerequisites: [botany/plant-structure/plant-cell-wall-and-vacuole]
tags: [botany, water-potential, osmosis, turgor, plant-water-relations]
aliases: [potenziale idrico, potenziale dell'acqua]
references:
  - title: "Biology 2e, Transport of Water and Solutes in Plants"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66600/index.cnxml"
    license: "CC-BY-4.0"
    note: "Reference state, four components, van 't Hoff formula, typical turgor. Its gravity figure (0.1 MPa per metre) is ten times too large and is not used."
  - title: "Water potential"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Water_potential"
    license: "CC-BY-SA-4.0"
    note: "Definition per unit volume, signs of the components, negative pressure in xylem, conventional wilting point of soil at -1500 kPa, dry air near -100 MPa."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Put a slice of potato in strong sugar solution and it goes limp; put it in pure water and it becomes crisp. Solutes explain the direction in both cases. Now join two plant cells and ask which one gives water to the other. The solutes alone no longer decide, because each cell also has turgor, and pressure pushes water out just as solutes draw it in. We need one number that adds up both effects.

That number is the **water potential**, $\Psi$. It plays the part that height plays for a ball on a slope: whatever contributes to it, water tends to move from higher $\Psi$ to lower $\Psi$, and net movement stops when the two are equal.

## Definition

The [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) $\mu_\text{w}$ of water is its free energy per mole. Water potential is the same quantity, measured from a reference and divided by the volume $\bar V_\text{w}$ of one mole of water:

$$
\Psi = \frac{\mu_\text{w} - \mu_\text{w}^\circ}{\bar V_\text{w}} .
$$

The reference, $\mu_\text{w}^\circ$, is pure water at atmospheric pressure, the same temperature and a chosen height. So pure water in an open beaker has $\Psi = 0$. *Dimensions:* $(\mathrm{J/mol})/(\mathrm{m^3/mol}) = \mathrm{J/m^3} = \mathrm{Pa}$. Plant physiologists use megapascals; $1\unit{MPa}$ is about ten atmospheres.

For most cells two terms are enough:

$$
\Psi = \Psi_s + \Psi_p .
$$

- $\Psi_s$, the **solute potential**, is zero for pure water and negative for every solution.
- $\Psi_p$, the **pressure potential**, is the pressure above atmospheric. It is positive in a turgid cell, zero in an open solution, and negative in water under tension.

## Where the two terms come from

At fixed temperature the chemical potential of water in a dilute solution depends on its mole fraction $x_\text{w}$ and on the excess pressure $P$. Water is almost incompressible, so raising the pressure by $P$ adds the work $\bar V_\text{w}P$ per mole:

$$
\mu_\text{w} = \mu_\text{w}^\circ + RT\ln x_\text{w} + \bar V_\text{w}P .
$$

Let $x_s = 1 - x_\text{w}$ be the mole fraction of dissolved particles. When $x_s \ll 1$:

1. $\ln x_\text{w} = \ln(1-x_s) \approx -x_s$;
2. $x_s = n_s/(n_s+n_\text{w}) \approx n_s/n_\text{w}$;
3. the volume of the solution is close to $n_\text{w}\bar V_\text{w}$, so $n_s/n_\text{w} \approx c\,\bar V_\text{w}$, where $c$ is the concentration of particles.

Substitute and divide by $\bar V_\text{w}$:

$$
\Psi = -RTc + P .
$$

The first term is $\Psi_s = -RTc$, minus the [osmotic pressure](../../thermodynamics/open-and-chemical-systems/osmotic-pressure.md); the second is $\Psi_p = P$. For a solute of molar concentration $M$ that gives $i$ particles, $c = iM$. At $298\unit{K}$, $0.3\unit{mol/L}$ of sucrose ($i = 1$, $c = 300\unit{mol/m^3}$) gives

$$
\Psi_s = -(8.314)(298)(300) = -7.4\times10^5\unit{Pa} = -0.74\unit{MPa}.
$$

## Two cells side by side

Cell A has $\Psi_s = -1.2$ and $\Psi_p = +0.9\unit{MPa}$. Its neighbour B has $\Psi_s = -0.8$ and $\Psi_p = +0.2\unit{MPa}$. Then

$$
\Psi_\text{A} = -0.3\unit{MPa}, \qquad \Psi_\text{B} = -0.6\unit{MPa}.
$$

Water moves from A to B, although A is the *more concentrated* cell. A comparison of solutes alone gives the wrong direction. As water moves, A loses turgor and becomes a little more concentrated, so $\Psi_\text{A}$ falls; the opposite happens in B. Net flow ends when the total potentials agree. Turgor and concentration generally remain different.

## One cell in a bath: the Höfler diagram

How much water must a cell lose to reach a new potential? Let $v$ be its volume divided by the volume at which turgor just vanishes. If the solutes stay inside and nearly all the volume is water, dilution gives $\Psi_s = -\Pi_0/v$. The wall behaves roughly like a spring: $\Psi_p = \varepsilon(v-1)$ for $v>1$, and zero below. The stiffness $\varepsilon$ is the **elastic modulus** of the cell. Take the illustrative values $\Pi_0 = 1.0\unit{MPa}$ and $\varepsilon = 10\unit{MPa}$.

In pure water $\Psi = 0$, so $\varepsilon(v-1) = \Pi_0/v$, or $10v^2 - 10v - 1 = 0$, and $v = 1.092$. The cell is at full turgor with $\Psi_p = +0.92$ and $\Psi_s = -0.92\unit{MPa}$. For a bath of sucrose at $298\unit{K}$, large enough not to change, solving $\varepsilon(v-1) - \Pi_0/v = \Psi_\text{bath}$ gives:

| Sucrose (mol/L) | $\Psi_\text{bath}$ (MPa) | $\Psi_s$ of cell | $\Psi_p$ of cell | Volume / full volume |
|---|---|---|---|---|
| 0 | 0 | −0.92 | 0.92 | 1.00 |
| 0.1 | −0.25 | −0.94 | 0.69 | 0.98 |
| 0.3 | −0.74 | −0.98 | 0.23 | 0.94 |
| 0.6 | −1.49 | −1.49 | 0 | 0.62 |

![Computed potentials of the model cell against its volume, relative to full turgor. The solute term, dashed, lies between about minus 0.9 and minus 1.2 megapascals and changes slowly. The pressure term, dotted, falls steeply from 0.92 to zero while the cell loses only 8 per cent of its volume. Their sum, the solid line, starts at zero at full turgor and meets the solute curve where turgor vanishes. In the shaded region there is no turgor and the total equals the solute term. A dot marks the cell in 0.3 moles per litre sucrose, at relative volume 0.94](../../../figures/botany/plant-physiology/water-potential-and-cell-volume.svg)

The diagram shows two regimes. While the cell is turgid, $\Psi$ falls mainly because pressure falls: a loss of $8.4\%$ of the volume takes $\Psi$ from $0$ to $-1.0\unit{MPa}$. After turgor is gone, only concentration of the solutes lowers $\Psi$, and the same change in potential costs far more water. A stiff wall thus lets a cell reach a low potential with little loss of volume.

**Check.** At $0.6\unit{mol/L}$ turgor is zero, so the cell must match the bath by solutes alone: $1.0/v = 1.49$ gives $v = 0.67$, and $0.67/1.092 = 0.62$, as in the table.

## Measuring a tissue

The same idea gives the water potential of a piece of tissue. Samples are placed in a series of sucrose solutions, and the change in mass is recorded. Those in dilute solutions gain water, those in strong ones lose it. The solution that causes no change has the potential of the tissue.

Suppose, as an invented example, that potato pieces gain $3.0\%$ in $0.20\unit{mol/L}$ and lose $2.0\%$ in $0.30\unit{mol/L}$. Linear interpolation puts zero change at

$$
c = 0.20 + 0.10\times\frac{3.0}{3.0+2.0} = 0.26\unit{mol/L},
$$

so $\Psi = -RTc = -0.64\unit{MPa}$ at $298\unit{K}$. This is the *total* potential of the tissue, not its solute potential: the pieces that did not change mass kept their turgor. If the solute potential of the same tissue were $-0.90\unit{MPa}$, its mean turgor would be $-0.64-(-0.90) = 0.26\unit{MPa}$.

## Beyond the cell: height, soil and air

**Gravity.** Lifting water by $h$ adds $\rho g h$, which is $9.8\unit{kPa}$ per metre. Across a cell it is negligible; over $100\unit{m}$ of tree it is $0.98\unit{MPa}$, as large as the other terms.

**Matric effects.** In drying soil and in cell walls, water is held by adhesion to surfaces and in curved menisci. This lowers its potential, and is often written as a separate negative term $\Psi_m$. A soil at $-1.5\unit{MPa}$ is conventionally called at the permanent wilting point, though many plants of dry places extract water below it.

**Air.** For water vapour, relative humidity $h_r$ (as a fraction) replaces $x_\text{w}$:

$$
\Psi = \frac{RT}{\bar V_\text{w}}\ln h_r .
$$

With $\bar V_\text{w} = 18.07\times10^{-6}\unit{m^3/mol}$ the factor is $137\unit{MPa}$ at $298\unit{K}$. Air at 99% humidity is already at $-1.4\unit{MPa}$, and at 50% it is at $-95\unit{MPa}$. During the day a transpiring plant therefore stands on a steep staircase: soil perhaps at a few tenths of a megapascal below zero, leaves commonly near one or two below, dry air tens below. Water moves down it without the plant spending metabolic energy on lifting it.

## Common mistakes and limits

- **"Higher potential means a larger number without its sign."** $-0.3\unit{MPa}$ is *higher* than $-0.6\unit{MPa}$.
- **"Water always moves towards more solute."** Only if pressures and heights are equal.
- **"Equal potentials mean that molecules stop."** Exchange continues; the net flow is zero.
- **"The full $\Delta\Psi$ drives every flow."** Solutes count fully only across a barrier that holds them back. Along an open pipe such as xylem or phloem, bulk flow follows differences in pressure and height.
- **Direction is not speed.** The rate also depends on the conductance of the path. Aquaporins raise the conductance of a membrane but do not change the equilibrium.
- $\Psi_s = -RTc$ is a dilute approximation; concentrated sugar solutions deviate from it. The model cell also ignores solid matter, solute leakage and the pull of neighbouring cells.

## Connections

The page turns the balance of wall and solutes in [Plant cell wall and vacuole](../plant-structure/plant-cell-wall-and-vacuole.md) into a general rule. *Transpiration and cohesion-tension* follows negative pressures up a tree. *Stomata* uses changes of $\Psi_s$ to explain how guard cells swell, and *Phloem transport* shows how loading sugar raises turgor at one end of a tube.
