---
id: environmental-chemistry/atmosphere-and-climate/stratospheric-ozone
title: "Stratospheric ozone"
summary: "The Chapman cycle that forms and removes ozone, catalytic destruction by halogen radicals, and the Antarctic ozone hole."
prerequisites: [physical-chemistry/chemical-kinetics/steady-state-approximation, physical-chemistry/photochemistry/photochemical-laws-and-quantum-yield]
tags: [ozone, stratosphere, photochemistry, radical-reactions, catalysis, atmospheric-chemistry]
aliases: ["Ozono stratosferico", "Ciclo di Chapman", "Buco dell'ozono"]
references:
  - title: "Chemistry 2e, Catalysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68795/index.cnxml"
    license: "CC-BY-4.0"
    note: "Cl and NO catalytic cycles, Cl atoms from chlorofluorocarbons, inactive ClONO2, Molina and Rowland 1974, Montreal Protocol 1987, ozone hole over Antarctica."
  - title: "Chemistry 2e, Occurrence, Preparation, and Compounds of Oxygen"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68837/index.cnxml"
    license: "CC-BY-4.0"
    note: "Stratosphere at about 10 to 50 km holds most ozone; ultraviolet light splits ozone and the O atom recombines with O2."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation enthalpies of O and O3, from which the reaction enthalpies and threshold wavelengths were computed."
  - title: "The increasing threat to stratospheric ozone from dichloromethane"
    author: "Ryan Hossaini, Martyn P. Chipperfield, Stephen A. Montzka, Amber A. Leeson, Sandip S. Dhomse, John A. Pyle"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5490265/"
    license: "CC-BY-4.0"
    note: "CFCs virtually inert in the troposphere with lifetimes of decades to centuries; chlorine radicals catalyse ozone loss; recovery expected later this century."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most of the ozone in the air lies in the stratosphere, between about 10 and 50 km above the ground. It is a trace gas even there, a few molecules in a million, but it absorbs the ultraviolet light that would otherwise damage living cells. This layer is not a stock left over from the past. Ozone is made and destroyed by sunlight all the time, and the amount present is the level at which the two processes balance.

A balance of this kind is sensitive to the loss side. A substance that opens a new path for destruction lowers the level even if it is thousands of times rarer than ozone, provided that it is not used up. Chlorine atoms do exactly that.

## The Chapman reactions

Four reactions of oxygen alone explain why the layer exists:

$$
\begin{aligned}
\mathrm{O_2} + h\nu &\rightarrow \mathrm{O + O} & &(1)\\
\mathrm{O + O_2 + M} &\rightarrow \mathrm{O_3 + M} & &(2)\\
\mathrm{O_3} + h\nu &\rightarrow \mathrm{O_2 + O} & &(3)\\
\mathrm{O + O_3} &\rightarrow \mathrm{2\,O_2} & &(4)
\end{aligned}
$$

M is any molecule, mostly $\mathrm{N_2}$ or $\mathrm{O_2}$, that carries away the energy released when the new bond forms. Without it the hot ozone molecule would fall apart again.

The first step sets the wavelengths involved. With $\Delta_\text{f}H^\circ(\mathrm{O}) = 249.17\unit{kJ/mol}$ at $298\unit{K}$, splitting $\mathrm{O_2}$ takes $498.3\unit{kJ/mol}$. Dividing $1.196\times10^{5}\unit{kJ\,nm/mol}$ by this energy, as in the page on [photochemical laws](../../physical-chemistry/photochemistry/photochemical-laws-and-quantum-yield.md), gives a threshold of $240\unit{nm}$. Such light is absorbed high up, so little of it reaches the lower stratosphere.

Ozone is far more fragile: splitting it takes $249.17-142.7 = 106.5\unit{kJ/mol}$. Its strong absorption lies between about 200 and 300 nm, where $\mathrm{O_2}$ absorbs weakly or not at all, and this is what shields the ground.

![Left: oxygen molecules are split by light into atoms (1); atoms and ozone interconvert quickly through steps 2 and 3; the slow step 4, dashed, returns both to oxygen molecules. Right: a chlorine atom takes an oxygen atom from ozone and gives it to a free oxygen atom, with the same net result as step 4, and comes back unchanged.](../../../figures/environmental-chemistry/atmosphere-and-climate/chapman-and-chlorine-cycles.svg)

Steps 2 and 3 only pass an oxygen atom back and forth. Together they turn ultraviolet light into heat, which is why the stratosphere gets warmer with height, but they do not change the sum $[\mathrm{O}]+[\mathrm{O_3}]$, called **odd oxygen**. Step 1 creates two units of odd oxygen and step 4 destroys two.

