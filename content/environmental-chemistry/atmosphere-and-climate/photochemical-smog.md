---
id: environmental-chemistry/atmosphere-and-climate/photochemical-smog
title: "Photochemical smog"
summary: "How nitrogen oxides, organic vapours and sunlight build up ozone and particles near the ground."
prerequisites: [environmental-chemistry/atmosphere-and-climate/stratospheric-ozone]
tags: [smog, tropospheric-ozone, nitrogen-oxides, volatile-organic-compounds, radical-reactions, air-pollution]
aliases: ["Smog fotochimico", "Ozono troposferico"]
references:
  - title: "Chemistry 2e, Occurrence, Preparation, and Compounds of Oxygen"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68837/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ozone in the troposphere is a toxic component of photochemical smog; ozone forms from O and O2. The radical mechanism is not covered there."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation enthalpies of NO, NO2 and O, from which the dissociation enthalpy of NO2 and its threshold wavelength were computed."
  - title: "Unraveling the Drivers of Continuous Summer Ozone Pollution Episodes in Bozhou, China: Toward Targeted Control Strategies"
    author: "Ke Wu, Xuezhong Wang, Dandan Zhang, Hong Li, Fang Bi, Zhenhai Wu, Fanxiu Li, Wanghui Chu, Cong An"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12845908/"
    license: "CC-BY-4.0"
    note: "Ozone from HO2 + NO and RO2 + NO, then NO2 photolysis; radicals from ozone, HONO and aldehydes; cities mostly VOC-limited, countryside more NOx-limited."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
On a still, sunny day over a city full of traffic a brownish haze can form, and the air irritates the eyes and throat. Its most characteristic component, ozone, comes out of no exhaust pipe. It is a **secondary pollutant**, made in the air from others.

Three ingredients are needed: nitrogen oxides, organic vapours and sunlight. Their roles are different. The nitrogen oxides supply the oxygen atom that makes ozone and are recycled many times. The organic vapours are the fuel, burned slowly at air temperature by radicals. The light drives the whole process. This page shows why no two of the three are enough.

## Where the oxygen atom comes from

In the [stratosphere](stratospheric-ozone.md) the atom that makes ozone comes from splitting $\mathrm{O_2}$ with light of wavelength below $240\unit{nm}$. That light does not reach the ground, so near the surface another source is needed. It is nitrogen dioxide. From the enthalpies of formation at $298\unit{K}$,

$$
\mathrm{NO_2} \rightarrow \mathrm{NO + O}, \qquad \Delta H^\circ = 90.25 + 249.17 - 33.2 = 306.2\unit{kJ/mol}
$$

and $1.196\times10^{5}/306.2 = 391\unit{nm}$. Violet and near-ultraviolet light, which sunlight at the ground does contain, can do it. (Heat already stored in the molecule moves the real limit a little further into the visible.)

High-temperature combustion is the main source of the oxides in cities. In a flame or an engine some of the $\mathrm{N_2}$ and $\mathrm{O_2}$ of the air combine to $\mathrm{NO}$, and $\mathrm{NO_2}$ follows from it. The pair is called $\mathrm{NO_x}$.

## Nitrogen oxides alone: a cycle that gains nothing

Three fast reactions follow:

$$
\begin{aligned}
\mathrm{NO_2} + h\nu &\rightarrow \mathrm{NO + O} & &(1)\\
\mathrm{O + O_2 + M} &\rightarrow \mathrm{O_3 + M} & &(2)\\
\mathrm{NO + O_3} &\rightarrow \mathrm{NO_2 + O_2} & &(3)
\end{aligned}
$$

M is any molecule of the air, which takes away the energy of the new bond. Add the three equations: everything cancels. Ozone is made in step 2 and consumed in step 3.

Let $J$ (in $\mathrm{s^{-1}}$) be the photolysis rate constant of $\mathrm{NO_2}$ and $k_3$ (in $\mathrm{cm^3\,s^{-1}}$) that of step 3, with concentrations in molecules per $\mathrm{cm^3}$. The oxygen atom reacts at once with $\mathrm{O_2}$, so ozone forms at the rate $J[\mathrm{NO_2}]$. In the steady state this equals the loss $k_3[\mathrm{NO}][\mathrm{O_3}]$, and

