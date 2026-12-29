---
id: materials-engineering/microstructure-and-metals/iron-carbon-phase-diagram
title: "Iron-carbon phase diagram"
summary: "Ferrite, austenite, cementite and pearlite, the eutectoid reaction, and phase fractions by the lever rule."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/gibbs-phase-rule, thermodynamics/thermodynamic-phase-transitions/phase-diagrams]
tags: [steel, phase-diagram, eutectoid, pearlite, lever-rule]
aliases: [diagramma ferro-carbonio, diagramma di stato Fe-C, diagramma ferro-cementite]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pearlite"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pearlite
    license: CC-BY-SA-4.0
    note: "Checked: eutectoid at 727 °C and 0.76 wt %, pearlite structure, proeutectoid phases. It gives 12.5 % cementite in pearlite; the lever rule here gives 11 %."
---

Steel is mostly iron with less than about two per cent of carbon by mass, yet that small amount decides whether it is soft enough to form into a car body or hard enough for a file. The reason is that hot iron and cold iron have different crystal structures, and the hot one dissolves far more carbon. When steel cools, the carbon that no longer fits must go somewhere, and it forms a second, very hard phase. The **iron-carbon phase diagram** is the map of this process: for each temperature and carbon content it says which phases are present at equilibrium, what each contains, and, with a simple calculation, how much there is of each.

## The phases

Like any [phase diagram](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md) of a two-component alloy, this one is drawn at a fixed pressure of one atmosphere, with composition along the horizontal axis. Compositions here are percentages by mass, written wt %.

- **Ferrite, $\alpha$**, is body-centred cubic iron with carbon in the gaps between the atoms. It is soft and ductile, and dissolves at most $0.022\%$ carbon, at $727^\circ\mathrm{C}$.
- **Austenite, $\gamma$**, is face-centred cubic iron, stable in pure iron between $912$ and $1394^\circ\mathrm{C}$. It dissolves up to $2.14\%$ carbon, at $1147^\circ\mathrm{C}$. The fcc lattice is packed more tightly than the bcc one, but its largest gaps are bigger, so carbon fits better.
- **Delta ferrite, $\delta$**, is bcc again, in a small region just below the melting point of pure iron, $1538^\circ\mathrm{C}$.
- **Cementite, $\mathrm{Fe_3C}$**, is a compound, hard and brittle. One carbon atom ($12.01\unit{g/mol}$) for three of iron ($55.85\unit{g/mol}$) gives $12.01/(12.01 + 3\cdot55.85) = 6.7\%$ carbon. It appears as a vertical line at the right-hand edge.

Alloys with less than about $2.14\%$ carbon are called **steels**: they can be heated until they are entirely austenite, and shaped while hot. Those with more are **cast irons**, which melt at lower temperatures than most steels and are usually shaped by casting.

![Left: the iron-cementite diagram. Horizontal red lines mark the eutectoid at 727 °C and the eutectic at 1147 °C, with dots at their compositions. The dotted line at 2.14 % separates steels from cast irons. Right: the steel corner enlarged. The dashed line is a 0.40 % steel, and the bar is its lever just above 727 °C, with arms in wt % between ferrite and austenite of eutectoid composition; it is drawn a little below the line only for clarity. Boundaries between the marked points are drawn approximately.](../../../figures/materials-engineering/microstructure-and-metals/iron-cementite-diagram.svg)

## The eutectoid reaction

At $727^\circ\mathrm{C}$ and $0.76\%$ carbon, austenite is in equilibrium with two other solids at once. On cooling it turns into both:

$$
\gamma\,(0.76\%) \;\rightarrow\; \alpha\,(0.022\%) + \mathrm{Fe_3C}\,(6.70\%) .
$$

One solid splitting into two others on cooling is a **eutectoid reaction**. At $1147^\circ\mathrm{C}$ and $4.30\%$ there is the analogous **eutectic**, in which the parent phase is liquid: $L \rightarrow \gamma + \mathrm{Fe_3C}$. A third three-phase line, at $1493^\circ\mathrm{C}$, is the peritectic $L + \delta \rightarrow \gamma$.

The [Gibbs phase rule](../../thermodynamics/thermodynamic-phase-transitions/gibbs-phase-rule.md) explains why these lines are horizontal. With $C = 2$ components and the pressure fixed, the freedom left is $F' = C - P + 1 = 3 - P$. Three phases in contact have $F' = 0$: both the temperature and the composition of every phase are fixed. In a two-phase region $F' = 1$, so choosing the temperature fixes the compositions of both phases. They are read at the two ends of the horizontal **tie line** through the point.

The carbon must sort itself: it leaves the regions that become ferrite and collects in those that become cementite. This happens by [diffusion](solid-state-diffusion.md) over short distances, so the two phases grow side by side as thin alternating plates. The layered mixture is **pearlite**. It is not a phase but a microstructure made of two phases.

Three boundaries of the austenite field have names that recur in heat treatment: $A_1$ is the eutectoid line at $727^\circ\mathrm{C}$; $A_3$ is the line above which a steel with less than $0.76\%$ carbon is entirely austenite; $A_\text{cm}$ is the corresponding line above $0.76\%$, where the last cementite dissolves.

