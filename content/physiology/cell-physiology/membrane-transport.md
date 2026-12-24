---
id: physiology/cell-physiology/membrane-transport
title: "Transport across the cell membrane"
summary: "How substances cross the plasma membrane by simple and facilitated diffusion, channels, carriers, primary and secondary active transport, and vesicles."
prerequisites: [anatomy/body-organization/levels-of-organization, biophysics/biophysics/biological-membranes]
tags: [physiology, membrane-transport, active-transport, facilitated-diffusion, sodium-potassium-pump, cotransport]
aliases: [trasporto di membrana, trasporto attivo e passivo, diffusione facilitata]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active transport"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Active_transport"
    license: "CC-BY-SA-4.0"
    note: "Primary and secondary active transport, pump 3 Na+ : 2 K+, SGLT1 two Na+ per glucose, Na+/Ca2+ exchanger 3:1 and its turnover against the calcium pump, endocytosis and exocytosis."
  - title: "Na+/K+-ATPase: More than an Electrogenic Pump"
    author: "R. G. Contreras, A. Torres-Carrillo, C. Flores-Maldonado, L. Shoshani, A. Ponce"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11172918/"
    license: "CC-BY-4.0"
    note: "3 Na+ out and 2 K+ in per ATP, E1 and E2 states, role in cell volume, the Na+ gradient as energy source for symporters and antiporters, action of cardiac glycosides."
  - title: "Ion channel"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ion_channel"
    license: "CC-BY-SA-4.0"
    note: "Conduction of a million ions per second or more, kinds of gating, cystic fibrosis as a defect of the CFTR chloride channel."
---

A living cell is a leaky boat with a pump running. Its membrane keeps the inside chemically different from the outside, yet sugar, oxygen, ions and waste must pass through it all the time. **Membrane transport** is the set of routes by which they do so. Two questions sort out every route: *does the substance pass through the lipid itself or through a protein?* and *does it move downhill, by itself, or uphill, at the cost of energy?* The page on *[Biological membranes](../../biophysics/biophysics/biological-membranes.md)* explained why the lipid sheet stops ions. This one explains how cells get round the obstacle, and how much energy it takes.

## What "downhill" means

For an uncharged substance, downhill means from high to low concentration. An ion also feels the voltage across the membrane, so concentration alone does not decide.

The energy needed to move one mole of a substance from outside to inside is the difference of its [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) plus its electrical energy:

$$
\Delta G_\text{in} = RT\ln\frac{c_\text{in}}{c_\text{out}} + zFV .
$$

Here $R = 8.314\unit{J/(mol\,K)}$, $T$ is the absolute temperature, $c$ are concentrations, $z$ is the charge number ($+1$ for sodium), $F = 96\,485\unit{C/mol}$ and $V$ is the potential inside minus outside. If $\Delta G_\text{in}$ is negative, entry is downhill and can happen by itself: this is **passive transport**. If it is positive, entry needs **active transport**, which couples it to something else that releases energy. Moving outwards simply reverses the sign.

*Check.* With $z = 0$ and equal concentrations $\Delta G_\text{in} = 0$, and no net movement occurs. Each term is in $\mathrm{J/mol}$, since $\mathrm{C\,V = J}$.

## Passive routes

**Simple diffusion.** Small or oil-soluble molecules, such as oxygen, carbon dioxide and steroid hormones, dissolve in the lipid and cross it. The net flux per unit area is $J = P\,(c_\text{out} - c_\text{in})$, where $P$ is the permeability in $\mathrm{m/s}$. It is proportional to the difference in concentration and has no maximum.

**Channels.** A channel is a protein with a water-filled pore through the membrane. While its gate is open, ions stream through, a million per second or more, without the protein changing shape for each one. Most channels are selective, and many open only in response to a voltage, a chemical signal or stretch; *Ion channels* treats them in detail. Water has channels of its own, the aquaporins.

**Carriers.** A carrier binds its substrate on one side, changes shape and releases it on the other. It is never open to both sides at once. If the movement is downhill, the process is called **facilitated diffusion**. The GLUT family carries glucose in this way.

Because a carrier must bind its passenger, it can be *saturated*. Suppose that binding is fast, that the carrier behaves identically on its two sides, and that a site facing concentration $c$ is occupied for a fraction $c/(K+c)$ of the time, where $K$ is the concentration giving half occupancy. Each side then sends a flux proportional to its occupancy, and the net flux is

$$
J = J_\text{max}\left(\frac{c_\text{out}}{K + c_\text{out}} - \frac{c_\text{in}}{K + c_\text{in}}\right).
$$

Two limits show what this means. When both concentrations are far below $K$, the fluxes become $J \approx (J_\text{max}/K)(c_\text{out} - c_\text{in})$, and the carrier behaves like simple diffusion with permeability $J_\text{max}/K$. When $c_\text{out}$ is far above $K$ and the inside is kept empty, $J \to J_\text{max}$: every carrier is busy, and more substrate changes nothing. With $c_\text{in} = 0$ and $K = 5\unit{mmol/L}$, a value chosen as an example, the flux is $17\,\%$ of the maximum at $1\unit{mmol/L}$, $50\,\%$ at $5$ and $91\,\%$ at $50$. Real carriers, GLUT1 included, show more complicated kinetics.

![Left, five routes across a membrane drawn side by side: simple diffusion through the lipid, an open channel and a carrier, all with arrows pointing down the gradient; then the sodium pump, sending three sodium ions out and two potassium ions in while splitting ATP; and a symporter in which two sodium ions entering downhill bring one glucose in uphill. Right, computed flux against outside concentration: simple diffusion rises as a straight line without limit, a carrier rises, reaches half its maximum at 5 mmol per litre and levels off](../../../figures/physiology/cell-physiology/transport-routes.svg)