$$
[\mathrm{O_3}] = \frac{J}{k_3}\,\frac{[\mathrm{NO_2}]}{[\mathrm{NO}]}
$$

This is the **photostationary state**, or Leighton relation.

**Example.** Take $J = 8\times10^{-3}\unit{s^{-1}}$, typical of strong sunlight, and $k_3 = 1.8\times10^{-14}\unit{cm^3\,s^{-1}}$ near $298\unit{K}$. Then $J/k_3 = 4.4\times10^{11}\unit{cm^{-3}}$. Air at $1\unit{atm}$ and $298\unit{K}$ has $2.46\times10^{19}$ molecules per $\mathrm{cm^3}$, so this is $18\unit{ppb}$ (parts per billion of molecules, $10^{-9}$).

- With equal amounts of $\mathrm{NO}$ and $\mathrm{NO_2}$, ozone is $18\unit{ppb}$.
- To reach $54\unit{ppb}$ the ratio must rise to 3.

Fresh emissions are mostly $\mathrm{NO}$, so by themselves they keep ozone low. Something must turn $\mathrm{NO}$ into $\mathrm{NO_2}$ *without using ozone*.

## Organic vapours open the cycle

That something is a **peroxy radical**, formed when an organic vapour (volatile organic compound, VOC) is oxidised. Write it RH; it may be an unburned hydrocarbon, a solvent or a vapour released by trees. The attack is started by the hydroxyl radical $\mathrm{OH}$. The first radicals come from light that splits ozone (the excited oxygen atom then reacts with water vapour), nitrous acid $\mathrm{HONO}$ and aldehydes. Then