## The lever rule

In a two-phase region let the alloy contain a mass fraction $c_0$ of carbon, and let the phases contain $c_1 < c_0 < c_2$. Call $W_1$ and $W_2$ the mass fractions of the two phases. All the mass is in one phase or the other, and so is all the carbon:

$$
W_1 + W_2 = 1, \qquad W_1c_1 + W_2c_2 = c_0 .
$$

Put $W_1 = 1 - W_2$ in the second equation: $c_1 + W_2(c_2 - c_1) = c_0$. Hence

$$
W_2 = \frac{c_0 - c_1}{c_2 - c_1}, \qquad W_1 = \frac{c_2 - c_0}{c_2 - c_1} .
$$

The name comes from a balance: $W_1(c_0 - c_1) = W_2(c_2 - c_0)$, as for two weights on a lever pivoted at $c_0$. The fraction of a phase is the arm on the **opposite** side, divided by the whole length.

## Worked example: a 0.40 % carbon steel

Cool this steel slowly from the austenite field. Below $A_3$, near $790^\circ\mathrm{C}$, ferrite starts to form, mostly along the austenite grain boundaries. Ferrite holds almost no carbon, so the remaining austenite becomes richer and follows the $A_3$ line down to $0.76\%$ at $727^\circ\mathrm{C}$.

**Just above $727^\circ\mathrm{C}$** the phases are ferrite ($0.022\%$) and austenite ($0.76\%$):

$$
W_\alpha = \frac{0.76 - 0.40}{0.76 - 0.022} = 0.488, \qquad W_\gamma = \frac{0.40 - 0.022}{0.76 - 0.022} = 0.512 .
$$

This ferrite is called **proeutectoid**, since it formed before the eutectoid reaction. The austenite has exactly the eutectoid composition, so at $727^\circ\mathrm{C}$ all of it becomes pearlite.

**Just below $727^\circ\mathrm{C}$** the microstructure is therefore $49\%$ proeutectoid ferrite and $51\%$ pearlite. The *phases* are ferrite and cementite, and their total amounts come from a longer lever, from $0.022$ to $6.70$:

$$
W_\alpha = \frac{6.70 - 0.40}{6.70 - 0.022} = 0.943, \qquad W_{\mathrm{Fe_3C}} = \frac{0.40 - 0.022}{6.70 - 0.022} = 0.057 .
$$

**Check with a carbon balance.** $0.943\cdot0.022 + 0.057\cdot6.70 = 0.40$, as it must be. The two answers also agree with each other: with one more digit, the total ferrite, $0.9434$, is the proeutectoid part, $0.4878$, plus the ferrite inside the pearlite, $0.4556$.

Repeating the calculation for other steels shows how the structure changes:

| Carbon (wt %) | Proeutectoid phase | Pearlite | Total cementite |
|---|---|---|---|
| $0.40$ | ferrite, $49\%$ | $51\%$ | $5.7\%$ |
| $0.76$ | none | $100\%$ | $11\%$ |
| $1.2$ | cementite, $7.4\%$ | $93\%$ | $18\%$ |

Steels below $0.76\%$ are **hypoeutectoid**, those above **hypereutectoid**. In the second group the $7.4\%$ of proeutectoid cementite tends to form a network along the old austenite grain boundaries. Although it is a small amount, a continuous brittle network gives cracks an easy path.

## Limits and common mistakes

- **Limiting cases of the lever rule.** For $c_0 = c_1$ it gives $W_1 = 1$, and for $c_0 = c_2$ it gives $W_2 = 1$: at the edge of the region one phase is left. A fraction outside the range $0$ to $1$ means that the wrong ends were read.
- **Using the near arm.** An alloy close to the ferrite end is mostly ferrite, so its fraction is the *long* arm, on the far side.
- **Calling pearlite a phase.** The lever rule for phases uses the ends of the tie line. The amount of pearlite is the amount of austenite present just before the reaction.
- **Mass and volume.** The lever rule with wt % gives mass fractions. A micrograph shows areas, which estimate volume fractions. For ferrite and cementite the densities are similar, so the difference is small.
- **Reading rates from the diagram.** It has no time axis and describes slow cooling. Quench the same steel fast enough and the carbon has no time to move: a different structure, martensite, forms. It does not appear on the diagram.
- **Taking cementite as the final state.** Cementite is metastable: given enough time, or some silicon, carbon can separate as graphite instead. In plain steels this is normally so slow that the iron-cementite diagram is the useful one, but in grey cast iron graphite does form.
- **Other elements.** Chromium, nickel, manganese and others shift the lines, so this diagram is a guide for plain carbon steels. Published values of the special points also differ slightly between sources, for instance $0.76$ to $0.80\%$ for the eutectoid.

How fast the reactions go is the subject of [phase transformation kinetics](phase-transformation-kinetics.md), and what is gained by leaving equilibrium on purpose is that of the [heat treatment of steel](heat-treatment-of-steel.md). Added elements that change which phases are stable lead to [stainless steels](stainless-steels.md).
