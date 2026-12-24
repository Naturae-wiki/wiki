---
id: physical-chemistry/chemical-kinetics/catalysis
title: "Catalysis"
summary: "How a catalyst opens a path with a lower barrier without changing the equilibrium, with catalytic cycles, turnover and acid-base catalysis."
prerequisites: [physical-chemistry/chemical-kinetics/transition-state-theory]
tags: [chemical-kinetics, catalysis, catalytic-cycle, turnover-frequency, acid-base-catalysis]
aliases: [catalisi, catalizzatore, catalisi acido-base]
references:
  - title: "Chemistry 2e, Catalysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68795/index.cnxml"
    license: "CC-BY-4.0"
    note: "Catalyst as an alternative mechanism with a lower barrier and unchanged end points, chlorine cycle for ozone, homogeneous and heterogeneous catalysts."
  - title: "Acid catalysis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Acid_catalysis"
    license: "CC-BY-SA-4.0"
    note: "Difference between specific and general acid catalysis and the test with buffers at constant pH."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A reaction can be allowed by thermodynamics and still not happen on any useful time scale, because the barrier between reactants and products is too high. Heating helps, but it also speeds up unwanted reactions and shifts the equilibrium. A **catalyst** offers another way: it takes part in the reaction, opens a different path with a lower barrier, and comes out unchanged at the end, ready to do it again.

The picture to keep in mind is a mountain range between two valleys. The catalyst does not push travellers harder and does not lower the mountain. It opens another pass. The old pass is still there; few use it, because the new one is easier.

## A new path between the same end points

By [transition state theory](transition-state-theory.md), the rate constant of a step with Gibbs energy of activation $\Delta^\ddagger G^\circ$, in $\mathrm{J/mol}$, is

$$
k = \frac{k_\text{B}T}{h}\,(c^\circ)^{1-n}\,e^{-\Delta^\ddagger G^\circ/RT}
$$

where $n$ is the molecularity, $c^\circ = 1\unit{mol/L}$, and the transmission coefficient has been set to one. Let the uncatalysed reaction $\mathrm{S \rightarrow P}$ have rate constant $k_0$, in $\mathrm{s^{-1}}$, and the path through the catalyst $\mathrm{X}$ have a rate $k_\text{cat}[\mathrm{X}][\mathrm{S}]$, with $k_\text{cat}$ in $\mathrm{L\,mol^{-1}\,s^{-1}}$. Both paths are open, so their rates add:

$$
v = \left(k_0 + k_\text{cat}[\mathrm{X}]\right)[\mathrm{S}]
$$

**Example.** At $298.15\unit{K}$ take barriers of $100\unit{kJ/mol}$ without and $75\unit{kJ/mol}$ with the catalyst. The equation gives $k_0 = 1.9\times10^{-5}\unit{s^{-1}}$ and $k_\text{cat} = 0.45\unit{L\,mol^{-1}\,s^{-1}}$. With only $1.0\times10^{-3}\unit{mol/L}$ of catalyst, $k_\text{cat}[\mathrm{X}] = 4.5\times10^{-4}\unit{s^{-1}}$, about $24$ times $k_0$. The half-life drops from $10.2$ hours to $25$ minutes. The comparison of two barriers alone is not enough: the first path does not depend on $[\mathrm{X}]$ and the second does, so at concentrations below $k_0/k_\text{cat} = 4\times10^{-5}\unit{mol/L}$ this catalyst would be the minor route.

The catalysed path usually has more steps than the uncatalysed one, each with its own transition state, as in the left panel of the figure. What matters is not the number of barriers but how high the system must climb, from the most stable species that comes before to the highest transition state that follows. For this reason an intermediate that is *too* stable is harmful. If the intermediate in the figure lay $15\unit{kJ/mol}$ below the reactants, instead of above, the climb to the second transition state would be $90$ instead of $75\unit{kJ/mol}$: the catalyst would be trapped in its own complex.

