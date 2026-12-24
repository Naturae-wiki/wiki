---
id: physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis
title: "Heterogeneous catalysis"
summary: "Reactions on solid surfaces, the Langmuir-Hinshelwood and Eley-Rideal mechanisms, and the volcano-shaped dependence on binding strength."
prerequisites: [physical-chemistry/mixtures-and-interfaces/adsorption-isotherms, physical-chemistry/chemical-kinetics/catalysis]
tags: [catalysis, surface-chemistry, reaction-mechanisms, langmuir-hinshelwood, sabatier-principle]
aliases: [catalisi eterogenea, meccanismo di Langmuir-Hinshelwood, principio di Sabatier]
references:
  - title: "Chemistry 2e, Catalysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68795/index.cnxml"
    license: "CC-BY-4.0"
    note: "Steps of a surface reaction (adsorption, activation, reaction, desorption), ethene and hydrogen on nickel, platinum and rhodium in catalytic converters."
  - title: "Reactions on surfaces"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Reactions_on_surfaces"
    license: "CC-BY-SA-4.0"
    note: "Assumptions and limiting orders of the one-reactant, Langmuir-Hinshelwood and Eley-Rideal cases. Formulas were not readable."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most of the chemical industry runs on solids that are not consumed. Gases flow over a metal or an oxide, react on its surface and leave as products, while the solid stays in the reactor for months or years. When the catalyst is in a different phase from the reactants, the catalysis is **heterogeneous**. Its great practical advantage is that nothing has to be separated afterwards.

The picture to keep in mind is a workbench with a limited number of places. Reactants must first find a place, then meet the right partner, and the product must clear the bench. If the reactants hold on too weakly the bench is empty; if anything holds on too tightly the bench is blocked. Much of the subject follows from this: rates that fall when more reactant is added, catalysts that are poisoned by traces, and metals of intermediate character that work best.

## The steps on a surface

A catalysed reaction on a solid passes through five stages.

1. The reactants diffuse to the surface, often into narrow pores.
2. They are adsorbed. In [chemisorption](adsorption-isotherms.md) bonds inside the molecule are weakened or broken: this is where the catalyst does its work.
3. The adsorbed species react, possibly after moving along the surface.
4. The products are desorbed, which frees the sites.
5. The products diffuse away.

The hydrogenation of ethene on nickel shows them clearly. Hydrogen is held as separate atoms; ethene binds through the electrons of its $\pi$ bond; hydrogen atoms move across the metal and add to the carbon atoms one after the other; ethane, which binds weakly, leaves.

$$
\mathrm{C_2H_4(g) + H_2(g) \rightarrow C_2H_6(g)}
$$

Breaking the $\mathrm{H{-}H}$ bond in the gas would need over $430\unit{kJ/mol}$. On the metal the new bonds between hydrogen and nickel are formed while the old one breaks, so there is no such cost to pay at once. As for [every catalyst](../chemical-kinetics/catalysis.md), the equilibrium constant is not changed.

If diffusion is fast and adsorption stays near equilibrium, step 3 controls the rate. Then the rate law follows from the coverages. The rate $v$ is best referred to the sites: with $N_\text{s}$ the amount of active sites, $v/N_\text{s}$ is the turnover frequency, in $\mathrm{s^{-1}}$.

## One reactant

Let A be adsorbed and transformed in a step of constant $k$, in $\mathrm{s^{-1}}$. The turnover frequency is $k\theta_\text{A}$, and with the Langmuir isotherm

$$
\frac{v}{N_\text{s}}=\frac{kK_\text{A}p_\text{A}}{1+K_\text{A}p_\text{A}}
$$

where $K_\text{A}$, in $\mathrm{bar^{-1}}$, is the adsorption constant and $p_\text{A}$ the pressure. At low pressure the reaction is of first order in A, with constant $kK_\text{A}$; at high pressure it is of zero order, since every site is busy. The *same* mechanism thus gives different orders in different conditions.

The temperature dependence changes too. Define the apparent activation energy as $E_\text{app}=RT^2\,\dd\ln v/\dd T$ at constant pressure. At high pressure it is the activation energy $E_\text{a}$ of the surface step. At low pressure $v\propto kK_\text{A}$, and since $\dd\ln K_\text{A}/\dd T=\Delta_\text{ads}H/RT^2$,

$$
E_\text{app}=E_\text{a}+\Delta_\text{ads}H
$$

