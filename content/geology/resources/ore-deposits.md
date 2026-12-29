---
id: geology/resources/ore-deposits
title: "Ore-forming processes"
summary: "How metals are concentrated: magmatic segregation, porphyry and vein deposits, volcanogenic massive sulfides and grade-tonnage."
prerequisites: [geology/resources/hydrothermal-systems, geology/igneous-rocks-and-volcanism/magmatic-differentiation]
tags: [ore-deposits, porphyry-copper, massive-sulfides, economic-geology, hydrothermal]
aliases: ["giacimenti minerari", "metallogenesi", "genesi dei giacimenti"]
references:
  - title: "Ore genesis"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ore_genesis
    license: CC-BY-SA-4.0
    note: "Checked: source, transport and trap; crystal settling and sulfide immiscibility; causes of sulfide deposition; Lindgren's classes; lode gold; skarns; ambiguous classifications."
  - title: "Porphyry copper deposit"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Porphyry_copper_deposit
    license: CC-BY-SA-4.0
    note: "Checked: depth 1 to 6 km, alteration zones, lowest economic grade, main copper source, 62 percent eroded, global copper estimate, arc setting, supergene enrichment, Northparkes."
  - title: "Volcanogenic massive sulfide ore deposit"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Volcanogenic_massive_sulfide_ore_deposit
    license: CC-BY-SA-4.0
    note: "Checked: stockwork, mound and apron, metal and alteration zones, extensional settings, sizes (80 percent between 0.1 and 10 Mt), density, Kidd Mine age, difference from SEDEX."
  - title: "Hydrothermal vent"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hydrothermal_vent
    license: CC-BY-SA-4.0
    note: "Checked: sulfides precipitate when vent fluid meets cold seawater; up to 24,000 micromolar of dissolved iron at the Rainbow field."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Copper is present in almost every rock, but at tens of grams per tonne, far too little to pay for digging it out. An ore deposit is a place where nature has already done most of the work of concentration. No exotic process is needed. A deposit forms when an ordinary one, such as crystals sinking in a magma or hot water flowing through cracks, gathers metal from a large volume of rock and drops it in a small one. Geologists therefore ask the same three questions of every deposit. Where did the metal come from? What carried it? And what made the carrier let go?

## Ore, grade and enrichment

An **ore** is rock from which a metal or mineral can be extracted at a profit. The definition is partly economic: the same rock can become ore, or stop being ore, when prices or techniques change. The **grade** is the mass fraction of metal, in per cent or, for gold, in grams per tonne. The worthless minerals mixed with the ore minerals are the **gangue**.

The **enrichment factor** is the grade divided by the average abundance in the crust. For copper that average is roughly $60$ parts per million by mass. Large copper deposits can be worked at grades as low as $0.15\%$, an enrichment of $25$. A deposit at $0.5\%$ is enriched $83$ times.

Three elements make a deposit: a **source** that releases metal, a **transport** path, and a **trap** where the metal is dropped. The largest deposits need all three to be efficient at the same time.

## Ores made inside magma

During [magmatic differentiation](../igneous-rocks-and-volcanism/magmatic-differentiation.md) two processes can separate ore.

- **Crystal settling.** Dense crystals of chromite or magnetite form in the melt and collect in layers in the lower part of an intrusion.
- **Sulfide immiscibility.** If a mafic or ultramafic magma has more sulfur than it can dissolve, drops of sulfide liquid separate, as oil does from water. Nickel, copper and platinum strongly prefer the sulfide, and the dense drops sink and gather. Cooling alone rarely brings this about, so most models add sulfur from the surrounding rocks.

How rich can the sulfide become? Let the **partition coefficient** $D = C_\text{sul}/C_\text{sil}$ be the ratio of metal concentrations in sulfide and silicate liquid at equilibrium. If a mass $R$ of silicate magma equilibrates with a unit mass of sulfide, and the mixture starts with concentration $C_0$ throughout, conservation of metal gives

$$
(R+1)\,C_0 = C_\text{sul} + R\,\frac{C_\text{sul}}{D}
\quad\Longrightarrow\quad
C_\text{sul} = C_0\,\frac{D\,(R+1)}{R + D} .
$$

Take $C_0 = 100$ parts per million and $D = 1000$ as round values. With $R = 100$ the sulfide contains $0.9\%$ metal by mass, with $R = 1000$ it contains $5\%$, and with $R = 10\,000$ it contains $9.1\%$. If $R$ is much smaller than $D$, the sulfide has used up the metal available. If it is much larger, the grade tends to $D\,C_0 = 10\%$. A little sulfide that meets much magma, for instance in a conduit through which magma keeps flowing, makes the best ore.

## Ores made by hot water

Most metal deposits formed by hot water contain [sulfide minerals](../minerals/non-silicate-mineral-groups.md). The [hydrothermal fluid](hydrothermal-systems.md) may be seawater, rain, trapped brine, water released by metamorphism or water released by magma. Pure water carries little metal. Salty water carries much more, because chloride, and for gold often dissolved sulfur, binds the metal in soluble [complexes](../../inorganic-chemistry/coordination-chemistry/stability-of-complexes.md). Metal is dropped where the complexes become unstable. Four causes are common: cooling, loss of pressure, boiling, and reaction with the wall rock, especially limestone or iron-rich rock. If the fluid meets such a trap in one place for a long time, ore accumulates.