## The steady level of ozone

Let $J_1$ and $J_3$ (in $\mathrm{s^{-1}}$) be the photolysis rate constants, and $k_2$ and $k_4$ the constants of the thermal steps. Concentrations are number densities in $\mathrm{cm^{-3}}$, as is usual for the atmosphere, so $k_2$ is in $\mathrm{cm^6\,s^{-1}}$ and $k_4$ in $\mathrm{cm^3\,s^{-1}}$. The balances are

$$
\begin{aligned}
\frac{\dd[\mathrm{O}]}{\dd t} &= 2J_1[\mathrm{O_2}] - k_2[\mathrm{O}][\mathrm{O_2}][\mathrm{M}] + J_3[\mathrm{O_3}] - k_4[\mathrm{O}][\mathrm{O_3}]\\
\frac{\dd[\mathrm{O_3}]}{\dd t} &= k_2[\mathrm{O}][\mathrm{O_2}][\mathrm{M}] - J_3[\mathrm{O_3}] - k_4[\mathrm{O}][\mathrm{O_3}]
\end{aligned}
$$

Set both to zero, as in the [steady-state approximation](../../physical-chemistry/chemical-kinetics/steady-state-approximation.md). Adding them, the exchange terms cancel:

$$
J_1[\mathrm{O_2}] = k_4[\mathrm{O}][\mathrm{O_3}]
$$

In the second equation the exchange terms are much larger than the last one, so

$$
[\mathrm{O}] \approx \frac{J_3[\mathrm{O_3}]}{k_2[\mathrm{O_2}][\mathrm{M}]}
$$

Substituting this into the first result and solving for ozone,

$$
[\mathrm{O_3}] \approx [\mathrm{O_2}]\sqrt{\frac{J_1k_2[\mathrm{M}]}{J_3k_4}}
$$

The formula explains the layer. Going up, $J_1$ grows because more short-wave light is available, while $[\mathrm{O_2}]$ and $[\mathrm{M}]$ fall. The product passes through a maximum at an intermediate height.

**Example.** Take round values of a plausible size near 30 km: $[\mathrm{O_2}] = 8\times10^{16}$ and $[\mathrm{M}] = 3.8\times10^{17}\unit{cm^{-3}}$, $J_1 = 1\times10^{-11}$ and $J_3 = 1\times10^{-3}\unit{s^{-1}}$, $k_2 = 1.2\times10^{-33}\unit{cm^6\,s^{-1}}$, $k_4 = 9\times10^{-16}\unit{cm^3\,s^{-1}}$.

- Ozone: $[\mathrm{O_3}] = 8\times10^{16}\times\sqrt{5.07\times10^{-9}} = 5.7\times10^{12}\unit{cm^{-3}}$, about 15 molecules per million of air.
- An oxygen atom lives $1/(k_2[\mathrm{O_2}][\mathrm{M}]) = 0.027\unit{s}$ before it becomes ozone, so $[\mathrm{O}] = 1.6\times10^{8}\unit{cm^{-3}}$. Nearly all odd oxygen is ozone.
- The time needed to build up this ozone, $[\mathrm{O_3}]/(2J_1[\mathrm{O_2}])$, is $3.6\times10^{6}\unit{s}$, about 41 days. The exchange is fast, the total changes slowly.

The order of magnitude is right, but the measured amount is lower, by a factor of about two. Some loss is missing.

## Catalytic destruction

The missing loss comes from radicals X that repeat a two-step cycle:

$$
\begin{aligned}
\mathrm{X + O_3} &\rightarrow \mathrm{XO + O_2}\\
\mathrm{XO + O} &\rightarrow \mathrm{X + O_2}\\
\text{net:}\quad \mathrm{O + O_3} &\rightarrow \mathrm{2\,O_2}
\end{aligned}
$$

The net reaction is step 4, but by a path with lower activation energies. X can be $\mathrm{NO}$, $\mathrm{OH}$, $\mathrm{Cl}$ or $\mathrm{Br}$. Nitrogen and hydrogen radicals are largely natural. Most stratospheric chlorine comes from human-made **chlorofluorocarbons** (CFCs), which are so inert in the lower air that they survive to reach the stratosphere, where ultraviolet light breaks a C–Cl bond, the weakest in the molecule:

$$
\mathrm{CCl_2F_2} + h\nu \rightarrow \mathrm{CClF_2 + Cl}
$$

