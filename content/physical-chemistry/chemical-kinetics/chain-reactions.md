---
id: physical-chemistry/chemical-kinetics/chain-reactions
title: "Chain reactions"
summary: "Initiation, propagation, branching and termination by radicals, the rate law of hydrogen and bromine, and the origin of explosion limits."
prerequisites: [physical-chemistry/chemical-kinetics/steady-state-approximation]
tags: [chemical-kinetics, chain-reactions, radicals, reaction-mechanisms, explosion-limits]
aliases: [reazioni a catena, reazioni radicaliche a catena, limiti di esplosione]
references:
  - title: "Chain reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chain_reaction"
    license: "CC-BY-SA-4.0"
    note: "Types of step, the five steps for H2 + Br2, history from Bodenstein to Semyonov and Hinshelwood, 10^6 HCl per photon, branching steps of H2 + O2, chain length."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation and entropies of H, Br, Br2 and HBr in the gas phase, used for the reaction enthalpies of the steps and for the amount of Br atoms."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Shine a little light on a mixture of hydrogen and chlorine and up to a million molecules of hydrogen chloride can form for each photon absorbed. One photon can split one chlorine molecule, so something must multiply its effect. The explanation, reached between 1913 and 1918 by Max Bodenstein and Walther Nernst, is a relay race. The photon makes an atom; the atom attacks a molecule and makes a product *and another atom*; that atom attacks in its turn. The reactive particle is used and handed on, again and again, until some accident removes it.

A reaction that works this way is a **chain reaction**, and the particles that are handed on, usually atoms or *radicals* with an unpaired electron, are its **chain carriers**. Very few carriers convert a great deal of matter. If each carrier leaves exactly one successor, the reaction can run steadily. If it leaves more than one, the number of carriers multiplies, and the mixture explodes.

## The kinds of step

- **Initiation** creates carriers from ordinary molecules, by heat or by light.
- **Propagation** consumes one carrier and makes one: $\mathrm{Br + H_2 \rightarrow HBr + H}$.
- **Branching** consumes one carrier and makes more than one: $\mathrm{H + O_2 \rightarrow OH + O}$.
- **Inhibition** (or retardation) consumes a product and gives back a reactant, while the number of carriers stays the same.
- **Termination** destroys carriers, by recombination of two of them or by capture at the walls.

The **chain length** is the number of times the propagation cycle runs for each carrier-forming event: the rate of the overall reaction divided by the rate of initiation. It is a kinetic average, not the length of a molecule.

## Hydrogen and bromine: the mechanism

The gas reaction $\mathrm{H_2 + Br_2 \rightarrow 2HBr}$ is explained by five steps:

$$
\begin{aligned}
(1)\quad & \mathrm{Br_2 + M} \rightarrow \mathrm{2Br + M} & \Delta_rH^\circ &= +192.9\unit{kJ/mol}\\
(2)\quad & \mathrm{Br + H_2} \rightarrow \mathrm{HBr + H} & &+69.8\\
(3)\quad & \mathrm{H + Br_2} \rightarrow \mathrm{HBr + Br} & &-173.3\\
(4)\quad & \mathrm{H + HBr} \rightarrow \mathrm{H_2 + Br} & &-69.8\\
(5)\quad & \mathrm{2Br + M} \rightarrow \mathrm{Br_2 + M} & &-192.9
\end{aligned}
$$

$\mathrm{M}$ is any molecule: it supplies the energy in step 1 and removes it in step 5. Step 4 is the reverse of 2, and step 5 of 1. The enthalpies, at $298\unit{K}$, come from tabulated enthalpies of formation. Steps 2 and 3 add up to the overall reaction, with $-103.5\unit{kJ/mol}$, and return the bromine atom.

The table also explains which steps are missing. Starting the chain by splitting $\mathrm{H_2}$ would cost $436\unit{kJ/mol}$, so bromine does it. The reaction $\mathrm{Br + HBr \rightarrow Br_2 + H}$, the reverse of step 3, is endothermic by $173\unit{kJ/mol}$ and too slow to matter. Hydrogen atoms react so fast that very few are present, so termination through $\mathrm{H + H}$ or $\mathrm{H + Br}$ is negligible.

![Left: the chain cycle of hydrogen and bromine; bromine and hydrogen atoms are turned into each other by steps 2 and 3, each giving HBr, while step 4 (dashed) runs back and steps 1 and 5 make and remove bromine atoms. Right: model explosion limits; inside the shaded region branching beats termination. The lower limit is dashed, the upper one solid.](../../../figures/physical-chemistry/chemical-kinetics/chain-cycle-and-explosion-peninsula.svg)

