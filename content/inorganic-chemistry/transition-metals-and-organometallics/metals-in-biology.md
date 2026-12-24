---
id: inorganic-chemistry/transition-metals-and-organometallics/metals-in-biology
title: "Metals in biology"
summary: "Why cells use iron, copper, zinc and other metals, with oxygen transport by haem, electron-transfer proteins and zinc enzymes as examples."
prerequisites: [inorganic-chemistry/coordination-chemistry/crystal-field-theory, inorganic-chemistry/coordination-chemistry/stability-of-complexes]
tags: [inorganic-chemistry, bioinorganic-chemistry, metalloproteins, haem, zinc-enzymes, electron-transfer]
aliases: [chimica bioinorganica, metalli nei sistemi biologici, metalloproteine]
references:
  - title: "The Crystal Structure of a hCA VII Variant Provides Insights into the Molecular Determinants Responsible for Its Catalytic Behavior"
    author: "M. Buonanno, A. Di Fiore, E. Langella, K. D'Ambrosio, C. T. Supuran, S. M. Monti, G. De Simone"
    url: "https://doi.org/10.3390/ijms19061571"
    license: "CC-BY-4.0"
    note: "Two-step mechanism of carbonic anhydrase, tetrahedral zinc, proton shuttle histidine 64, slow proton-transfer step, rate constants of the human enzyme II."
  - title: "Peroxidase Activity of Human Hemoproteins: Keeping the Fire under Control"
    author: "I. I. Vlasova"
    url: "https://doi.org/10.3390/molecules23102561"
    license: "CC-BY-4.0"
    note: "Haem iron bound by four nitrogens and a histidine; six-coordinate iron of cytochrome c with histidine 18 and methionine 80; peroxidase intermediates."
  - title: "Chemistry 2e, Coordination Chemistry of Transition Metals"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68843/index.cnxml"
    license: "CC-BY-4.0"
    note: "Haem as a tetradentate chelate, four haem units in haemoglobin, oxygen carried only when the iron is iron(II)."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Potentials of the aqueous iron(III)/iron(II) couple, 0.771 V, and of the hexacyanidoferrate couple, 0.36 V."
  - title: "Chemistry 2e, Solubility Products"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68868/index.cnxml"
    license: "CC-BY-4.0"
    note: "Solubility product of iron(III) hydroxide used in the estimate of free iron(III)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The side chains of proteins are good at many things: they donate protons, form hydrogen bonds, attack as nucleophiles. They are poor at two. Few of them pass single electrons back and forth easily, and none is known for binding molecular oxygen reversibly. They also lack a small centre of concentrated positive charge. Metal ions fill these gaps, and many proteins contain one.

A **metalloprotein** is, to a chemist, a coordination compound whose ligand is a folded chain. The donor atoms are nitrogen from histidine, sulfur from cysteine and methionine, oxygen from aspartate and glutamate, or the ring of a small organic molecule held by the protein. What is special is that the fold decides the number, kind and position of the donors. The metal must accept the geometry that the protein offers, and this is how the same element can do very different jobs.

## Which metal for which task

- **Sodium, potassium, magnesium, calcium.** Mostly ionic, weakly bound ions that exchange fast. They balance charge, carry signals and, in the case of magnesium, accompany phosphate groups. Magnesium is also the centre of chlorophyll.
- **Iron and copper.** They have two oxidation states within reach in water, $\mathrm{Fe^{3+}/Fe^{2+}}$ and $\mathrm{Cu^{2+}/Cu^+}$. They serve for electron transfer and for the chemistry of oxygen.
- **Zinc.** The ion $\mathrm{Zn^{2+}}$ is $\mathrm{d^{10}}$ and has no redox chemistry in the cell. It is a strong Lewis acid with no preference for a geometry from crystal field stabilisation. It activates water and holds protein folds in shape.
- **Manganese, cobalt, molybdenum, nickel.** Rarer and more specialised. Manganese is found in the centre that oxidises water in photosynthesis, cobalt in vitamin $\mathrm{B_{12}}$, and molybdenum in most enzymes that reduce dinitrogen.

## Example: how scarce is free iron?

Iron is abundant in the Earth's crust, yet organisms must work to obtain it. The reason is a solubility product. For $\mathrm{Fe(OH)_3(s)\rightleftharpoons Fe^{3+}+3\,OH^-}$ the tabulated value at $25\,^\circ\mathrm{C}$ is $K_{sp}=4\times10^{-38}$. At pH $7.4$, $[\mathrm{OH^-}] = 10^{-6.6} = 2.5\times10^{-7}$, and

