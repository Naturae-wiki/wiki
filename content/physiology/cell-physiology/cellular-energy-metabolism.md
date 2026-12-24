---
id: physiology/cell-physiology/cellular-energy-metabolism
title: "Cellular energy metabolism"
summary: "How cells produce ATP from glucose, fats and amino acids through glycolysis, the citric acid cycle and oxidative phosphorylation."
prerequisites: [anatomy/body-organization/levels-of-organization]
tags: [physiology, metabolism, atp, glycolysis, citric-acid-cycle, oxidative-phosphorylation, mitochondria]
aliases: [metabolismo energetico cellulare, respirazione cellulare, bioenergetica cellulare]
references:
  - title: "Cellular respiration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cellular_respiration"
    license: "CC-BY-SA-4.0"
    note: "Yields per stage, 2.5 ATP per NADH and 1.5 per FADH2, shuttles, 30 to 32 ATP per glucose, ΔG of −2880 kJ/mol for glucose oxidation, fermentation."
  - title: "Glycolysis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Glycolysis"
    license: "CC-BY-SA-4.0"
    note: "Ten steps in the cytosol, investment and payoff phases, PFK-1 as control point with ATP and AMP, substrate-level phosphorylation, lactate regenerating NAD+."
  - title: "Citric acid cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Citric_acid_cycle"
    license: "CC-BY-SA-4.0"
    note: "Mitochondrial matrix, citrate synthase step, 2 CO2, 3 NADH, 1 FADH2 and 1 GTP per turn, pyruvate dehydrogenase, anaplerosis, Krebs and Johnson 1937."
  - title: "Oxidative phosphorylation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Oxidative_phosphorylation"
    license: "CC-BY-SA-4.0"
    note: "Complexes I to IV, oxygen as final acceptor, ATP synthase, inhibitors (rotenone, cyanide, oligomycin), uncouplers, brown fat, Mitchell 1961 and Nobel 1978."
  - title: "Electron transport chain"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electron_transport_chain"
    license: "CC-BY-SA-4.0"
    note: "Protons translocated by complexes I, III and IV, none by complex II; ubiquinone and cytochrome c as mobile carriers; inner mitochondrial membrane."
  - title: "Adenosine triphosphate"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Adenosine_triphosphate"
    license: "CC-BY-SA-4.0"
    note: "ΔG°′ of hydrolysis −30.5 kJ/mol, about −57 kJ/mol in the cytoplasm, molar mass 507.18 g/mol, daily turnover of about body weight (about 100 mol)."
  - title: "Beta oxidation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Beta_oxidation"
    license: "CC-BY-SA-4.0"
    note: "Activation costing 2 ATP equivalents, carnitine shuttle, FADH2, NADH and acetyl-CoA per cycle, palmitate: 7 cycles, 8 acetyl-CoA, 106 ATP."
  - title: "Amino acid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Amino_acid"
    license: "CC-BY-SA-4.0"
    note: "Transamination to α-ketoglutarate, nitrogen to urea, glucogenic and ketogenic amino acids."
  - title: "Ketogenic amino acid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ketogenic_amino_acid"
    license: "CC-BY-SA-4.0"
    note: "Leucine and lysine exclusively ketogenic in humans, degraded to acetyl-CoA."
  - title: "Cori cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cori_cycle"
    license: "CC-BY-SA-4.0"
    note: "Lactate from muscle remade into glucose in the liver; 6 ATP spent for the 2 recovered."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Every cell spends energy all the time: it pumps ions across its membrane, builds proteins, copies DNA and, in muscle, pulls filaments past each other. Almost all of this work is paid for with one molecule, **adenosine triphosphate (ATP)**. Cells keep only a small stock of it, so they must regenerate it continuously from the food the body absorbs. **Cellular energy metabolism** is the set of pathways that does this: it takes glucose, fatty acids and amino acids apart, step by step, and uses the energy released to rebuild ATP from ADP and phosphate. This page follows that process from fuel to ATP and counts what each stage yields. It sits at the cellular level described in [Levels of organisation of the human body](../../anatomy/body-organization/levels-of-organization.md), and later pages on muscle contraction, the whole-body energy budget and the liver build on it.