If the second step of the cycle, with constant $k_\text{c}$, is the slow one, the catalysed loss compared with step 4 is

$$
r = \frac{k_\text{c}[\mathrm{XO}]}{k_4[\mathrm{O_3}]}
$$

**Example.** For ClO in the cold stratosphere $k_\text{c}/k_4$ is of the order of $5\times10^{4}$. With only one ClO for every $10^{5}$ ozone molecules, $r = 5\times10^{4}\times10^{-5} = 0.5$: destruction is 50% faster. The loss term becomes $k_4(1+r)$ and, since ozone varies as the inverse square root, the steady level falls to $1/\sqrt{1.5} = 0.82$ of its former value.

A chlorine atom can destroy thousands of ozone molecules before it is locked up in a **reservoir**, a molecule that does not attack ozone:

$$
\mathrm{Cl + CH_4 \rightarrow HCl + CH_3}, \qquad \mathrm{ClO + NO_2 + M \rightarrow ClONO_2 + M}
$$

Bromine is scarcer but more effective atom for atom, because its reservoirs are less stable toward sunlight and reaction.

## The Antarctic ozone hole

Every southern spring much of the ozone in the lower stratosphere over Antarctica disappears within weeks. The cycle above cannot be the cause, since at that height, with a low sun, there are few free oxygen atoms. Three conditions act in sequence.

1. **Isolation and cold.** In the polar night a ring of strong winds, the polar vortex, cuts off the air inside. It becomes cold enough for clouds to form: nitric acid hydrates below about $195\unit{K}$, and water ice a few degrees lower.
2. **Activation on surfaces.** On the cloud particles the two reservoirs react: $\mathrm{HCl + ClONO_2 \rightarrow Cl_2 + HNO_3}$. The nitric acid stays in the particles, so little $\mathrm{NO_2}$ is left to turn ClO back into its reservoir.
3. **Sunlight.** In spring the light splits $\mathrm{Cl_2}$, and a cycle that needs no oxygen atoms begins:

$$
\begin{aligned}
2\,(\mathrm{Cl + O_3} &\rightarrow \mathrm{ClO + O_2})\\
\mathrm{ClO + ClO + M} &\rightarrow \mathrm{Cl_2O_2 + M}\\
\mathrm{Cl_2O_2} + h\nu &\rightarrow \mathrm{Cl + ClOO}\\
\mathrm{ClOO + M} &\rightarrow \mathrm{Cl + O_2 + M}\\
\text{net:}\quad \mathrm{2\,O_3} &\rightarrow \mathrm{3\,O_2}
\end{aligned}
$$

Its rate grows as $[\mathrm{ClO}]^2$, so concentrated active chlorine is very destructive. A second cycle, in which $\mathrm{ClO}$ reacts with $\mathrm{BrO}$, adds to the loss. When the air warms, the clouds evaporate, the vortex breaks up and ozone-rich air flows in. Over the Arctic the winter is usually less cold and the vortex less stable, so losses are usually smaller.

## Measuring the layer, and its recovery

The amount above a place is given in **Dobson units**: one unit is a layer $0.01\unit{mm}$ thick if the ozone were pure at $0\unit{^\circ C}$ and $1\unit{atm}$. A typical column of 300 units is therefore only $3\unit{mm}$ of gas, or $8.1\times10^{18}$ molecules above each square centimetre.

Molina and Rowland warned of the danger of CFCs in 1974, and the Montreal Protocol of 1987 began to phase them out. Recovery takes decades, because CFC molecules already released are removed slowly.

## Common mistakes

- **"The hole lets heat in, and this is global warming."** Ozone loss lets in more ultraviolet light. The warming of the climate has a different main cause, the absorption of infrared light by carbon dioxide and other gases.
- **"CFCs react with ozone."** The intact molecules do not. The chlorine atoms released by light do.
- **"Chapman's level is an equilibrium."** It is a steady state driven by light, not a chemical equilibrium. In the dark, thermodynamics favours $\mathrm{O_2}$ completely.
- The model ignores winds. Ozone is made mainly over the tropics and carried toward the poles, so the local formula works best in the upper stratosphere, where chemistry is faster than transport.

## Connections

The method is the [steady-state approximation](../../physical-chemistry/chemical-kinetics/steady-state-approximation.md) applied to two linked intermediates, with rate constants of light absorption from [photochemistry](../../physical-chemistry/photochemistry/photochemical-laws-and-quantum-yield.md). Near the ground the same molecule is a pollutant, formed by a different route in *photochemical smog*. The CFCs also absorb infrared light, which ties the subject to the *greenhouse effect*.