$$
\begin{aligned}
\mathrm{RH + OH} &\rightarrow \mathrm{R + H_2O} & &(4)\\
\mathrm{R + O_2 + M} &\rightarrow \mathrm{RO_2 + M} & &(5)\\
\mathrm{RO_2 + NO} &\rightarrow \mathrm{RO + NO_2} & &(6)\\
\mathrm{RO + O_2} &\rightarrow \mathrm{R'CHO + HO_2} & &(7)\\
\mathrm{HO_2 + NO} &\rightarrow \mathrm{OH + NO_2} & &(8)
\end{aligned}
$$

Here R is an alkyl group $\mathrm{R'CH_2}$. The radical $\mathrm{OH}$ used in step 4 comes back in step 8, so this is a chain reaction. Steps 6 and 8 each convert one $\mathrm{NO}$ to $\mathrm{NO_2}$, and each $\mathrm{NO_2}$ gives one ozone by steps 1 and 2. Adding steps 4 to 8 and twice steps 1 and 2:

$$
\mathrm{R'CH_3 + 4\,O_2} \xrightarrow{\ h\nu,\ \mathrm{NO_x}\ } \mathrm{R'CHO + H_2O + 2\,O_3}
$$

Neither $\mathrm{NO_x}$ nor $\mathrm{OH}$ appears: both are catalysts. Carbon monoxide can take the place of the vapour: with $\mathrm{OH}$ and $\mathrm{O_2}$ it gives $\mathrm{CO_2}$ and $\mathrm{HO_2}$. The aldehyde $\mathrm{R'CHO}$ is itself reactive, and light can split it into new radicals, so the process speeds itself up.

The chain ends when radicals leave it, chiefly by

$$
\mathrm{OH + NO_2 + M \rightarrow HNO_3 + M}, \qquad \mathrm{HO_2 + HO_2 \rightarrow H_2O_2 + O_2}
$$

The first ending dominates where $\mathrm{NO_x}$ is abundant, the second where it is scarce.

## A day in a box

The figure shows a computed day in a closed box of air that receives one charge of pollutants at 6 in the morning: $35\unit{ppb}$ of $\mathrm{NO}$, $10$ of $\mathrm{NO_2}$, $5$ of ozone, and either no organic vapour or $200\unit{ppb}$ of an average one. The mechanism is the one above, with all vapours lumped into one, rounded rate constants and a fixed supply of new radicals that follows the sun, included only when vapours are present.

![Computed mixing ratios during a day. Left: with nitrogen oxides alone ozone (solid) never exceeds about 5 ppb. Right: with organic vapours NO (dotted) is converted to NO2 (dashed) in the morning, and ozone climbs as NO declines, to above 110 ppb in the late afternoon.](../../../figures/environmental-chemistry/atmosphere-and-climate/smog-day-box-model.svg)

Without vapours nothing builds up. With them the order of events is the one seen in polluted cities: $\mathrm{NO}$ falls first, $\mathrm{NO_2}$ rises to a plateau, and ozone rises later, passing $60\unit{ppb}$ at noon and $113\unit{ppb}$ at 17. A real city differs in the evening, when fresh $\mathrm{NO}$ from traffic removes ozone by step 3 and the air is diluted.

## Less nitrogen oxide can mean more ozone

Because $\mathrm{NO_2}$ both makes ozone and removes $\mathrm{OH}$, the response to emissions is not proportional. In the same model, keeping $200\unit{ppb}$ of vapour and changing only the starting $\mathrm{NO_x}$:

| Starting $\mathrm{NO_x}$ / ppb | Highest $\mathrm{O_3}$ / ppb |
|---|---|
| 2.25 | 112 |
| 13.5 | 214 |
| 45 | 114 |
| 90 | 38 |

On the low side ozone is **$\mathrm{NO_x}$-limited**: cutting $\mathrm{NO_x}$ helps. On the high side it is **VOC-limited**: a moderate cut in $\mathrm{NO_x}$ raises ozone, while halving the vapours from 200 to $100\unit{ppb}$ (at $45\unit{ppb}$ of $\mathrm{NO_x}$) lowers the maximum from 114 to $54\unit{ppb}$. City centres are often on the high side and the countryside downwind on the low side. This is one reason why ozone can be higher outside a city than in its streets. The numbers belong to this simplified model; the shape of the response is general.

## Particles and other products

- **Peroxyacyl nitrates.** Radicals from aldehydes combine with $\mathrm{NO_2}$. The best known product is peroxyacetyl nitrate (PAN), $\mathrm{CH_3C(O)OONO_2}$, a strong eye irritant. It is stable in cold air and falls apart in warm air, so it can carry $\mathrm{NO_2}$ over long distances.
- **Secondary organic particles.** Oxidation adds oxygen-containing groups to large molecules, which lowers their vapour pressure until they condense.
- **Ammonium nitrate.** Nitric acid meets ammonia, largely from farming, and forms a solid or droplets: $\mathrm{HNO_3 + NH_3 \rightleftharpoons NH_4NO_3}$. Low temperature favours the particles.

These particles are comparable in size to the wavelength of light, scatter it strongly and cause the haze. The brown tint is helped by $\mathrm{NO_2}$, which absorbs blue light.

## Common mistakes

- **"Smog is smoke."** The older sort, from burning coal in cold, damp, still weather, is rich in soot and sulfur dioxide and is chemically reducing. Photochemical smog needs sun and is oxidising.
- **"Ground-level ozone repairs the ozone layer."** The amounts are small and the exchange upward is slow. The same molecule protects at 25 km and harms where it is breathed.
- **"Cars emit ozone."** They emit its precursors.
- **"M is a reactant."** It changes only its energy.

The Leighton relation fails when peroxy radicals compete with ozone for $\mathrm{NO}$, that is, exactly when smog forms. The measured excess of $[\mathrm{NO_2}]/[\mathrm{NO}]$ then tells how many peroxy radicals are present.

## Connections

Step 2 is the same as in the [Chapman cycle](stratospheric-ozone.md), with a different source of atoms, and the steady-state method is unchanged. The nitric acid that ends the chain is washed out and contributes to *acid rain*. Catalytic converters attack the problem at the source by removing $\mathrm{NO}$ and unburned hydrocarbons together, an application of *heterogeneous catalysis*.