## ATP as the energy currency

The picture to keep in mind is a rechargeable battery. ATP carries three phosphate groups; splitting off the last one gives ADP and inorganic phosphate (Pᵢ) and releases free energy:

$$
\mathrm{ATP} + \mathrm{H_2O} \longrightarrow \mathrm{ADP} + \mathrm{P_i}, \qquad \Delta G^{\circ\prime} = -30.5\unit{kJ/mol}.
$$

Here $\Delta G^{\circ\prime}$ is the standard Gibbs free-energy change at pH 7 (see [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md)), in kilojoules per mole of ATP. Inside a cell, where ATP is kept far more concentrated than ADP, the actual $\Delta G$ is larger in size, around $-57\unit{kJ/mol}$. A reaction that would not go on its own, such as attaching an amino acid to a growing protein, is made to go by coupling it to ATP hydrolysis so that the total $\Delta G$ is negative.

Metabolism runs the battery backwards: it couples the downhill oxidation of fuels to the uphill synthesis of ATP. The overall reaction for glucose is

$$
\mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2} \longrightarrow 6\,\mathrm{CO_2} + 6\,\mathrm{H_2O}, \qquad \Delta G \approx -2880\unit{kJ/mol}.
$$

Burning glucose in a flame releases this energy at once as heat. The cell instead releases it in small steps, and at several of them part of the energy is captured, either directly as ATP or as high-energy electrons carried by the coenzymes **NADH** and **FADH₂**. Those electrons are cashed in later, in the mitochondria.

## Glycolysis: glucose to pyruvate in the cytosol

**Glycolysis** is a chain of ten enzyme-catalysed reactions in the cytosol that splits one glucose (six carbons) into two pyruvate (three carbons each). It needs no oxygen.

In the first, *investment* half, the cell spends 2 ATP to phosphorylate the sugar and make it reactive; the phosphorylated six-carbon sugar is then cut into two three-carbon pieces. In the second, *payoff* half, each piece is oxidised: its electrons go to NAD⁺, forming NADH, and two phosphate groups per piece are transferred directly onto ADP. This direct transfer from a substrate to ADP is called **substrate-level phosphorylation**. Per glucose the payoff half gives 4 ATP and 2 NADH, so the net yield is **2 ATP and 2 NADH**.

The main control point is the enzyme phosphofructokinase-1, which catalyses one of the essentially irreversible steps. It is inhibited by ATP and activated by AMP, so glycolysis speeds up when the cell's energy charge falls and slows down when ATP is plentiful: a simple feedback loop at the molecular level.

**When oxygen is short.** Glycolysis consumes NAD⁺, and the supply of NAD⁺ in the cytosol is small. If the mitochondria cannot reoxidise NADH fast enough, as in a sprinting muscle, the enzyme lactate dehydrogenase reduces pyruvate to **lactate**, regenerating NAD⁺ so that glycolysis can keep making its 2 ATP. Cells that have no mitochondria, such as mature red blood cells, live on this route alone. Lactate is not waste: the liver takes it up and rebuilds glucose from it (the Cori cycle), at a cost of 6 ATP for each glucose made.

## Pyruvate oxidation and the citric acid cycle

When oxygen is available, pyruvate enters the mitochondrial matrix. The **pyruvate dehydrogenase complex** removes one carbon as CO₂, transfers electrons to NAD⁺ and attaches the remaining two-carbon acetyl group to coenzyme A, forming **acetyl-CoA**. Per glucose this gives 2 NADH and 2 CO₂.

Acetyl-CoA feeds the **citric acid cycle** (also called the Krebs cycle, after Hans Krebs, who identified it with William Johnson in 1937). The acetyl group joins the four-carbon oxaloacetate to form six-carbon citrate. Over eight steps, two carbons leave as CO₂ and oxaloacetate is regenerated, ready for the next turn. Each turn produces **3 NADH, 1 FADH₂ and 1 GTP** (equivalent to one ATP). One glucose gives two acetyl-CoA, so two turns.