$$
[\mathrm{Fe^{3+}}] = \frac{4\times10^{-38}}{(2.5\times10^{-7})^3} = 2.5\times10^{-18},
$$

or $2.5\times10^{-18}\unit{mol/L}$, about a million and a half free ions per litre. Some more iron dissolves as hydroxo complexes, but the total stays tiny. Iron must therefore be kept in solution by ligands of high [stability constant](../coordination-chemistry/stability-of-complexes.md), both for transport and for storage. Many bacteria release small chelating molecules, *siderophores*, for this purpose. Binding also has a protective role, since free iron and copper ions catalyse the formation of reactive radicals from hydrogen peroxide.

The opposite problem is selectivity. By the Irving-Williams series, $\mathrm{Cu^{2+}}$ would displace $\mathrm{Zn^{2+}}$ or $\mathrm{Fe^{2+}}$ from most sites. Cells avoid this by keeping free copper extremely low and handing it over from protein to protein.

## Haem: carrying oxygen without being oxidised

A **haem** is an iron ion in the middle of a porphyrin, a flat ring that offers four nitrogen atoms. It is a tetradentate chelate, very stable. Above and below the ring two positions remain. In haemoglobin a histidine of the protein, called proximal, takes one. The other is free, and there $\mathrm{O_2}$ binds.

Crystal field ideas explain the change that follows. Without oxygen the iron is $\mathrm{Fe^{2+}}$, $\mathrm{d^6}$, with five ligands in a weak field: high spin, four unpaired electrons. Two electrons sit in the orbitals that point at the ligands, the iron is large, and it lies slightly out of the plane of the ring on the side of the histidine. Oxygen as sixth ligand makes the field nearly octahedral and strong. The complex becomes low spin; the orbitals that point at the nitrogens are emptied, the bonds shorten, and the iron moves into the plane. It pulls the histidine with it, and the protein chain attached. That small shift, well under 100 pm, is the signal that reaches the other three subunits and raises their affinity. Its consequences for the blood are the subject of [oxygen transport by haemoglobin](../../physiology/respiratory-physiology/oxygen-transport-by-haemoglobin.md).

Oxyhaemoglobin has no unpaired electrons, although $\mathrm{O_2}$ alone has two. One common description is low-spin $\mathrm{Fe^{3+}}$ coupled to a superoxide ion $\mathrm{O_2^-}$; another is low-spin $\mathrm{Fe^{2+}}$ with spin-paired $\mathrm{O_2}$. Both are limiting pictures of a shared electron distribution. What matters is that when $\mathrm{O_2}$ leaves it leaves neutral, and the iron is $\mathrm{Fe^{2+}}$ again.

A haem dissolved in water does not manage this. Two haems and one $\mathrm{O_2}$ can form a bridge $\mathrm{Fe{-}O{-}O{-}Fe}$, which breaks and ends as iron(III), unable to bind oxygen. In the protein each haem lies in its own pocket, so that two cannot meet, and the pocket keeps most water out. The fold has made a reversible reaction out of an irreversible one.

## Electron carriers: the ligands set the potential

In *cytochrome c* the same haem has both axial positions occupied, by a histidine and by the sulfur of a methionine. There is no free place for oxygen, and the iron now only alternates between $\mathrm{Fe^{3+}}$ and $\mathrm{Fe^{2+}}$. Same metal, same ring, different job.

A good electron carrier needs two properties.

**The right potential.** Suppose a set of ligands binds $\mathrm{Fe^{3+}}$ with overall constant $\beta_3$ and $\mathrm{Fe^{2+}}$ with $\beta_2$. Write the reduction of the complexed iron as three steps: release $\mathrm{Fe^{3+}}$, reduce it, bind $\mathrm{Fe^{2+}}$. The Gibbs energies add up to

$$
-FE^\circ_\text{complex} = RT\ln\beta_3 - FE^\circ_\text{aq} - RT\ln\beta_2
\quad\Rightarrow\quad
E^\circ_\text{complex} = E^\circ_\text{aq} - \frac{RT}{F}\ln\frac{\beta_3}{\beta_2}.
$$

