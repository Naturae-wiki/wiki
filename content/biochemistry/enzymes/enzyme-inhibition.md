---
id: biochemistry/enzymes/enzyme-inhibition
title: "Enzyme inhibition"
summary: "Competitive, uncompetitive, mixed and irreversible inhibition, their effect on the kinetic parameters and how to tell them apart."
prerequisites: [biochemistry/enzymes/michaelis-menten-kinetics]
tags: [enzyme-kinetics, enzyme-inhibition, inhibition-constant, lineweaver-burk]
aliases: [inibizione enzimatica, inibitore competitivo, inibitore irreversibile]
references:
  - title: "Thiazolidine-4-One Derivatives with Variable Modes of Inhibitory Action Against DPP4, a Drug Target with Multiple Activities and Established Role in Diabetes Mellitus Type II"
    author: "Dionysia Amanatidou, Phaedra Eleftheriou, Anthi Petrou, Athina Geronikaki, Theodoros Lialiaris"
    url: "https://doi.org/10.3390/ph18010052"
    license: "CC-BY-4.0"
    note: "Effects of competitive, uncompetitive, non-competitive and mixed inhibitors on K_M and v_max, their dependence on substrate concentration, Lineweaver-Burk plots as the test."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An **inhibitor** is a substance that lowers the rate of an enzymatic reaction by binding to the enzyme. Cells use inhibitors to regulate their chemistry, many drugs and natural toxins are inhibitors, and biochemists use them to learn how an enzyme works.

What an inhibitor does to the rate depends on *which form* of the enzyme it binds. An inhibitor that takes the free enzyme competes with the substrate and can be pushed aside by adding more of it. One that binds only after the substrate has entered cannot. Measuring the rate at several concentrations of substrate therefore reveals how the inhibitor acts.

## One scheme for the reversible cases

Start from the mechanism of [Michaelis-Menten kinetics](michaelis-menten-kinetics.md) and add an inhibitor $\mathrm{I}$ that can bind to the free enzyme, to the complex $\mathrm{ES}$, or to both, without covalent bonds and reversibly:

$$
\mathrm{E + I \rightleftharpoons EI}, \qquad K_\text{ic} = \frac{[\mathrm{E}][\mathrm{I}]}{[\mathrm{EI}]}
$$

$$
\mathrm{ES + I \rightleftharpoons ESI}, \qquad K_\text{iu} = \frac{[\mathrm{ES}][\mathrm{I}]}{[\mathrm{ESI}]}
$$

The two **inhibition constants**, competitive $K_\text{ic}$ and uncompetitive $K_\text{iu}$, are dissociation constants written here as concentrations, in $\mathrm{mol/L}$: the smaller the constant, the tighter the binding. We assume that $\mathrm{EI}$ and $\mathrm{ESI}$ give no product, that the binding of the inhibitor is at equilibrium, and that the inhibitor is in excess over the enzyme, so that $[\mathrm{I}]$ is the concentration added.

The total enzyme is now spread over four forms:

$$
[\mathrm{E}]_\text{T} = [\mathrm{E}]+[\mathrm{EI}]+[\mathrm{ES}]+[\mathrm{ESI}] = \alpha[\mathrm{E}] + \alpha'[\mathrm{ES}]
$$

$$
\alpha = 1+\frac{[\mathrm{I}]}{K_\text{ic}}, \qquad \alpha' = 1+\frac{[\mathrm{I}]}{K_\text{iu}}
$$

The balance between free enzyme and complex is as without inhibitor, $[\mathrm{E}] = K_\text{M}[\mathrm{ES}]/[\mathrm{S}]$. Substituting it, solving for $[\mathrm{ES}]$ and multiplying by $k_\text{cat}$,