The cycle makes very little ATP directly. Its real product is reduced coenzymes: by this point the carbon atoms of glucose have all left as CO₂, and almost all the energy that remains is stored in the electrons carried by NADH and FADH₂. The cycle uses no oxygen itself, but it stops without it, because its NAD⁺ and FAD can be regenerated only by the next stage.

## Oxidative phosphorylation: from electrons to ATP

The inner mitochondrial membrane holds the **electron transport chain**, four large protein complexes linked by two mobile carriers, ubiquinone in the membrane and cytochrome c in the space between the membranes. NADH hands its electrons to complex I; FADH₂ hands its electrons, through complex II, to ubiquinone. The electrons then pass through complex III and cytochrome c to complex IV, where they finally reduce **oxygen** to water. Oxygen is the last acceptor of the chain, and this is why we breathe.

As electrons fall in energy along the chain, complexes I, III and IV use the energy to pump protons out of the matrix; complex II pumps none. The usual count per pair of electrons is 4 protons at complex I, 4 at complex III and 2 at complex IV: 10 protons per NADH and 6 per FADH₂. The membrane is nearly impermeable to protons, so a gradient builds up, both of concentration and of electric potential. Peter Mitchell proposed in 1961 that this proton gradient is what links electron transport to ATP synthesis, the **chemiosmotic theory**, for which he received the 1978 Nobel Prize in Chemistry.

The protons return to the matrix through **ATP synthase**, a rotary enzyme: their flow turns a ring of subunits in the membrane, and the rotation drives conformational changes in the head of the enzyme that join ADP and Pᵢ. Making one ATP and exporting it to the cytosol costs a little under 4 protons in mammals. Dividing, one NADH supports about 2.5 ATP and one FADH₂ about 1.5. These are averages from measured ratios, not whole numbers fixed by chemistry, which is why different sources quote slightly different totals.

Blocking any part of the system shows how tightly it is coupled. Cyanide and carbon monoxide inhibit complex IV, rotenone complex I, oligomycin ATP synthase; in each case electron flow and ATP synthesis stop together. *Uncouplers*, by contrast, let protons leak back without passing through ATP synthase: electron transport races, but the energy appears as heat. Brown adipose tissue does this on purpose with its uncoupling protein, to keep the body warm.

![The four stages of cellular energy metabolism. Glucose is split to pyruvate in the cytosol; pyruvate, fatty acids and amino acids are converted to acetyl-CoA or cycle intermediates in the mitochondrial matrix; the citric acid cycle passes their electrons to NADH and FADH₂; the electron transport chain uses them to pump protons, and ATP synthase makes ATP. Yields in the glucose route are per glucose; β-oxidation is given per round.](../../../figures/physiology/cell-physiology/cellular-energy-metabolism-pathways.svg)

The figure summarises the route. Glycolysis is outside the mitochondrion; everything after pyruvate is inside, and fats and amino acids join the same central pathway.

## Fats and amino acids join the same pathway

**Fatty acids** are released from stored triglycerides and carried into the matrix by the carnitine shuttle, after an activation that costs the equivalent of 2 ATP. There, **β-oxidation** cuts them two carbons at a time; each round yields 1 NADH, 1 FADH₂ and 1 acetyl-CoA, which enters the citric acid cycle. Fatty acid oxidation therefore needs mitochondria and oxygen, and has no anaerobic fallback.

**Amino acids** are first stripped of their amino group, usually by transfer to α-ketoglutarate (transamination); the nitrogen ends up as urea, made in the liver. The remaining carbon skeletons enter at different points: some become pyruvate, some acetyl-CoA, some intermediates of the cycle itself. Those that can become glucose are called glucogenic; leucine and lysine are purely ketogenic, giving only acetyl-CoA or ketone bodies. Protein is normally a minor fuel, used heavily only in prolonged fasting.

## Worked example: counting the ATP from glucose and fat

**Glucose.** Add up the yields per glucose, using 2.5 ATP per NADH and 1.5 per FADH₂:

- glycolysis: 2 ATP, plus 2 NADH;
- pyruvate dehydrogenase: 2 NADH;
- citric acid cycle: 2 GTP, 6 NADH, 2 FADH₂.