## Derivation of the rate law

Let $k_1,\dots,k_5$ be the rate constants, with the rate of step 5 written $k_5[\mathrm{Br}]^2[\mathrm{M}]$; it removes two atoms, as step 1 makes two. The product obeys

$$
\frac{\dd[\mathrm{HBr}]}{\dd t} = k_2[\mathrm{Br}][\mathrm{H_2}]+k_3[\mathrm{H}][\mathrm{Br_2}]-k_4[\mathrm{H}][\mathrm{HBr}]
$$

Apply the [steady state](steady-state-approximation.md) to both carriers:

$$
\mathrm{H}:\quad k_2[\mathrm{Br}][\mathrm{H_2}]-k_3[\mathrm{H}][\mathrm{Br_2}]-k_4[\mathrm{H}][\mathrm{HBr}] = 0
$$

$$
\mathrm{Br}:\quad 2k_1[\mathrm{Br_2}][\mathrm{M}]-k_2[\mathrm{Br}][\mathrm{H_2}]+k_3[\mathrm{H}][\mathrm{Br_2}]+k_4[\mathrm{H}][\mathrm{HBr}]-2k_5[\mathrm{Br}]^2[\mathrm{M}] = 0
$$

Add them. All the propagation terms cancel, because those steps do not change the number of carriers. What is left says that carriers are made as fast as they are destroyed:

$$
k_1[\mathrm{Br_2}][\mathrm{M}] = k_5[\mathrm{Br}]^2[\mathrm{M}]\quad\Rightarrow\quad [\mathrm{Br}] = \sqrt{\frac{k_1}{k_5}}\,[\mathrm{Br_2}]^{1/2}
$$

The first equation gives the hydrogen atoms:

$$
[\mathrm{H}] = \frac{k_2[\mathrm{Br}][\mathrm{H_2}]}{k_3[\mathrm{Br_2}]+k_4[\mathrm{HBr}]}
$$

By the same equation, the first and third terms of $\dd[\mathrm{HBr}]/\dd t$ add up to $k_3[\mathrm{H}][\mathrm{Br_2}]$, so the rate is $2k_3[\mathrm{H}][\mathrm{Br_2}]$. Substituting and dividing by $k_3$,

$$
\frac{\dd[\mathrm{HBr}]}{\dd t} = \frac{2k_2\sqrt{k_1/k_5}\;[\mathrm{H_2}][\mathrm{Br_2}]^{3/2}}{[\mathrm{Br_2}]+(k_4/k_3)[\mathrm{HBr}]}
$$

This is the form of the law that Bodenstein's measurements had shown before any mechanism was known. Its features can be read from the steps.

- **Order one half.** At the start, with no $\mathrm{HBr}$, the rate is $2k_2\sqrt{k_1/k_5}\,[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}$, of overall order $3/2$. The square root is the mark of carriers that are made and destroyed in pairs.
- **Inhibition by the product.** $\mathrm{HBr}$ in the denominator competes with $\mathrm{Br_2}$ for hydrogen atoms. An added inert gas would not do this, and in fact $[\mathrm{M}]$ has cancelled.
- **No simple order** once product has built up.

## Worked example: how few atoms do the work

How many bromine atoms are there at $500\unit{K}$ in bromine vapour at $0.50\unit{bar}$? Since $[\mathrm{Br}]$ has its equilibrium value, thermodynamics is enough. For $\mathrm{Br_2 \rightleftharpoons 2Br}$, $\Delta_rH^\circ = 192.9\unit{kJ/mol}$ and $\Delta_rS^\circ = 2(175.0)-245.5 = 104.5\unit{J\,mol^{-1}\,K^{-1}}$, both taken as constant:

$$
\Delta_rG^\circ = 192.9-500\times0.1045 = 140.6\unit{kJ/mol},\qquad K = e^{-140\,600/(8.314\times500)} = 2.1\times10^{-15}
$$

$$
\frac{p_\mathrm{Br}}{p^\circ} = \sqrt{K\times0.50} = 3.2\times10^{-8}
$$

There is about one atom for every $1.6\times10^{7}$ molecules of $\mathrm{Br_2}$, and yet these atoms carry the reaction.

**Activation energy.** The initial rate constant is proportional to $k_2(k_1/k_5)^{1/2}$, so $E_a = E_2+\tfrac12(E_1-E_5)$. The difference $E_1-E_5$ is close to the enthalpy of dissociation, and its half is $96\unit{kJ/mol}$. Step 2 is endothermic, so $E_2$ is at least about $70\unit{kJ/mol}$. The whole should then be at least about $166\unit{kJ/mol}$. That is less than the $193\unit{kJ/mol}$ needed to break one bromine molecule, because each broken molecule serves many cycles.