With $E_\text{a}=100$ and $\Delta_\text{ads}H=-60\unit{kJ/mol}$, one measures $100\unit{kJ/mol}$ on a full surface and only $40\unit{kJ/mol}$ on a nearly empty one. The surface step has not become easier: heating speeds it up but also drives A off the surface.

## Two reactants: Langmuir-Hinshelwood

In the **Langmuir-Hinshelwood** mechanism both reactants are adsorbed, on sites of the same kind, and react when they are neighbours:

$$
\mathrm{A + {*} \rightleftharpoons A{*}},\qquad \mathrm{B + {*} \rightleftharpoons B{*}},\qquad \mathrm{A{*} + B{*} \rightarrow P + 2{*}}
$$

The star is an empty site, and the last step is taken to be slow. For random occupation the chance that A and B are neighbours is proportional to $\theta_\text{A}\theta_\text{B}$. Inserting the coverages for competitive adsorption gives

$$
\frac{v}{N_\text{s}}=k\,\theta_\text{A}\theta_\text{B}=\frac{k\,K_\text{A}p_\text{A}\,K_\text{B}p_\text{B}}{(1+K_\text{A}p_\text{A}+K_\text{B}p_\text{B})^2}
$$

The square in the denominator is the signature: the reaction needs *two* sites. Write $a=K_\text{A}p_\text{A}$ and $b=K_\text{B}p_\text{B}$. At fixed $b$ the rate varies as $a/(1+a+b)^2$, whose derivative has the sign of $(1+a+b)-2a=1+b-a$. It therefore has a maximum at

$$
K_\text{A}p_\text{A}=1+K_\text{B}p_\text{B}
$$

and falls beyond it. When A is held much more strongly than B, the rate becomes $k\,b/a$: order $-1$ in A. Adding reactant slows the reaction, because A crowds out its partner.

**Example.** Take $K_\text{A}=2.0\unit{bar^{-1}}$, $K_\text{B}=0.50\unit{bar^{-1}}$ and $p_\text{B}=1.0\unit{bar}$. The best pressure of A is $(1+0.50)/2.0=0.75\unit{bar}$, where $\theta_\text{A}\theta_\text{B}=1.5\times0.50/3.0^2=0.083$. At $5.0\unit{bar}$ it is $10\times0.50/11.5^2=0.038$, less than half as much.

![Left: rate against the adsorption constant of A times its pressure. With both reactants adsorbed (solid, for B with a product of 1) the rate passes through a maximum at 2; with only A adsorbed (dashed) it levels off. Each curve is divided by its largest value. Right: turnover frequency of a model two-step cycle at 500 K against the Gibbs energy of adsorption, a volcano with its top at minus 30 kJ/mol.](../../../figures/physical-chemistry/mixtures-and-interfaces/surface-rate-laws-and-volcano.svg)

An important case is the oxidation of carbon monoxide on platinum metals, as in the exhaust converters of cars:

$$
\mathrm{2CO(g) + O_2(g) \rightarrow 2CO_2(g)}
$$

Oxygen splits into atoms and needs a pair of empty sites; carbon monoxide needs one and is held strongly. On a cold metal it covers the surface, oxygen finds no room, and the rate decreases as the pressure of $\mathrm{CO}$ rises. Only when the metal is hot enough for $\mathrm{CO}$ to leave does the reaction start in earnest. This is one reason why a converter works poorly in the first minute after a cold start.

## Two reactants: Eley-Rideal

In the **Eley-Rideal** mechanism only one reactant is adsorbed, and the other strikes it from the gas:

$$
\mathrm{A{*} + B(g) \rightarrow P + {*}},\qquad
\frac{v}{N_\text{s}}=k\,p_\text{B}\,\theta_\text{A}=\frac{k\,p_\text{B}\,K_\text{A}p_\text{A}}{1+K_\text{A}p_\text{A}}
$$

Here $k$ is in $\mathrm{bar^{-1}\,s^{-1}}$, and B is assumed not to occupy sites. There is no maximum: with more A the surface fills and the rate levels off. The order in B is one at all pressures.

A falling rate at high $p_\text{A}$ therefore argues against this simple form of Eley-Rideal and for competition. The opposite conclusion is not safe: a Langmuir-Hinshelwood reaction in which A is weakly held, or in which A and B use different kinds of site, need not show a maximum in the range studied. Most surface reactions with known mechanism are of the Langmuir-Hinshelwood type. A direct reaction with a molecule from the gas has only the short time of one collision to happen; clear cases involve very reactive partners, such as free atoms.