## Primary active transport: the sodium pump

In **primary active transport** a protein uses a direct source of energy, usually the splitting of ATP. The most important example in animal cells is the **sodium–potassium pump** (Na⁺/K⁺-ATPase). It switches between two shapes, in five broad steps:

1. In the first shape (E1), open to the cytoplasm, it binds three sodium ions.
2. ATP transfers a phosphate group to the protein, and the sodium ions are locked in.
3. The protein changes to the second shape (E2), opens to the outside and releases the sodium.
4. Two potassium ions bind from outside, and the phosphate comes off.
5. The protein returns to E1 and releases the potassium inside.

Each cycle therefore moves three positive charges out and two in. This net outward current makes the pump **electrogenic**, though its main electrical importance lies in the gradients it maintains. By keeping sodium out, the pump also prevents water from flooding in and bursting the cell. The work is relentless: it has been estimated that 19 to 28 % of the oxygen that mammals at rest use for making ATP goes to this one pump.

### Worked example: can one ATP pay for a cycle?

Take round, textbook-type values for a mammalian cell at $37\unit{^\circ C}$ ($RT = 2.58\unit{kJ/mol}$): sodium $145\unit{mmol/L}$ outside and $12$ inside, potassium $4$ outside and $140$ inside, $V = -70\unit{mV}$. Real values vary between cell types.

*Sodium, outwards.* Both terms oppose the movement:

$$
\Delta G_\text{Na} = RT\ln\frac{145}{12} + F(0.070\unit{V}) = 6.43 + 6.75 = 13.2\unit{kJ/mol}.
$$

*Potassium, inwards.* The concentration opposes, and the negative inside helps:

$$
\Delta G_\text{K} = RT\ln\frac{140}{4} - F(0.070\unit{V}) = 9.17 - 6.75 = 2.4\unit{kJ/mol}.
$$

*One cycle* costs $3(13.18) + 2(2.41) = 44.4\unit{kJ}$ per mole of cycles. In human calf muscle the free energy released by ATP was estimated at about $63\unit{kJ/mol}$ in light work and $55\unit{kJ/mol}$ at peak effort. One ATP is therefore enough, and 70 to 80 % of its energy is stored in the gradients. A pump moving *four* sodium ions and two potassium ions per ATP would need $57.5\unit{kJ/mol}$, more than is available at peak effort.

## Secondary active transport

The stored sodium gradient is itself a source of energy. In **secondary active transport** a protein lets sodium run downhill and uses the energy to drag another substance uphill. No ATP is split by the transporter, but the pump has paid beforehand.

- A **symporter** moves both in the same direction. SGLT1, in the small intestine, admits two sodium ions with each glucose.
- An **antiporter** moves them in opposite directions. The sodium–calcium exchanger lets three sodium ions in and expels one calcium ion, about 2000 times per second, against some 30 per second for the calcium pump.

How steep a gradient can SGLT1 build? It stops when the energy released by two sodium ions equals the cost of one glucose: $2\,\Delta G_\text{Na} = RT\ln(g_\text{in}/g_\text{out})$, where $g$ is the glucose concentration. With the values above,

$$
\frac{g_\text{in}}{g_\text{out}} = \left(\frac{145}{12}\,e^{F(0.070\unit{V})/RT}\right)^2 = (12.1\times13.7)^2 \approx 2.7\times10^4 .
$$

One sodium per glucose would allow a ratio of only $166$. The square is what lets the intestine absorb the last traces of sugar. The ratio is an upper bound: in the body it is never reached, because glucose leaves the cell on the far side.

**Crossing a whole sheet of cells** combines the routes. An intestinal cell takes glucose up with SGLT1 on the side facing the gut, and releases it through a GLUT carrier on the side facing the blood, downhill. The sodium pump, on the blood side only, keeps the cycle going. The *asymmetry* of the cell, not any single protein, gives the transport its direction.

## Vesicles

Proteins and larger particles are too big for any pore. They cross wrapped in membrane. In **endocytosis** the membrane folds inwards and pinches off a vesicle, taking in fluid (pinocytosis) or solid particles such as bacteria (phagocytosis). In **exocytosis** an internal vesicle fuses with the plasma membrane and releases its contents; this is how nerve terminals release transmitters. The cargo never passes through the lipid, and the process costs energy.

## When transport fails

Because each protein has a defined job, faults have recognisable effects. In people with **glucose–galactose malabsorption**, SGLT1 does not work and these sugars remain in the gut. **Cystic fibrosis** results from mutations of CFTR, a chloride channel of epithelial cells. Transporters are also drug targets. Digoxin inhibits the sodium pump: sodium in heart muscle cells rises, the sodium–calcium exchanger expels less calcium, and the heartbeat strengthens. Dapagliflozin blocks SGLT2, a relative of SGLT1 that reabsorbs glucose in the kidney.

## Common mistakes and limits

- **"Facilitated means active."** A carrier such as GLUT speeds up movement but cannot reverse its direction.
- **"The pump makes the resting potential directly."** Its net current adds only a little; most of the voltage comes from ions leaking down the gradients it built.
- **"Secondary transport is free."** Block the pump, and it runs down as the sodium gradient fades.
- **"At equilibrium nothing crosses."** Molecules still cross both ways, in equal numbers.
- The energy balance says what is *possible*, not how fast it goes; the rate depends on the number of proteins and their kinetics.

## Where this leads

*Osmosis and cell volume* follows the water that solutes draw with them, and *Resting membrane potential* shows how selective leaks turn the gradients into a voltage. *Tubular reabsorption and secretion* applies the epithelial scheme to the kidney. *Alveolar ventilation and gas exchange* is simple diffusion on the scale of a lung.