## Branching: from steady state to explosion

Hydrogen and oxygen contain a more dangerous cycle:

$$
\mathrm{H + O_2 \rightarrow OH + O},\qquad \mathrm{O + H_2 \rightarrow OH + H},\qquad \mathrm{OH + H_2 \rightarrow H_2O + H}
$$

Taking the third step twice, the sum is $\mathrm{H + O_2 + 3H_2 \rightarrow 2H_2O + 3H}$. One hydrogen atom has become three. If the first step, with constant $k_b$, is the slow one, it adds two carriers each time it occurs. Two processes remove carriers: capture at the walls, with first-order constant $k_w$, and the three-body reaction $\mathrm{H + O_2 + M \rightarrow HO_2 + M}$, with constant $k_t$, which gives the sluggish radical $\mathrm{HO_2}$. With $v_i$ the rate of initiation,

$$
\frac{\dd[\mathrm{H}]}{\dd t} = v_i+\varphi\,[\mathrm{H}],\qquad \varphi = 2k_b[\mathrm{O_2}]-k_w-k_t[\mathrm{O_2}][\mathrm{M}]
$$

If $\varphi<0$ the carriers settle at $[\mathrm{H}] = v_i/|\varphi|$: a slow reaction. If $\varphi>0$ no steady state exists and $[\mathrm{H}]$ grows as $e^{\varphi t}$. With $\varphi = 10^4\unit{s^{-1}}$ a single atom has $10^{16}$ descendants after $\ln(10^{16})/\varphi = 3.7\unit{ms}$. Even the rarest initiation is enough.

**Limits.** Let $c = [\mathrm{M}]$ be the total concentration and $[\mathrm{O_2}] = xc$. Setting $\varphi = 0$ gives $k_txc^2-2k_bxc+k_w = 0$, a quadratic with two roots:

$$
c_\pm = \frac{k_b}{k_t}\left(1\pm\sqrt{1-\frac{k_wk_t}{x\,k_b^2}}\right)
$$

At fixed temperature the gas explodes only *between* two pressures. Below the **first limit** $c_-$, carriers reach the walls before they branch; since diffusion and the state of the surface govern this, the limit shifts with the size and coating of the vessel. Above the **second limit** $c_+$, three-body collisions win, because their rate grows with one more power of the concentration. For weak wall losses $c_+\to2k_b/k_t$, independent of the vessel. The two roots meet where $x k_b^2 = k_wk_t$; below that temperature this mechanism gives no explosion.

The right panel draws this in units of $c_0 = k_b(T_0)/k_t$, with the roots meeting at $T_0 = 700\unit{K}$ and an assumed activation energy of $70\unit{kJ/mol}$ for the branching step, the other constants being fixed. At $800\unit{K}$ it gives $c_- = 0.11\,c_0$ and $c_+ = 8.9\,c_0$. Check the dimensions: $k_b/k_t$ is $\mathrm{(L\,mol^{-1}\,s^{-1})/(L^2\,mol^{-2}\,s^{-1})} = \mathrm{mol/L}$.

At still higher pressure real mixtures explode again, beyond a **third limit**. There $\mathrm{HO_2}$ reacts further before it reaches the walls and produces new carriers, and heat is released faster than it escapes. When self-heating is the cause, one speaks of a **thermal explosion**: hotter gas reacts faster and heats up more. It needs no branching.

## Common mistakes

- **"A chain reaction is an explosion."** Unbranched chains can be slow and steady. Explosion needs $\varphi>0$ or self-heating.
- **Forgetting that termination is second order in carriers** when two must meet. This is where the half powers come from.
- **Expecting more pressure to mean more danger.** Raising the pressure through the second limit takes the mixture out of the explosive region.
- **Treating the model limits as safety data.** They depend on composition, walls and impurities, which are simplified here.
- **Using the steady state when $\varphi>0$.** It would give a negative concentration, a sign that the assumption has failed.

## Connections

The page applies the [steady-state approximation](steady-state-approximation.md) to radicals and shows where it breaks down. The three-body steps come from the same energy balance as in *unimolecular reactions*. Chains without branching explain the *radical halogenation* of alkanes and the growth of polymers. Light as an initiator leads to the *quantum yield*, which can exceed one because of chains. Growth of an intermediate through its own reactions returns, in a milder form, in *oscillating reactions*. Nikolay Semyonov and Cyril Hinshelwood, who worked out the theory of branched chains, shared the Nobel Prize in Chemistry of 1956.