![Left: standard Gibbs energy along an uncatalysed path (dashed, one barrier of 100 kJ/mol) and a catalysed path (solid, two lower barriers, the highest at 75 kJ/mol), which start and end at the same levels. Right: logarithm of the rate constant against pH for a reaction catalysed by acid and by base; the dotted and dashed lines are the three separate contributions.](../../../figures/physical-chemistry/chemical-kinetics/catalysed-path-and-ph-rate-profile.svg)

## Why the equilibrium does not move

The overall equation is the same with and without the catalyst, since what is consumed in one step is returned in another. So $\Delta_rG^\circ$ is the same, and with it the equilibrium constant $K = e^{-\Delta_rG^\circ/RT}$.

The kinetic argument says more. At equilibrium each path is balanced on its own: its forward rate equals its reverse rate. For the catalysed path, with $k_{-\text{cat}}$ the constant of the reverse reaction,

$$
\frac{k_\text{cat}[\mathrm{X}]}{k_{-\text{cat}}[\mathrm{X}]} = \frac{k_0}{k_{-0}} = K
$$

The concentration of the catalyst cancels. A catalyst therefore speeds up a reaction and its reverse by the same factor. With $\Delta_rG^\circ = -20\unit{kJ/mol}$ in the example above, $K = 3.2\times10^3$; both $k_0$ and its reverse, $5.9\times10^{-9}\unit{s^{-1}}$, are multiplied by $1+24$ when the catalyst is added.

If a catalyst could shift an equilibrium, inserting and removing it would make the mixture go back and forth and deliver work at constant temperature with nothing consumed, against the second law. One reservation: this holds for a catalyst in a small amount. A substance added in an amount comparable to the reactants, and which binds one of them strongly, does change the composition, but then it is a reactant.

What a catalyst can change is **selectivity**. If a reactant can give two products by two paths, speeding up one of them changes which product is formed, for as long as the mixture is far from equilibrium.

## Catalytic cycles

Because the catalyst returns, its reactions form a closed loop. A cycle that matters in the upper atmosphere is the destruction of ozone by chlorine atoms:

$$
\mathrm{Cl + O_3 \rightarrow ClO + O_2}, \qquad \mathrm{ClO + O \rightarrow Cl + O_2}
$$

$$
\text{sum:}\quad \mathrm{O_3 + O \rightarrow 2O_2}
$$

The chlorine atom enters the first step and leaves the second, so it cancels from the sum: it is the catalyst. $\mathrm{ClO}$ is made and then consumed: it is an intermediate, or equally well the other form of the catalyst. One atom can go round the loop thousands of times before some side reaction removes it.