Here $R$ is the gas constant, $T$ the temperature and $F$ the Faraday constant. Ligands that prefer iron(III) lower the potential, and those that prefer iron(II) raise it. A simple complex shows the size of the effect. The aqueous couple has $E^\circ=0.771\unit{V}$; with six cyanide ligands it is $0.36\unit{V}$. At $298\unit{K}$, $RT/F = 0.0257\unit{V}$, so

$$
\frac{\beta_3}{\beta_2} = \exp\!\left(\frac{0.771-0.36}{0.0257}\right) \approx 9\times10^{6}.
$$

Seven powers of ten in relative stability move the potential by $0.41\unit{V}$. Proteins use the same lever, and add to it the charges and the low polarity around the site. In this way iron and copper centres cover a wide range of potentials and can be lined up so that electrons run downhill from one to the next.

**Little rearrangement.** An electron jumps quickly if the bond lengths hardly differ in the two states. Low-spin iron in cytochrome c satisfies this. In the small *blue copper proteins* the copper is held in a distorted site, a compromise between the tetrahedral geometry liked by $\mathrm{Cu^+}$ and the square one liked by $\mathrm{Cu^{2+}}$, so neither state has to move much. *Iron-sulfur proteins* spread the electron over clusters of iron and sulfide ions, with a similar result.

## Zinc: water made into hydroxide

Carbonic anhydrase catalyses

$$
\mathrm{CO_2 + H_2O \rightleftharpoons HCO_3^- + H^+}
$$

at a remarkable speed. For the human enzyme II, one molecule turns over up to $1.4\times10^{6}$ molecules of $\mathrm{CO_2}$ per second, one every $0.7$ microseconds. At the bottom of a cleft, $\mathrm{Zn^{2+}}$ is bound by three histidines in a roughly tetrahedral arrangement; the fourth ligand is water or hydroxide.

![Cycle at the zinc ion. Zinc hydroxide attacks carbon dioxide and becomes zinc-bound bicarbonate; a water molecule replaces the bicarbonate; the bound water loses a proton and gives back the hydroxide. The zinc stays zinc(II) and keeps its three histidine nitrogens; only the fourth ligand changes.](../../../figures/inorganic-chemistry/transition-metals-and-organometallics/carbonic-anhydrase-zinc-cycle.svg)

1. The oxygen of the bound hydroxide attacks the carbon of $\mathrm{CO_2}$, held next to it by a hydrophobic wall.
2. The bicarbonate formed is displaced by water.
3. The bound water passes a proton, through a chain of water molecules, to another histidine and then to the solution. When $\mathrm{CO_2}$ is plentiful, this is the slowest step.

The positive zinc draws electron density from the oxygen and stabilises the hydroxide, so the bound water is far more acidic than ordinary water. Its $pK_a$ is close to 7. At pH $7.4$ the fraction present as hydroxide is then $1/(1+10^{7-7.4}) = 0.72$, a nucleophile ready on most enzyme molecules. In the surrounding water $[\mathrm{OH^-}]$ is only $2.5\times10^{-7}\unit{mol/L}$. The metal thus provides hydroxide in neutral solution.

Why zinc, and not a neighbour? It is a strong Lewis acid; with $\mathrm{d^{10}}$ it loses no crystal field energy when it changes the number or arrangement of its ligands; it exchanges ligands quickly; and it cannot start unwanted redox reactions. In other proteins zinc bound to cysteine and histidine has a purely structural task, as in *zinc fingers*.

## Common mistakes and limits

- **"Haemoglobin is oxidised by oxygen."** It is oxygenated. If the iron stays behind as $\mathrm{Fe^{3+}}$, that haem no longer carries $\mathrm{O_2}$.
- **"The metal is the catalyst."** The metal alone is a poor one. The pocket, the second histidine and the water chain are part of the machinery.
- **Assuming a perfect octahedron or tetrahedron.** Protein sites are distorted, often usefully, and crystal field arguments give directions, not numbers.
- **Equating essential with harmless.** The same reactivity that makes iron and copper useful makes them harmful when they are free.
- **Using aqueous potentials for proteins.** They can differ by several tenths of a volt.

## Connections

The spin change of haem applies [crystal field theory](../coordination-chemistry/crystal-field-theory.md); the uptake of iron, the choice of metal and the tuning of potentials rest on the [stability of complexes](../coordination-chemistry/stability-of-complexes.md). *Magnetism of complexes* explains how the unpaired electrons are counted. *Homogeneous catalysis by metal complexes* pursues with designed ligands what enzymes do with folded ones.
