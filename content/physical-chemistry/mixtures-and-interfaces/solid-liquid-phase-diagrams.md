---
id: physical-chemistry/mixtures-and-interfaces/solid-liquid-phase-diagrams
title: "Solid-liquid phase diagrams"
summary: "Eutectics, solid solutions and compound formation in binary systems, read from temperature-composition diagrams and cooling curves."
prerequisites: [physical-chemistry/mixtures-and-interfaces/liquid-vapour-diagrams-and-distillation]
tags: [phase-diagrams, eutectic, solid-solutions, alloys, thermal-analysis]
aliases: [diagrammi di stato solido-liquido, eutettico, soluzioni solide, curve di raffreddamento]
references:
  - title: "Eutectic system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Eutectic_system"
    license: "CC-BY-SA-4.0"
    note: "Eutectic of salt and water and of silver and copper, solubility limits of the solids, lamellar structure, thermal arrest, peritectic reaction and its slowness."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Salt melts ice, solder flows at a temperature at which neither of its metals would, and a casting of two metals can freeze over a range of a hundred degrees. In all these cases a liquid mixture is in equilibrium with solids. The diagrams that describe them are read like those of [liquid and vapour](liquid-vapour-diagrams-and-distillation.md), with tie lines and the lever rule. What is new is on the solid side. Two liquids or gases often mix completely, while two solids frequently refuse to, because a foreign atom or molecule has to fit into the crystal of the other.

So the shape of the diagram is decided mainly by one question: what do the solids do? They may stay apart, dissolve in each other, or combine into a new compound. These three cases are the subject of the page.

## Variables and phase rule at fixed pressure

Pressure hardly affects condensed phases near atmospheric pressure, so the diagrams are drawn at constant $p$, with temperature $T$ against overall mole fraction. For two components, the phase rule with one variable already used up reads

$$
F' = C-P+1 = 3-P
$$

A single phase has $F'=2$, both temperature and composition; two phases have $F'=1$; three phases have $F'=0$, so they can coexist at a single temperature and with fixed compositions. The line above which everything is liquid is the **liquidus**; the line below which everything is solid is the **solidus**.

## The liquidus when the solids are pure

Suppose that A and B mix in the liquid but not at all in the solid. Along one branch of the liquidus, pure solid A is in equilibrium with a liquid in which its mole fraction is $x_\text{A}$. If the liquid is ideal, equality of the chemical potentials gives

$$
\mu_\text{A}^*(\text{s}) = \mu_\text{A}^*(\text{l}) + RT\ln x_\text{A}
\quad\Rightarrow\quad
\ln x_\text{A} = -\frac{\Delta_\text{fus}G_\text{A}(T)}{RT}
$$

Here $\Delta_\text{fus}G_\text{A}=\mu_\text{A}^*(\text{l})-\mu_\text{A}^*(\text{s})$ is the molar Gibbs energy of fusion, in $\mathrm{J/mol}$. It is zero at the melting point $T_\text{A}$, so the entropy of fusion is $\Delta_\text{fus}H_\text{A}/T_\text{A}$. If enthalpy and entropy of fusion do not vary with temperature, $\Delta_\text{fus}G_\text{A}=\Delta_\text{fus}H_\text{A}\,(1-T/T_\text{A})$ and

$$
\ln x_\text{A} = -\frac{\Delta_\text{fus}H_\text{A}}{R}\left(\frac1T-\frac1{T_\text{A}}\right)
$$

The branch starts at $x_\text{A}=1$, $T=T_\text{A}$ and falls as B is added. For a little B, $\ln x_\text{A}\approx-x_\text{B}$ and $1/T-1/T_\text{A}\approx(T_\text{A}-T)/T_\text{A}^2$, so $T_\text{A}-T\approx RT_\text{A}^2x_\text{B}/\Delta_\text{fus}H_\text{A}$: the ordinary [freezing-point depression](../../thermodynamics/open-and-chemical-systems/colligative-properties.md). The same equation with B in place of A gives the other branch.

## The eutectic point

The two branches cross. At the crossing the liquid is in equilibrium with solid A and solid B at once: three phases, $F'=0$. This is the **eutectic point** E, with temperature $T_\text{E}$. No mixture of A and B has any liquid at equilibrium below $T_\text{E}$, and on removing heat at $T_\text{E}$ the liquid turns into the two solids together:

$$
\text{liquid of composition E} \;\rightleftharpoons\; \mathrm{A(s) + B(s)}
$$

**Example.** Bismuth melts at $271\unit{^\circ C}$ with $\Delta_\text{fus}H=11.0\unit{kJ/mol}$, cadmium at $321\unit{^\circ C}$ with $6.11\unit{kJ/mol}$. Neither dissolves much of the other as a solid. The condition $x_\text{Bi}+x_\text{Cd}=1$ on both branches is satisfied at $T_\text{E}=406\unit{K}=133\unit{^\circ C}$, where $x_\text{Bi}=\exp[-(11000/8.314)(1/406-1/544.6)]=0.436$ and $x_\text{Cd}=0.564$. The left panel of the figure is drawn from these equations.

![Left: diagram of bismuth and cadmium calculated for an ideal liquid and pure solids; solid lines are the liquidus, the dashed line is the eutectic temperature, E is the eutectic point. Right: calculated cooling curves on the same temperature axis, for pure bismuth, for the mixture marked a with 20 percent of cadmium, and for the eutectic mixture. Horizontal parts are thermal arrests.](../../../figures/physical-chemistry/mixtures-and-interfaces/eutectic-diagram-and-cooling-curves.svg)

## Following one mixture as it cools

Take the liquid marked *a*, with overall mole fraction $z=0.20$ of cadmium, and cool it slowly along the dotted line.

1. Above $226\unit{^\circ C}$ it is a single liquid.
2. At $226\unit{^\circ C}$ it meets the liquidus and the first crystals of bismuth appear. The remaining liquid becomes richer in cadmium and follows the liquidus down to the right.
3. At $150\unit{^\circ C}$ the liquid has $x_\text{Cd}=0.502$. The lever rule, with pure bismuth at $x_\text{Cd}=0$, gives the solid fraction $(0.502-0.200)/0.502=0.60$.
4. Just above $T_\text{E}$ the liquid has the eutectic composition, and the solid fraction is $(0.564-0.200)/0.564=0.65$.
5. At $T_\text{E}$ the remaining $35\%$ freezes at constant temperature into both solids.

The microscope shows this history: large crystals of bismuth, formed first, embedded in a fine mixture of bismuth and cadmium formed at the end. Such mixtures often consist of thin alternating layers. The two solids grow side by side, each rejecting the atoms the other needs, which then have to diffuse over a short distance only.

## Cooling curves

Diagrams of this kind are measured by **thermal analysis**: let a melt lose heat at a steady rate and record its temperature. The right panel shows three curves, calculated from the balance of enthalpy for a constant rate of heat loss.

- The **pure** substance cools, stops at its melting point until all has frozen, and cools again. The flat part is a **thermal arrest**. With one component and two phases at fixed pressure, $F'=0$.
- The **mixture a** shows a *change of slope* at the liquidus: freezing bismuth releases heat, so cooling slows down, but the temperature keeps falling because the liquid keeps changing. At $T_\text{E}$ there is an arrest, shorter because only $35\%$ of the material is still liquid.
- The **eutectic mixture** has a single arrest, like a pure substance.

Repeating this for many compositions gives the diagram: the changes of slope trace the liquidus, the arrests mark $T_\text{E}$, and the arrest is longest at the eutectic composition. In practice a melt may cool below its freezing point before crystals form, which leaves a dip at the start of the arrest.

## Solid solutions

If atoms of B can replace atoms of A in the crystal, the solid is a homogeneous mixture of variable composition, a **solid solution**. Copper and nickel are an example: same crystal structure, metallic radii within a few per cent. Now both phases are mixtures. If both are ideal, the first step of the derivation above gains a term for the solid,

$$
\ln\frac{x_\text{A}^\text{l}}{x_\text{A}^\text{s}} = -\frac{\Delta_\text{fus}H_\text{A}}{R}\left(\frac1T-\frac1{T_\text{A}}\right)
$$

and likewise for B. Together with $x_\text{A}+x_\text{B}=1$ in each phase, this fixes both compositions at each temperature. The result is a lens, as for an ideal liquid and its vapour. The solid is richer than the liquid in the component with the higher melting point. For equal amounts of copper and nickel the calculation gives first crystals at $1288\unit{^\circ C}$ with $57\%$ of nickel, and complete freezing at $1262\unit{^\circ C}$.

