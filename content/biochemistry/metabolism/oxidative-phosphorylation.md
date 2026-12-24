---
id: biochemistry/metabolism/oxidative-phosphorylation
title: "Oxidative phosphorylation"
summary: "Electron transport from reduced coenzymes to oxygen, the proton gradient across the membrane, and the rotary synthesis of ATP."
prerequisites: [biochemistry/metabolism/citric-acid-cycle, physical-chemistry/electrochemistry/standard-electrode-potentials]
tags: [biochemistry, metabolism, bioenergetics, mitochondria, atp-synthase]
aliases: [fosforilazione ossidativa, catena respiratoria, catena di trasporto degli elettroni]
references:
  - title: "Chemistry 2e, Potential, Free Energy, and Equilibrium"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68824/index.cnxml"
    license: "CC-BY-4.0"
    note: "Only the relation between Gibbs energy and cell potential, ΔG° = −nFE°, and its sign convention. The biochemistry of the page is not covered by this source."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "E° = +1.229 V for the reduction of oxygen to water in acid, from which the value at pH 7 is computed."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The citric acid cycle leaves the cell with a stock of reduced coenzymes and rather little ATP. **Oxidative phosphorylation** turns the first into the second. Think of a hydroelectric plant run by a pump: electrons falling from NADH to oxygen drive pumps that push protons out across a membrane, and the protons flow back through a turbine that makes ATP. The two halves never exchange a chemical intermediate. They are joined only by the difference in proton concentration and voltage across the membrane, an idea called **chemiosmotic coupling**.

In eukaryotes the membrane is the inner membrane of the mitochondrion. It separates the *matrix*, where the [citric acid cycle](citric-acid-cycle.md) runs, from the intermembrane space. Many bacteria do the same across their plasma membrane.

## The energy available: from NADH to oxygen

Biochemists quote potentials at pH 7, written $E^{\circ\prime}$, with all other species in their standard states. For the reduction of oxygen,

$$
\mathrm{O_2 + 4\,H^+ + 4\,e^- \rightarrow 2\,H_2O} \qquad E^\circ = +1.229\unit{V}
$$

one proton is consumed per electron, so going from pH 0 to pH 7 lowers the potential at $25\unit{°C}$ by $7\times0.0592\unit{V}=0.414\unit{V}$, giving $E^{\circ\prime}=+0.815\unit{V}$. The couple $\mathrm{NAD^+/NADH}$ has $E^{\circ\prime}\approx-0.320\unit{V}$. A [difference of electrode potentials](../../physical-chemistry/electrochemistry/standard-electrode-potentials.md) gives a Gibbs energy through

$$
\Delta_\mathrm{r} G^{\circ\prime} = -nF\,\Delta E^{\circ\prime}
$$

where $n$ is the number of moles of electrons per mole of reaction and $F=96485\unit{C/mol}$. For $\mathrm{NADH + H^+ + \tfrac12 O_2 \rightarrow NAD^+ + H_2O}$, $n=2$ and

$$
\Delta_\mathrm{r} G^{\circ\prime} = -2\times 96485\unit{C/mol}\times\left[0.815-(-0.320)\right]\unit{V} = -219\unit{kJ/mol}
$$

Released in one step this would be heat. The respiratory chain divides it into smaller drops, three of which are used to move protons.

## The path of the electrons

Four protein complexes sit in the membrane, and two small carriers move between them: **ubiquinone** (coenzyme Q), which is dissolved in the lipid and carries two electrons as ubiquinol, and **cytochrome c**, a protein on the outer face that carries one.

1. **Complex I** takes two electrons from NADH through a bound flavin and a row of iron-sulfur clusters, and reduces ubiquinone. Four protons are pumped out.
2. **Complex II** is the succinate dehydrogenase of the citric acid cycle. Its electrons reach ubiquinone through $\mathrm{FADH_2}$ that stays bound to the enzyme. It pumps no protons: the drop in potential from succinate to ubiquinone is too small.
3. **Complex III** oxidises ubiquinol and passes the electrons to cytochrome c. Each ubiquinol releases its protons on the outside while another quinone is reduced with protons from the matrix. The net effect of this *Q cycle* is four protons released outside per two electrons, of which two came from the matrix.
4. **Complex IV** collects electrons from cytochrome c and reduces $\mathrm{O_2}$ to water at a centre made of a haem iron and a copper ion. Per two electrons it pumps two protons and takes two more from the matrix to make water.

Adding everything for NADH, with "in" for the matrix and "out" for the other side:

$$
\mathrm{NADH + 11\,H^+_{in} + \tfrac12 O_2 \rightarrow NAD^+ + 10\,H^+_{out} + H_2O}
$$

Electrons that enter at ubiquinone skip complex I and export only $4+2=6$ protons.

![A ladder of standard potentials at pH 7, with more positive values further down. Two electrons descend from the couple of oxidised and reduced NAD at −0.320 V, to ubiquinone at +0.045 V, to cytochrome c at +0.250 V and to oxygen and water at +0.815 V. The three drops release 70, 40 and 109 kJ per mole of electron pairs, and drive the export of 4, 4 and 2 protons.](../../../figures/biochemistry/metabolism/respiratory-chain-potential-ladder.svg)

The figure uses standard values, and the potentials of the bound carriers vary between tables by some hundredths of a volt. In the working membrane the ratios of oxidised to reduced carriers differ from one, which shifts each step. The sum of the three drops is fixed by the two ends.