**The rate of a cycle.** Write the loop in general as $\mathrm{X + A \rightarrow X'}$ with constant $k_1$ and $\mathrm{X' + B \rightarrow X + P}$ with constant $k_2$, omitting other products. The total amount of catalyst is fixed, $c_\mathrm{X} = [\mathrm{X}]+[\mathrm{X'}]$. When the loop runs steadily, both steps have the same rate, otherwise one form would pile up:

$$
k_1[\mathrm{A}][\mathrm{X}] = k_2[\mathrm{B}][\mathrm{X'}] = v
$$

Then $[\mathrm{X}] = v/(k_1[\mathrm{A}])$ and $[\mathrm{X'}] = v/(k_2[\mathrm{B}])$. Adding them gives $c_\mathrm{X}$, and

$$
\frac{v}{c_\mathrm{X}} = \left(\frac1{k_1[\mathrm{A}]}+\frac1{k_2[\mathrm{B}]}\right)^{-1}
$$

The two terms are the average times spent waiting in each form, and their sum is the time for one lap. If $k_1[\mathrm{A}] = 200\unit{s^{-1}}$ and $k_2[\mathrm{B}] = 5\unit{s^{-1}}$, a lap takes $0.005+0.200 = 0.205\unit{s}$, and there are $4.9$ laps per second. Of the catalyst, $98\%$ is present as $\mathrm{X'}$, waiting for the slow step. The form that accumulates is called the **resting state**. Doubling $[\mathrm{B}]$ almost doubles the rate, while doubling $[\mathrm{A}]$ raises it by about $1\%$.

## Turnover number and turnover frequency

The quantity $v/c_\mathrm{X}$ is the **turnover frequency** (TOF), the number of cycles per catalyst molecule, or per active site, per unit time, in $\mathrm{s^{-1}}$. The **turnover number** (TON), as the word is used in chemical catalysis, is the total number of cycles completed, amount of product divided by amount of catalyst. (In work on enzymes the same words often denote the maximum turnover *frequency*, so check the units.)

If $2.0\times10^{-5}\unit{mol}$ of catalyst makes $0.040\unit{mol}$ of product in $2.0$ hours, then $\text{TON} = 2000$ and the average $\text{TOF} = 2000/7200\unit{s} = 0.28\unit{s^{-1}}$. The first number tells how durable the catalyst is, the second how fast. The ideal catalyst is returned unchanged for ever; real ones are poisoned by impurities, decompose or clump together, so the TON is finite.

## Acid and base catalysis

A proton is the simplest catalyst. Attached to an oxygen or nitrogen atom of a molecule, it draws electrons and makes nearby bonds easier to break or carbon atoms easier to attack; it is given back at the end. A base can act in the complementary way, by removing a proton. In water the observed first-order rate constant often has the form

$$
k = k_0 + k_\mathrm{H}[\mathrm{H_3O^+}] + k_\mathrm{OH}[\mathrm{OH^-}]
$$

The right panel of the figure plots it for $k_0 = 10^{-8}\unit{s^{-1}}$, $k_\mathrm{H} = 10^{-3}$ and $k_\mathrm{OH} = 1\unit{L\,mol^{-1}\,s^{-1}}$, illustrative values. Taking logarithms, the acid term is a line of slope $-1$ against pH, because $\log(k_\mathrm{H}[\mathrm{H_3O^+}]) = \log k_\mathrm{H}-\mathrm{pH}$; the base term has slope $+1$; the uncatalysed term is flat. The curve follows whichever is largest. The slope of a measured profile thus shows which catalyst acts in each range of pH.

There are two ways in which acids can work.

- **Specific acid catalysis.** The substrate is protonated in a fast equilibrium, and the protonated form reacts slowly. If $K_\text{a}$ is the acid constant of $\mathrm{SH^+}$ and little of it is present, $[\mathrm{SH^+}] = [\mathrm{S}][\mathrm{H_3O^+}]/(K_\text{a}c^\circ)$, and the rate $k_2[\mathrm{SH^+}]$ depends on the pH alone, whichever acid was used to set it.
- **General acid catalysis.** The proton is transferred during the slow step itself. Then every acid $\mathrm{HA}$ in the solution contributes its own term $k_\mathrm{HA}[\mathrm{HA}]$, usually larger for stronger acids.

An experiment separates them: increase the concentration of a buffer while keeping its ratio of acid to base, and so the pH, fixed. If the rate rises, the catalysis is general; if it stays the same, it is specific.

## Common mistakes

- **"A catalyst does not take part in the reaction."** It takes part in every cycle, and usually appears in the rate law.
- **"It lowers the activation energy of the reaction."** The barrier of the original path is untouched. The catalyst adds a path whose barrier is lower.
- **"It increases the yield at equilibrium."** It brings equilibrium sooner. A higher yield after a fixed time shows that the uncatalysed mixture had not yet reached equilibrium.
- **"It makes impossible reactions possible."** If $\Delta_rG > 0$ for the mixture at hand, no catalyst drives the reaction forward.
- **Confusing a catalyst with an intermediate.** A catalyst is there at the start; an intermediate is formed along the way.

## Connections

The page applies [transition state theory](transition-state-theory.md) to reactions with more than one path and uses the idea of a mechanism from [elementary reactions and mechanisms](elementary-reactions-and-mechanisms.md). Here the catalyst is in the same phase as the reactants (**homogeneous** catalysis) or its phase does not matter. Reactions on solid surfaces have their own page, *heterogeneous catalysis*. *Enzyme catalysis* treats the catalysts of living cells, *homogeneous catalysis* the cycles of metal complexes, and *asymmetric synthesis* the use of selectivity between mirror-image products.