![Left: copper and nickel, calculated for ideal liquid and solid solutions; the tie line joins a liquid L with equal amounts of the metals to the first solid S. Right: a model system with a compound AB that melts at 380 K without decomposing; it looks like two eutectic diagrams side by side, with eutectic points E1 and E2.](../../../figures/physical-chemistry/mixtures-and-interfaces/solid-solution-and-compound-diagrams.svg)

Following the solidus requires the crystals already formed to change composition by diffusion, which is slow in a solid. In real castings each crystal therefore has a core richer in the high-melting component than its outer part. The same difference in composition is put to use in purification: an impurity that prefers the liquid is carried away when a molten zone is moved slowly along a bar.

Many systems lie between the two extremes: each solid dissolves a limited amount of the other. Silver and copper have a eutectic at $780\unit{^\circ C}$. There the silver-rich solid holds at most $8.8\%$ of copper by mass, and the copper-rich solid at most $8.0\%$ of silver.

## Compounds

A and B may also form a solid compound, such as $\mathrm{AB}$. It appears as a vertical line at its composition, here $x=0.5$, since its composition is fixed.

- If the compound melts into a liquid of its own composition, it is said to melt **congruently**. The liquidus has a maximum there, and the diagram splits into two eutectic diagrams, A with AB and AB with B, as in the right panel. If the compound breaks up in the liquid, the maximum is rounded; adding a little A or B lowers the melting point only slightly.
- If the compound decomposes before melting, it melts **incongruently**: at the **peritectic** temperature it turns into a liquid and a *different* solid. Three phases are present, so this temperature too is fixed, and it gives an arrest. On cooling, the solid formed first must react with the liquid, and the product forms a barrier around it, so the change is often incomplete.

## Comparison with measured values

**Salt and water.** The measured eutectic is at $-21.2\unit{^\circ C}$ with $23.3\%$ of $\mathrm{NaCl}$ by mass. The solid that forms beside ice is a hydrate, $\mathrm{NaCl\cdot2H_2O}$, but the ice branch can still be tested. The composition is $5.20\unit{mol}$ of salt per kilogram of water. Counting two ions for each formula unit, $x_\text{water}=55.5/(55.5+10.4)=0.842$. With $\Delta_\text{fus}H=6.01\unit{kJ/mol}$ the ideal ice branch gives $-16.6\unit{^\circ C}$. The estimate is reasonable but not exact: at this concentration the solution is far from ideal.

**Silver and copper.** With the enthalpies of fusion $11.95$ and $13.01\unit{kJ/mol}$ and pure solids, the calculation predicts a eutectic at $536\unit{^\circ C}$, more than $200\unit{K}$ too low. The atoms of the two metals prefer their own kind also in the liquid, and the solids are not pure. Both effects raise the liquidus.

The equation for the liquidus is only as good as the assumption of an ideal liquid. The phase rule and the lever rule do not depend on it.

## Common mistakes

- **Calling the eutectic a compound.** It is a mixture of two solids, visible under a microscope. It melts sharply because three phases fix the temperature.
- **Taking a sharp melting point as proof of purity.** A eutectic mixture also has one. Adding a little of the suspected pure substance and measuring again settles the matter.
- **Reading the solid's composition on the liquidus.** The liquidus gives the liquid. The solid lies at the other end of the tie line.
- **Applying the lever rule at $T_\text{E}$.** At that temperature three phases coexist and their amounts depend on how much heat has been removed. Use it just above or just below.
- **Assuming equilibrium.** Fast cooling can give other compositions, other solids or a glass.

## Connections

The page extends [liquid-vapour diagrams](liquid-vapour-diagrams-and-distillation.md) and the [Gibbs phase rule](../../thermodynamics/thermodynamic-phase-transitions/gibbs-phase-rule.md) to solids. *Regular solutions* explains why mixtures with unfavourable contacts separate, which is what limits the solubility of one metal in another. *Metallic bonding* and the *crystal structures* of metals help to say which pairs form solid solutions, and the *purification of semiconductors* relies on the different compositions of solid and melt.