$$
v = \frac{v_\text{max}[\mathrm{S}]}{\alpha K_\text{M}+\alpha'[\mathrm{S}]}
$$

Dividing above and below by $\alpha'$ shows that this is still a Michaelis-Menten curve, with apparent parameters

$$
v_\text{max}^\text{app} = \frac{v_\text{max}}{\alpha'}, \qquad K_\text{M}^\text{app} = \frac{\alpha}{\alpha'}K_\text{M}, \qquad \frac{v_\text{max}^\text{app}}{K_\text{M}^\text{app}} = \frac{1}{\alpha}\,\frac{v_\text{max}}{K_\text{M}}
$$

The last two factors have a simple reading. Binding to the free enzyme ($\alpha$) lowers the rate at small $[\mathrm{S}]$, where the free enzyme predominates. Binding to the complex ($\alpha'$) lowers the rate at large $[\mathrm{S}]$, where the complex predominates. With $[\mathrm{I}] = 0$ both factors are one and the original equation returns.

## The types of reversible inhibition

| type | binds to | $v_\text{max}^\text{app}$ | $K_\text{M}^\text{app}$ |
|---|---|---|---|
| competitive | $\mathrm{E}$ only ($\alpha'=1$) | unchanged | increases |
| uncompetitive | $\mathrm{ES}$ only ($\alpha=1$) | decreases | decreases by the same factor |
| mixed | both, with different constants | decreases | increases if $K_\text{ic}<K_\text{iu}$, decreases if $K_\text{ic}>K_\text{iu}$ |
| non-competitive | both, with $K_\text{ic}=K_\text{iu}$ | decreases | unchanged |

**Competitive.** The typical competitive inhibitor resembles the substrate, or the transition state, and occupies the active site. It may also bind elsewhere, as long as substrate and inhibitor cannot be bound at the same time. A large excess of substrate restores the full rate.

**Uncompetitive.** The binding place of the inhibitor exists, or is accessible, only when the substrate is bound. It may seem odd that $K_\text{M}^\text{app}$ falls, as if the enzyme worked better. The inhibitor removes $\mathrm{ES}$ and so pulls the binding equilibrium towards it. This type is more frequent for enzymes with two substrates, where the inhibitor can take the place of the second.

**Mixed.** The inhibitor binds at a place different from that of the substrate, and binding of one changes the affinity for the other. Pure non-competitive inhibition is the special case in which there is no such effect.

## Telling them apart

Taking reciprocals of the rate equation gives

$$
\frac{v_\text{max}}{v} = \alpha' + \alpha\,\frac{K_\text{M}}{[\mathrm{S}]}
$$

In the double reciprocal plot $\alpha'$ is the factor on the intercept and $\alpha$ the factor on the slope. Competitive inhibition gives lines that cross on the vertical axis, uncompetitive inhibition parallel lines, and mixed inhibition lines that cross to the left of the vertical axis. Setting the two expressions equal, with and without inhibitor, locates the crossing point:

$$
\frac{K_\text{M}}{[\mathrm{S}]} = -\frac{\alpha'-1}{\alpha-1} = -\frac{K_\text{ic}}{K_\text{iu}}, \qquad \frac{v_\text{max}}{v} = 1-\frac{K_\text{ic}}{K_\text{iu}}
$$

It does not depend on $[\mathrm{I}]$, so all lines of a series pass through it. It lies above the horizontal axis if $K_\text{ic}<K_\text{iu}$, on it for the non-competitive case, and below it otherwise.

![Double reciprocal plots without inhibitor (solid) and with inhibitor (dashed), computed from the general equation. Competitive: same intercept on the vertical axis, steeper line. Uncompetitive: parallel lines. Mixed, with the smaller constant for the free enzyme: the lines cross to the left of the vertical axis and above the horizontal one.](../../../figures/biochemistry/enzymes/double-reciprocal-plots-of-inhibition.svg)

The plot shows the pattern; the constants are better obtained by fitting the general equation directly to all the rates, measured at several $[\mathrm{S}]$ and several $[\mathrm{I}]$.

## Worked example: one measurement is not enough

An enzyme has $K_\text{M} = 100\unit{\mu mol/L}$ and $v_\text{max} = 1.00\unit{\mu mol\,L^{-1}\,s^{-1}}$. Compare a competitive inhibitor with $K_\text{ic} = 20\unit{\mu mol/L}$ and an uncompetitive one with $K_\text{iu} = 20\unit{\mu mol/L}$, both at $[\mathrm{I}] = 40\unit{\mu mol/L}$. The relevant factor is $1+40/20 = 3$ in both cases. The rates, in $\mathrm{\mu mol\,L^{-1}\,s^{-1}}$, are:

| $[\mathrm{S}]$ | no inhibitor | competitive | uncompetitive |
|---|---|---|---|
| $100\unit{\mu mol/L}$ | $0.50$ | $100/(300+100) = 0.25$ | $100/(100+300) = 0.25$ |
| $1000\unit{\mu mol/L}$ | $0.91$ | $1000/(300+1000) = 0.77$ | $1000/(100+3000) = 0.32$ |

At $[\mathrm{S}] = K_\text{M}$ the two cannot be distinguished. With ten times more substrate the competitive inhibitor has lost most of its effect ($15\%$ inhibition), while the uncompetitive one has gained ($65\%$).

*The reverse problem.* A third inhibitor, at $40\unit{\mu mol/L}$, gives $v_\text{max}^\text{app} = 0.50\unit{\mu mol\,L^{-1}\,s^{-1}}$ and $K_\text{M}^\text{app} = 125\unit{\mu mol/L}$. Then $\alpha' = 1.00/0.50 = 2.0$ and $\alpha = \alpha'\times125/100 = 2.5$. Hence $K_\text{iu} = 40/1.0 = 40\unit{\mu mol/L}$ and $K_\text{ic} = 40/1.5 = 27\unit{\mu mol/L}$: the inhibition is mixed, with preference for the free enzyme.

## The IC50 depends on the experiment

The **IC50** is the concentration of inhibitor that halves the rate under given conditions. Halving $v$ means doubling the denominator, $\alpha K_\text{M}+\alpha'[\mathrm{S}] = 2(K_\text{M}+[\mathrm{S}])$, which gives

$$
\mathrm{IC_{50}} = \frac{K_\text{M}+[\mathrm{S}]}{K_\text{M}/K_\text{ic}+[\mathrm{S}]/K_\text{iu}}
$$

For a competitive inhibitor ($K_\text{iu}\to\infty$) it becomes $K_\text{ic}(1+[\mathrm{S}]/K_\text{M})$. The competitive inhibitor of the example has an IC50 of $40\unit{\mu mol/L}$ at $[\mathrm{S}] = 100\unit{\mu mol/L}$ and of $220\unit{\mu mol/L}$ at $1000\unit{\mu mol/L}$. Values from experiments with different substrate concentrations are therefore not comparable; inhibition constants are.

## Irreversible inhibition

Some inhibitors form a covalent bond with a residue of the enzyme, often the nucleophile of the active site. The enzyme molecule is then lost, or recovers only very slowly. Usually the inhibitor first binds reversibly and then reacts:

$$
\mathrm{E + I \rightleftharpoons EI} \overset{k_\text{inact}}{\longrightarrow} \mathrm{E{-}I}
$$

This has the form of the Michaelis-Menten scheme, with inactivated enzyme in place of product. In the absence of substrate and with $[\mathrm{I}] \gg [\mathrm{E}]_\text{T}$, the active enzyme disappears exponentially, $e^{-k_\text{obs}t}$, with

$$
k_\text{obs} = \frac{k_\text{inact}[\mathrm{I}]}{K_\text{I}+[\mathrm{I}]}
$$

where $k_\text{inact}$, in $\mathrm{s^{-1}}$, is the largest rate constant of inactivation and $K_\text{I}$, in $\mathrm{mol/L}$, the concentration that gives half of it. If $k_\text{inact} = 0.010\unit{s^{-1}}$, $K_\text{I} = 50$ and $[\mathrm{I}] = 25\unit{\mu mol/L}$, then $k_\text{obs} = 0.0033\unit{s^{-1}}$ and half of the enzyme is lost every $208\unit{s}$. Substrate that occupies the same site protects the enzyme: at $[\mathrm{S}] = K_\text{M}$ the constant $K_\text{I}$ is replaced by $2K_\text{I}$, and the half-life rises to $347\unit{s}$.

Two tests reveal this type. The inhibition grows with the time of contact before the measurement, and it remains after the free inhibitor has been removed by dilution or dialysis. A reversible inhibitor that dissociates quickly shows neither effect.

## Common mistakes and limits

- **Judging from $v_\text{max}$ alone.** An irreversible inhibitor that has destroyed half of the enzyme halves $v_\text{max}$ and leaves $K_\text{M}$ unchanged, exactly like a non-competitive one. Dilution and time dependence separate them.
- **"Competitive" as a synonym of "binds in the active site".** The word describes the kinetics, that is, mutual exclusion. Structures tell where the inhibitor sits.
- **Using total for free inhibitor.** If the inhibitor binds so tightly that its concentration is close to that of the enzyme, a good part of it is bound and the formulas above fail.
- **Calling every covalent inhibitor irreversible**, or every slow recovery covalent. Some covalent bonds are reversible, and some non-covalent complexes dissociate over hours.

## Connections

The page extends the balance of enzyme forms used in [Michaelis-Menten kinetics](michaelis-menten-kinetics.md), and strong competitive inhibitors illustrate the binding of the transition state described in [enzyme catalysis](enzyme-catalysis.md). When an inhibitor bound at a distant site changes the shape of a protein with several subunits, the curves can become sigmoidal: see *cooperativity and allosteric regulation*. Inhibition of an early enzyme by the final product is a common control of metabolic pathways, such as *glycolysis*.