Direct ATP and GTP: $2 + 2 = 4$. The 8 mitochondrial NADH give $8 \times 2.5 = 20$, the 2 FADH₂ give $2 \times 1.5 = 3$. The 2 NADH made in the cytosol cannot cross the inner membrane; their electrons are passed in by shuttles. The malate–aspartate shuttle delivers them to mitochondrial NADH (2.5 ATP each, giving 5), the glycerol-phosphate shuttle to the FADH₂ level (1.5 each, giving 3). Total: $4 + 20 + 3 + 5 = 32$ or $4 + 20 + 3 + 3 = 30$ ATP per glucose. Without oxygen the yield is the 2 ATP of glycolysis: aerobic metabolism gives 15 to 16 times more.

**Efficiency.** Storing 32 ATP at $30.5\unit{kJ/mol}$ each captures $32 \times 30.5 = 976\unit{kJ}$ of the $2880\unit{kJ}$ released, about 34 %. With the cellular value of $57\unit{kJ/mol}$ it is $1824/2880 \approx 63\,\%$. The rest becomes heat, which is part of how the body keeps warm.

**Palmitate.** This sixteen-carbon fatty acid goes through 7 rounds of β-oxidation, giving 8 acetyl-CoA, 7 NADH and 7 FADH₂. Each acetyl-CoA through the cycle gives $3 \times 2.5 + 1.5 + 1 = 10$ ATP, so $80$; the NADH and FADH₂ add $7 \times 2.5 + 7 \times 1.5 = 28$; activation costs 2. Net: $80 + 28 - 2 = 106$ ATP. Per gram, glucose (molar mass $180.16\unit{g/mol}$) gives $32/180.16 = 0.18\unit{mol}$ ATP, palmitate ($256.42\unit{g/mol}$) $106/256.42 = 0.41\unit{mol}$, about 2.3 times as much. This matches the familiar food values of about 17 kJ per gram for carbohydrate and 37 kJ per gram for fat: fat carbons are more reduced, so they carry more electrons to the chain.

## Checking the numbers

A whole-body check: an adult recycles roughly 100 mol of ATP a day. At $507.18\unit{g/mol}$ that is about 51 kg of ATP, close to the body's own mass, even though the body holds only of the order of 0.1 mol (some 50 g) at any moment, so each ATP molecule is recycled roughly a thousand times a day. Making 100 mol of ATP at 32 per glucose needs $100/32 = 3.1\unit{mol}$ of glucose, or 563 g, releasing $3.1 \times 2880 \approx 9000\unit{kJ}$. That is the order of a typical adult's daily energy expenditure, so the stoichiometry and the whole-body budget are consistent. Atoms balance too: six carbons enter as glucose and six leave as CO₂ (two at pyruvate dehydrogenase, four in two turns of the cycle), and the six O₂ taken up accept the 24 electrons carried by the 10 NADH and 2 FADH₂ (12 pairs).

## Common mistakes

- **"Glycolysis makes 4 ATP."** It makes 4 but spends 2; the net is 2.
- **"The citric acid cycle uses oxygen."** It does not use O₂ directly; it stops without oxygen because NAD⁺ and FAD are regenerated only by the electron transport chain.
- **"38 ATP per glucose."** This older textbook figure assumed 3 ATP per NADH and 2 per FADH₂ and ignored the cost of transport; measured values give 30 to 32.
- **"The CO₂ we exhale comes from the oxygen we breathe."** The carbon in CO₂ comes from the fuel; the oxygen we breathe ends up in water.
- **"Lactate causes fatigue and is waste."** Lactate production keeps glycolysis running, and lactate is reused by the liver and by other tissues.

## Connections

The pathways here are the energy supply for the cross-bridge cycle in *Sliding filament mechanism*, where ATP hydrolysis drives filament sliding. Summed over all cells, the heat released and the ATP spent give the basal metabolic rate of *Energy balance and metabolic rate*, and the liver's role in storing glucose and remaking it from lactate and amino acids is the subject of *Metabolic functions of the liver*. The thermodynamics behind the coupling of reactions is on the page [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md).
