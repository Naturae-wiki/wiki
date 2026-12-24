---
id: biophysics/biophysics/protein-folding
title: "Protein folding"
summary: "How a protein chain finds its native structure, described by energy landscapes and folding kinetics."
prerequisites: [biophysics/biophysics/biomolecules-and-statistical-mechanics]
tags: [biophysics, protein-folding, energy-landscape, two-state-model, folding-kinetics]
aliases: [ripiegamento delle proteine, folding proteico, ripiegamento proteico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Protein folding"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Protein_folding"
    license: "CC-BY-SA-4.0"
    note: "Levinthal's estimate, folding times, hydrophobic effect, funnel and minimal frustration, chevron plots, chaperones, misfolding diseases."
  - title: "Is Protein Folding a Thermodynamically Unfavorable, Active, Energy-Dependent Process?"
    author: "I. Sorokina, A. R. Mushegian, E. V. Koonin"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8745595/"
    license: "CC-BY-4.0"
    note: "Anfinsen's experiments, marginal stability of proteins, chaperones; also the source of the dissenting view that folding in cells is actively driven."
---

A protein leaves the ribosome as a floppy chain and, in many cases, crumples within milliseconds into one definite shape on which its function depends. Nothing outside the chain shows it the way. The puzzle has two halves. *Why is that shape stable?* is a question about free energy. *How is it found so fast?* is a question about the paths through an enormous space of shapes. This page treats both, using the two-state statistics introduced with [biomolecules and statistical mechanics](biomolecules-and-statistical-mechanics.md).

## The sequence contains the structure

Christian Anfinsen unfolded the enzyme ribonuclease A with chemicals, removed them, and found that it recovered its activity by itself. The conclusion, the **thermodynamic hypothesis**, is that for a small protein in its normal surroundings the native structure is the state of lowest free energy. It is determined by the sequence of amino acids.

The main driving force is the **hydrophobic effect**. Water around an oily side chain is constrained, so burying such side chains in the core of the protein raises the entropy of the water. Hydrogen bonds and close packing add to it. Against them stands the entropy of the chain, which has far more unfolded shapes than folded ones.

## Levinthal's argument

Could the chain find its native shape by trying them all? Suppose a protein has 300 bond angles to set and each has three stable values. There are

$$
3^{300} = 10^{300\log_{10}3} \approx 10^{143}
$$

shapes. Even at $10^{12}$ trials per second the search would last $10^{131}\unit{s}$, while the age of the universe is about $4\times10^{17}\unit{s}$. Real proteins typically need milliseconds. Folding is therefore not a blind search. The argument does not show that folding is mysterious, only that one assumption, that all shapes are equally likely until the right one is hit, is false.

## Thermodynamics: a small difference of large terms

Many small proteins are found almost entirely in one of two states, native (N) or unfolded (U). Let $\Delta G = G_\text{U} - G_\text{N}$ be the molar free energy of unfolding. The Boltzmann weights give

$$
K = \frac{[\mathrm N]}{[\mathrm U]} = e^{\Delta G/RT}, \qquad
P_\text{U} = \frac{1}{1 + e^{\Delta G/RT}} .
$$

To find how $\Delta G$ depends on temperature, write $\Delta G = \Delta H - T\Delta S$. Unfolding exposes oily groups to water, which raises the heat capacity by an amount $\Delta C_p$, taken here as constant. At the melting temperature $T_\text{m}$ both states are equally likely, so $\Delta G = 0$ and $\Delta S(T_\text{m}) = \Delta H_\text{m}/T_\text{m}$. Integrating $\dd(\Delta H) = \Delta C_p\,\dd T$ and $\dd(\Delta S) = \Delta C_p\,\dd T/T$ from $T_\text{m}$,

$$
\Delta H(T) = \Delta H_\text{m} + \Delta C_p(T - T_\text{m}), \qquad
\Delta S(T) = \frac{\Delta H_\text{m}}{T_\text{m}} + \Delta C_p\ln\frac{T}{T_\text{m}},
$$

$$
\Delta G(T) = \Delta H_\text{m}\left(1 - \frac{T}{T_\text{m}}\right) + \Delta C_p\left[T - T_\text{m} - T\ln\frac{T}{T_\text{m}}\right].
$$

*Dimensions:* $\Delta C_p$ in $\mathrm{kJ/(mol\,K)}$ times kelvin gives $\mathrm{kJ/mol}$, like the first term. *Limits:* $\Delta G(T_\text{m}) = 0$, and for $\Delta C_p = 0$ the curve is a straight line. The slope is $-\Delta S(T)$, so the maximum lies where $\Delta S = 0$, at $T_\text{s} = T_\text{m}e^{-\Delta H_\text{m}/(T_\text{m}\Delta C_p)}$. The curvature $-\Delta C_p/T$ is negative: the curve bends down on both sides, and a protein can unfold when it is made too cold as well as too hot.

### Worked example

Chymotrypsin inhibitor 2, a small protein much used in folding studies, has a measured $\Delta G = 29.4\unit{kJ/mol}$ at $25\unit{^\circ C}$ and $\Delta C_p = 3.30\unit{kJ/(mol\,K)}$. With $RT = 2.479\unit{kJ/mol}$ the ratio is $11.9$ and

$$
P_\text{U} \approx e^{-11.9} = 7\times10^{-6}:
$$

about one molecule in 140 000 is unfolded at any instant.

Now use the formula with a similar, invented protein: $T_\text{m} = 350\unit{K}$, $\Delta H_\text{m} = 280\unit{kJ/mol}$ and the same $\Delta C_p$. At $298\unit{K}$, $\Delta H = 108\unit{kJ/mol}$ and $T\Delta S = 80\unit{kJ/mol}$, leaving $\Delta G = 28\unit{kJ/mol}$. The stability is the small difference of two larger numbers, comparable with the energy of a few hydrogen bonds. That is why one mutation can destabilise a protein. The curve peaks at $31\unit{kJ/mol}$ near $275\unit{K}$. Its second zero, near $206\unit{K}$, is far below freezing, so cold unfolding is normally seen only in proteins that have been weakened or are unusually unstable.

![Left, computed free energy per residue against the fraction of native residues at the folding midpoint: with weak coupling, J = 3, there is one minimum at one half, and with strong coupling, J = 5, there are two minima, unfolded and native, separated by a barrier. Right, free energy of unfolding against temperature for the illustrative protein: a downward-bending curve that is positive between cold unfolding near 206 kelvin and heat unfolding at 350 kelvin](../../../figures/biophysics/biophysics/folding-free-energy.svg)

## The energy landscape

Picture the free energy as a surface over all possible shapes. In a **funnel**, shapes closer to the native one have, on average, lower energy: every correct contact is a step downhill and is likely to be kept. The chain need not find the bottom by chance, just as water need not search for the valley. The funnel requires that native contacts be on average better than wrong ones, so that no deep traps lie on the way. This is the **principle of minimal frustration**, and evolution has selected sequences that satisfy it.

A minimal model shows how a barrier can survive in a funnel. Let a fraction $q$ of the $N$ residues be in their native arrangement. Each non-native residue has $g$ possible states; native residues attract one another with a strength $J$, in units of $k_\text{B}T$. Taking each to feel the average of the others, the free energy per residue is

$$
\frac{f(q)}{k_\text{B}T} = -\tfrac12 Jq^2 - (1-q)\ln g + q\ln q + (1-q)\ln(1-q).
$$

The terms are the contacts, the entropy of the loose residues, and the number of ways to choose which residues are native. Setting the derivative to zero,

$$
-Jq + \ln g + \ln\frac{q}{1-q} = 0 .
$$

*Limit:* without coupling ($J = 0$), $q = 1/(1+g)$, the result for independent residues. The second derivative is $-J + 1/[q(1-q)]$. Since $q(1-q)\le\frac14$, it is positive everywhere for $J<4$: one minimum, and the protein melts gradually. For $J > 4$, near the midpoint $\ln g = J/2$, two minima appear with a barrier between them. All-or-none folding is thus a consequence of **cooperativity**: a few contacts cost the chain its entropy without yet repaying it. For $J = 5$ the barrier is $0.036\,k_\text{B}T$ per residue, or $3.6\,k_\text{B}T$ for 100 residues. The model overestimates how the barrier grows with length, because real contacts are local and folding can start in one region.

## Kinetics

Let molecules fold with rate constant $k_\text{f}$ and unfold with $k_\text{u}$. The unfolded fraction $u$ obeys

$$
\frac{\dd u}{\dd t} = -k_\text{f}u + k_\text{u}(1-u) = -(k_\text{f}+k_\text{u})\,(u - u_\infty),
\qquad u_\infty = \frac{k_\text{u}}{k_\text{f}+k_\text{u}},
$$

so any disturbance relaxes exponentially with $k_\text{obs} = k_\text{f} + k_\text{u}$. In equilibrium $k_\text{f}u = k_\text{u}(1-u)$, which means $K = k_\text{f}/k_\text{u}$. Two rates measured in time must therefore reproduce the stability measured at equilibrium, a strict test of the two-state picture. In practice a denaturant such as urea is varied. It slows folding and speeds unfolding, both roughly exponentially, and $\ln k_\text{obs}$ traces a V, the **chevron plot**.

How fast can folding be? For a chain of $N$ residues a rough speed limit is $N/100\unit{\mu s}$. The 35-residue villin subdomain folds in $4.3\unit{\mu s}$, against a limit of $0.35\unit{\mu s}$. If the ratio, $12$, is a Boltzmann factor, the remaining barrier is only $\ln 12 \approx 2.5$ times $k_\text{B}T$.

## Common mistakes and limits

- **"The native state is rigid."** It is an ensemble of similar shapes that keeps fluctuating. Some proteins have no fixed structure at all.
- **"Predicting the structure solves folding."** Computer prediction gives the end point, not the path or its speed.
- **"Folding always goes straight to the native state."** Larger proteins often pass through intermediates, and some of these are not native-like.
- **In cells there is help.** *Chaperones* bind exposed oily parts or enclose a chain in a chamber. They mostly prevent chains from sticking together, and many use ATP. How far folding in the cell is a passive descent is still argued: some authors hold that it is actively driven.
- **Misfolding matters.** Aggregates of misfolded protein, called amyloid, occur in Alzheimer's disease and Parkinson's disease, and prion diseases spread by misfolded protein.

## Where this leads

Forces of a few piconewtons can unfold a protein, and *Optical tweezers* measure them. *Molecular motors* are folded proteins whose shape changes do work.