## The proton-motive force

Exported protons store energy in two ways: they are more concentrated outside, and they leave the matrix electrically negative. For one mole of protons returning to the matrix the change in Gibbs energy is

$$
\Delta G = -F\,\Delta p, \qquad \Delta p = \Delta\psi + \frac{RT\ln 10}{F}\,\Delta\mathrm{pH}
$$

Here $\Delta\psi=\psi_\text{out}-\psi_\text{in}$ is the electric potential difference in volts and $\Delta\mathrm{pH}=\mathrm{pH_{in}}-\mathrm{pH_{out}}$; both are positive in a respiring mitochondrion. The formula follows from adding two terms: a charge $F$ per mole falling through $\Delta\psi$, and dilution from $[\mathrm{H^+}]_\text{out}$ to $[\mathrm{H^+}]_\text{in}$, which contributes $RT\ln([\mathrm{H^+}]_\text{in}/[\mathrm{H^+}]_\text{out})=-RT\ln 10\,\Delta\mathrm{pH}$. The quantity $\Delta p$, a voltage, is the **proton-motive force**.

**Worked example.** Take representative values, $\Delta\psi=0.150\unit{V}$, $\Delta\mathrm{pH}=0.75$ and $T=310\unit{K}$. The factor $RT\ln10/F$ is $0.0615\unit{V}$, so $\Delta p = 0.150+0.046=0.196\unit{V}$, and each mole of returning protons releases $18.9\unit{kJ}$. Ten protons per NADH store $189\unit{kJ}$, about 86% of the $219\unit{kJ}$ calculated above. This is an estimate, since it compares a standard value with an actual one, but it shows that little is wasted. Most of the force here is electrical, not a difference in pH.

## ATP synthase, a rotary machine

**ATP synthase** has a part in the membrane, $\mathrm{F_o}$, and a head in the matrix, $\mathrm{F_1}$. In $\mathrm{F_o}$, a ring of identical *c* subunits turns against a fixed subunit. A proton enters from outside by a half-channel, neutralises an acidic side chain on one c subunit, rides around with the ring, and leaves by a second half-channel to the matrix. A shaft fixed to the ring turns inside the head.

The head has three catalytic sites. The asymmetric shaft forces them through three states in turn: *open*, which releases ATP and lets ADP and phosphate in; *loose*, which holds these; and *tight*, in which they become ATP. On the enzyme the tight site makes ADP and phosphate about as stable as ATP, so the bond forms with little energy input. Energy from the rotation is spent mainly in opening the site and letting the tightly bound ATP go.

One full turn makes three ATP and moves as many protons as there are c subunits. The ring of animal mitochondria has 8, so each ATP costs $8/3\approx2.67$ protons; other organisms have larger rings and pay more. One further proton per ATP is spent in bringing phosphate in, while ADP enters in exchange for ATP. The total is about 3.67.

## How much ATP per NADH

The ratio of protons gives the yield:

$$
\frac{10}{3.67}\approx 2.7\ \text{per NADH} \qquad \frac{6}{3.67}\approx 1.6\ \text{per pair entering at ubiquinone}
$$

With the rounded cost of 4 protons per ATP the figures are the usual 2.5 and 1.5. Neither pair is an exact constant, and some protons leak back without making ATP.

**Check.** At $18.9\unit{kJ}$ per mole of protons, 3.67 protons supply $69\unit{kJ}$. Making a mole of ATP at the concentrations found in cells takes roughly 50 to $60\unit{kJ}$ (see [ATP and coupled reactions](atp-and-coupled-reactions.md)). The supply exceeds the demand, as it must. If $\Delta p$ fell to $0.14\unit{V}$ the same protons would give only $50\unit{kJ}$ and synthesis would stop near that point. Below it the enzyme can run backwards, hydrolysing ATP to pump protons.

## Coupling, control and leaks

If ADP is scarce, ATP synthase slows, protons accumulate outside, and the pumps must work against a larger force; electron transport slows too. Oxygen use therefore follows the demand for ATP, which is called **respiratory control**. An *uncoupler*, a weak acid that crosses the membrane in both its forms, carries protons back and cuts the link: oxygen is consumed fast while the energy becomes heat. Brown fat has a protein that opens such a leak to generate warmth. Cyanide instead blocks complex IV, so the carriers upstream fill with electrons and pumping ends.

## Common mistakes and limits

- *Oxygen is not used to make carbon dioxide.* It ends as water; the carbon dioxide leaves in earlier reactions.
- *Electrons do not pass through ATP synthase.* Protons do.
- *The number of protons moved is not the same as the size of the pH difference.* A few protons are enough to charge the membrane, and buffers absorb most of the rest.
- *NADH from the cytosol does not cross the inner membrane.* Its electrons are handed over by shuttles, and depending on the shuttle the yield can be lower.
- The chain is not perfect: a small part of the electrons reaches oxygen too early and gives superoxide.

## Connections

This page rests on the coenzymes supplied by the [citric acid cycle](citric-acid-cycle.md) and [glycolysis](glycolysis.md), and on the table of electrode potentials. The same coupling of electron transport, proton gradient and rotary synthase returns in *Photosynthesis*, with light providing the electrons at low potential. *Fatty acid metabolism* uses the yields found here to count the ATP obtained from fats.