## The best catalyst binds neither too weakly nor too strongly

The **Sabatier principle** says that a good catalyst binds the key intermediate with intermediate strength. A small model makes it quantitative. Let the cycle have two steps, with fixed overall Gibbs energy $\Delta_rG=\Delta G_1+\Delta G_2$:

$$
\mathrm{A + {*} \rightarrow A{*}}\quad(\Delta G_1),\qquad \mathrm{A{*} \rightarrow P + {*}}\quad(\Delta G_2)
$$

The gases do not depend on the metal, so choosing the catalyst changes only the Gibbs energy of adsorption $\Delta G_1$. What is gained in the first step is lost in the second. In families of similar reactions the barriers follow the Gibbs energies of the steps approximately along straight lines. With a slope of $\tfrac12$ and the same intrinsic barrier $G_0$ for both,

$$
\Delta^\ddagger G_1=G_0+\tfrac12\Delta G_1,\qquad \Delta^\ddagger G_2=G_0+\tfrac12(\Delta_rG-\Delta G_1)
$$

Stronger binding (more negative $\Delta G_1$) lowers the first barrier and raises the second by the same amount. The higher barrier limits the cycle, and it is smallest when the two are equal, that is for $\Delta G_1=\tfrac12\Delta_rG$. Plotted against $\Delta G_1$, the logarithm of the rate rises along one line and falls along another: a **volcano plot**.

The right panel is calculated for $G_0=100\unit{kJ/mol}$ and $\Delta_rG=-60\unit{kJ/mol}$ at $500\unit{K}$, with reverse steps included. The top is at $-30\unit{kJ/mol}$ with a turnover frequency of $6.9\times10^3\unit{s^{-1}}$, and there half of the sites are occupied. Weaken the binding by $30\unit{kJ/mol}$ and it falls to $3.7\times10^2\unit{s^{-1}}$ on a nearly empty surface; strengthen it by the same amount and the loss is equal, on a surface nearly full. Far from the top, each $10\unit{kJ/mol}$ costs a factor $e^{5/RT}=3.3$.

The model also explains why alloys are made: mixing a metal that binds too strongly with one that binds too weakly may move the energy toward the top. In real reactions several intermediates bind through the same atom, so their energies cannot be adjusted one by one, and this sets a ceiling to what a simple surface can do.

## Real catalysts

- **Dispersion.** Only surface atoms count. A platinum sphere of diameter $d$ has a surface of $6/d$ per unit volume. With $0.0151\unit{nm^3}$ of metal per atom and about $0.080\unit{nm^2}$ of surface per atom, at $d=3.0\unit{nm}$ the fraction of atoms at the surface is $6\times0.0151/(3.0\times0.080)=0.38$; at $30\unit{nm}$ it is ten times smaller. For this reason expensive metals are spread as nanometre particles over a porous oxide, the **support**, which also keeps them from merging.
- **Active sites.** Steps, edges and corners of the crystals may be far more active than flat faces. A rate divided by all surface atoms is then an average.
- **Poisons.** A substance that is held strongly, such as a sulfur compound on many metals, blocks sites in proportion far greater than its amount.
- **Transport.** In a fast reaction the gas may be used up before it reaches the inner pores. The measured rate then reflects diffusion as well as chemistry.

## Common mistakes

- **"The more strongly it adsorbs, the better the catalyst."** Strong binding helps the first step and hinders the last.
- **Reading a mechanism from one rate law.** Different mechanisms can give the same law over a limited range; orders must be measured over wide ranges, and the surface species observed directly if possible.
- **Treating the order as a constant.** It changes with pressure and temperature as the coverage changes.
- **Forgetting the Langmuir assumptions.** Real sites are not all equal, and adsorbed molecules may repel each other or gather in islands, so that $\theta_\text{A}\theta_\text{B}$ is only an approximation.

## Connections

The page joins [adsorption isotherms](adsorption-isotherms.md) to the ideas of cycle and turnover from [catalysis](../chemical-kinetics/catalysis.md). The industrial syntheses of ammonia and of sulfuric acid, described in *ammonia synthesis* and the *contact process*, choose their temperature between equilibrium and rate on solid catalysts. *Catalytic hydrogenation* in organic chemistry uses the mechanism sketched for ethene. *Electrode kinetics* shows the same volcano for reactions on electrodes.