**Veins** are fractures filled in this way. Quartz veins with gold in mountain belts are thought to come from water released by basalt as it is metamorphosed. *Epithermal* veins form within about $1.5\unit{km}$ of the surface, at up to $200$ to $300\unit{^\circ C}$ depending on the author, often where the fluid boils. Where magmatic fluid reacts with limestone, the deposit is a **skarn**.

## Porphyry deposits

Porphyry deposits are the main source of copper and of molybdenum. They are huge and poor, and lie mostly above [subduction zones](../tectonics-and-mountain-building/subduction-zones.md), typically formed at depths of $1$ to $6\unit{km}$. The sequence is as follows.

1. A large body of water-bearing, oxidised magma gathers several kilometres down.
2. Small stocks rise from its roof. As the magma decompresses and crystallises, water can no longer stay dissolved and separates, taking copper, sulfur and chlorine with it.
3. The pressure of the fluid cracks the rock into a dense network of thin veins, a **stockwork**.
4. The fluid cools and copper sulfides precipitate in the cracks and between the grains.

The fluid also changes the rock in shells. A central *potassic* zone, with new biotite and potassium feldspar, holds most of the ore; a zone of quartz and white mica often lies outside or overprints it; an outer zone has green chlorite and epidote. The shells are a target much larger than the ore, and guide explorers to it. Later, rain can dissolve copper near the surface and redeposit it below the water table: **supergene enrichment**.

![Left: sketch, not to scale, of the shells around a porphyry stock, with 1 the potassic zone, 2 quartz and white mica and 3 chlorite and epidote; dark lines are veins. Centre: sketch of a massive sulfide mound above its feeder zone, with arrows for the circulating seawater. Right: tonnage above the cut-off grade (solid, left scale) and its mean grade (dashed, right scale) for a model deposit of 1000 Mt with an average of 0.5 percent copper and lognormal grades; not data from a real mine](../../../figures/geology/resources/porphyry-vms-and-grade-tonnage.svg)

**A budget.** Let a deposit contain $1\unit{Gt}$ of rock at $0.5\%$, that is $5\times10^{9}\unit{kg}$ of copper. If the magma held $50$ parts per million and gave up half, the source weighed $5\times10^9/(25\times10^{-6}) = 2\times10^{14}\unit{kg}$, or $77\unit{km^3}$ at $2600\unit{kg/m^3}$. The visible stocks are far smaller, which suggests that a large hidden chamber fed them. If the magma contained $4\%$ water, all $8\times10^{12}\unit{kg}$ of it had to carry $625$ parts per million of copper. The inputs are assumed round values, so only the order of magnitude counts: tens of cubic kilometres or more.

## Massive sulfides on the sea floor

**Volcanogenic massive sulfide** (VMS) deposits are ancient black smoker fields, rich in zinc, copper, lead, silver and gold. Seawater sinks through hot volcanic rock, loses oxygen, leaches metals and rises. Where it meets cold seawater, sulfides fall out at once. A typical deposit has a cone of veins and altered rock below (the *stringer* zone), a mound of nearly solid sulfide, mostly pyrite, and a thin *apron* of bedded sulfide and chert around it. Copper is concentrated near the hot core, zinc and lead further out.

They form where the crust is being stretched: ridges, back-arc basins and rifted arcs. About $80\%$ of known deposits are between $0.1$ and $10\unit{Mt}$, small beside a large porphyry, but usually richer. The Kidd deposit in Ontario formed on a sea floor $2.7$ billion years ago.

## Grade and tonnage

A deposit has no single size. The grade varies from block to block, and miners choose a **cut-off grade** below which rock is left. Raising it means less ore but of better grade. In the model of the figure, whose grades follow a lognormal distribution (their logarithms are normally distributed), a cut-off of $0.3\%$ leaves $648\unit{Mt}$ at $0.66\%$, with $86\%$ of the copper. A cut-off of $0.5\%$ leaves $363\unit{Mt}$ at $0.88\%$, with only $64\%$. Tonnage and grade therefore mean little unless the cut-off is stated with them. As a real case, Northparkes in Australia is reported at $63\unit{Mt}$ with $1.1\%$ copper, which is $0.69\unit{Mt}$ of metal.

## Common mistakes and limits

- **"Rich rock is ore."** A few tonnes of brilliant mineral are a specimen. Size, depth, shape and price decide.
- **Forgetting preservation.** By one model estimate, $62\%$ of the porphyry deposits formed in the last $540$ million years have been eroded. Most large ones known are younger than $20$ million years, partly because old mountain belts have lost theirs and perhaps partly because explorers looked elsewhere less.
- **Taking classes as sharp.** Many deposits combine processes, and hybrids between VMS and purely sedimentary types exist.
- Metals can also be concentrated by rivers, weathering and the sea: see [placer and sedimentary deposits](sedimentary-ore-deposits.md).
