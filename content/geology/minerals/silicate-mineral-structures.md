---
id: geology/minerals/silicate-mineral-structures
title: "Silicate mineral structures"
summary: "How silicon-oxygen tetrahedra link into isolated, chain, sheet and framework silicates, and why this controls cleavage and melting."
prerequisites: [geology/minerals/what-is-a-mineral, inorganic-chemistry/solid-state-chemistry/silicates-and-glass]
tags: [mineralogy, silicates, crystal-structure, cleavage, polymerisation]
aliases: ["struttura dei silicati", "classificazione dei silicati", "nesosilicati, inosilicati, fillosilicati, tectosilicati"]
references:
  - title: "Silicate mineral"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Silicate_mineral
    license: CC-BY-SA-4.0
    note: "Checked: seven structural groups with Greek names, anion formulas and examples, 1:1 and 2:1 sheet minerals, frameworks as nearly 75 percent of the crust."
  - title: "Mineral"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mineral
    license: CC-BY-SA-4.0
    note: "Checked: shares of feldspar, quartz and pyroxene, aluminium in tetrahedra, hardness and bonding of sheet silicates, six-fold silicon in stishovite."
  - title: "Pyroxene"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Pyroxene
    license: CC-BY-SA-4.0
    note: "Checked: chains bound in pairs as I-beams, weaker bonding between the beams as the cause of cleavage."
  - title: "Amphibole"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Amphibole
    license: CC-BY-SA-4.0
    note: "Checked: double chains, I-beams, gaps as points of weakness, essential hydroxyl or halogen, oblique cleavage."
  - title: "Mica"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mica
    license: CC-BY-SA-4.0
    note: "Checked: layers of two tetrahedral sheets and one octahedral sheet, layer charge, interlayer cations and perfect basal cleavage."
  - title: "Olivine"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Olivine
    license: CC-BY-SA-4.0
    note: "Checked: close-packed oxygens, melting near 1900 °C for forsterite and 1200 °C for fayalite, rapid weathering, density."
  - title: "Bowen's reaction series"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bowen%27s_reaction_series
    license: CC-BY-SA-4.0
    note: "Checked: order from olivine to quartz between about 1200 and 600 °C, and the parallel order of weathering."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Mica peels into sheets thin enough to see through. Hornblende breaks into long prisms with slanting sides. Olivine and quartz break like glass, with no preferred direction. All four are built mainly of the same unit, a silicon atom surrounded by four oxygens. What differs is how these tetrahedra are joined.

The guiding idea is simple: **a silicate is a strong skeleton of linked tetrahedra, with metal ions filling the spaces and holding the parts together**. A crack avoids the skeleton if it can. So the shape of the skeleton can be read from the way a mineral breaks. Its effect on melting is real too, but less direct, and is often oversimplified.

## The structural groups

The page on [silicates and glass](../../inorganic-chemistry/solid-state-chemistry/silicates-and-glass.md) shows how the number of shared corners per tetrahedron fixes the ratio of oxygen to silicon. Mineralogists name the groups by the shape that results:

| Group | Skeleton | Si : O | Corners shared | Examples | Usual cleavage |
|---|---|---|---|---|---|
| nesosilicates | isolated tetrahedra | 1 : 4 | 0 | olivine, garnet, zircon | poor or none |
| sorosilicates | pairs | 2 : 7 | 1 | epidote (with single tetrahedra) | varies |
| cyclosilicates | rings | 1 : 3 | 2 | beryl, tourmaline | poor |
| inosilicates | single chains | 1 : 3 | 2 | pyroxenes | two, near $90^\circ$ |
| inosilicates | double chains | 4 : 11 | 2 and 3 | amphiboles | two, $56^\circ$ and $124^\circ$ |
| phyllosilicates | sheets | 2 : 5 | 3 | micas, clays, talc | one, perfect |
| tectosilicates | framework | 1 : 2 | 4 | quartz, feldspars | none in quartz, two in feldspar |

Framework silicates make up almost three quarters of the crust, with feldspars alone about half and quartz about 12%. Pyroxenes are about 10%.

In the ratios, "Si" means every atom at the centre of a tetrahedron. **Aluminium** often takes silicon's place there. Since $\mathrm{Al^{3+}}$ carries one charge less than $\mathrm{Si^{4+}}$, each replacement makes the skeleton more negative by one unit, and an extra positive ion must enter. That is why feldspar, $\mathrm{KAlSi_3O_8}$, contains potassium although its framework shares all corners just as quartz does.

## Where the weak links are

**Chains.** In pyroxene, single chains run the length of the crystal. The tetrahedra of a chain all point the same way. Two chains face each other, points inward, with small ions such as $\mathrm{Mg^{2+}}$ bound tightly between them. Seen end on, such a pair looks like a steel **I-beam**. Larger or less tightly bound ions join one beam to the next. A crack passes between the beams, never through them, and so descends a staircase. On the scale of a hand specimen the staircase is a flat plane.

The angle follows from the size of the steps. Let the beams repeat every distance $b$ sideways and every $h = a\sin\beta$ in height, where $a$, $b$ and $\beta$ are the cell edges and angle of the monoclinic crystal, and let successive layers be shifted by $b/2$. Each step is $b/2$ across and $h/2$ up, so the plane is inclined at $\arctan(h/b)$, and the two mirror-image planes meet at

$$
\theta = 2\arctan\frac{a\sin\beta}{b}.
$$

- *Diopside*, a pyroxene: $a = 0.975\unit{nm}$, $b = 0.890\unit{nm}$, $\beta = 105.6^\circ$. Then $h = 0.939\unit{nm}$ and $\theta = 93^\circ$, or $87^\circ$ for the supplementary angle.
- *Tremolite*, an amphibole: $a = 0.986\unit{nm}$, $b = 1.805\unit{nm}$, $\beta = 104.8^\circ$. Then $h = 0.953\unit{nm}$ and $\theta = 56^\circ$, or $124^\circ$.

![Pyroxene and amphibole seen along their chains, with cell dimensions to the same scale. Each grey shape is a pair of chains, drawn in schematic outline. Cleavage cracks (solid and dashed) step between the pairs; dotted lines show their mean directions. Doubling the chains doubles the width of the beams but not their height, which flattens the staircase](../../../figures/geology/minerals/chain-silicate-cleavage.svg)

Joining the chains in twos doubles $b$ and leaves $h$ almost unchanged. This one change turns a nearly square prism into a diamond-shaped one, the difference a geologist looks for with a hand lens.

**Sheets.** The tetrahedral sheet (T) is always joined to a sheet of octahedra (O), in which $\mathrm{Al^{3+}}$ or $\mathrm{Mg^{2+}}$ has six oxygen or hydroxyl neighbours. How the resulting layers are held to one another decides how the mineral behaves:

- *talc*, T-O-T: the layers are neutral and held by [van der Waals forces](../../general-chemistry/chemical-bonding/intermolecular-forces.md). Its Mohs hardness is 1;
- *kaolinite*, T-O: hydroxyl groups of one layer form [hydrogen bonds](../../general-chemistry/chemical-bonding/hydrogen-bonding.md) to the next. Its group has hardness 2 to 4;
- *muscovite mica*, $\mathrm{KAl_2(AlSi_3O_{10})(OH)_2}$: one tetrahedron in four holds aluminium, so each T-O-T layer has a charge of $-1$ per formula, and $\mathrm{K^+}$ ions between layers bind them. The hardness is 2 to 2.5 and the flakes are elastic.

In all three the bonds inside a layer are far stronger than those between layers, which gives one perfect cleavage.

**Isolated tetrahedra and frameworks.** In olivine the metal ions bind the tetrahedra about equally in all directions. In quartz every direction crosses strong Si-O-Si links. Neither has an easy plane. Feldspar shows that a framework need not be uniform: its links are fewer across certain planes, and it cleaves along two of them at nearly $90^\circ$.

## Melting: the skeleton is only half the story

It is tempting to say that the more linked the skeleton, the higher the melting point. The numbers refute it. Forsterite, $\mathrm{Mg_2SiO_4}$, has isolated tetrahedra and melts at almost $1900\unit{^\circ C}$. Silica, fully linked, melts at $1713\unit{^\circ C}$ as cristobalite, its high-temperature form. Fayalite, $\mathrm{Fe_2SiO_4}$, has the *same* structure as forsterite and melts at about $1200\unit{^\circ C}$.

Three effects have to be separated.

1. **The metal ions.** Where tetrahedra are isolated, melting means loosening metal-oxygen bonds. $\mathrm{Mg^{2+}}$ is a little smaller than $\mathrm{Fe^{2+}}$ and holds oxygen more strongly, hence the $700\unit{^\circ C}$ between the two olivines.
2. **The melt.** A crystal melts when its liquid becomes the more stable phase. A framework can melt while many links survive in the liquid. Such liquids are viscous: magma rich in silica flows with difficulty, and magma rich in magnesium and iron flows easily.
3. **The mixture.** Rocks contain several minerals, which together begin to melt below the melting point of any of them, as in a [phase diagram](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md) with a eutectic. Water lowers the temperature further, and micas and amphiboles, which contain hydroxyl, release it when they break down.

What does follow the skeleton is the *order of crystallisation* from a cooling basaltic magma, between about $1200$ and $600\unit{^\circ C}$. Among the dark minerals it runs olivine, pyroxene, amphibole, biotite: isolated, single chain, double chain, sheet. Quartz comes last. Early crystals take little silica, so the remaining liquid grows richer in it and its tetrahedra become more linked. This is [Bowen's reaction series](../igneous-rocks-and-volcanism/bowens-reaction-series.md). It concerns a changing liquid, not the melting points of pure minerals.

## Density: a surprising comparison

Forsterite ($3.2\unit{g/cm^3}$) is denser than quartz ($2.65\unit{g/cm^3}$). Is its structure more tightly packed? Divide the molar volume by the number of oxygens, the largest common ion:

$$
\frac{140.7}{3.2\times4} = 11.0\unit{cm^3/mol},\qquad \frac{60.08}{2.65\times2} = 11.3\unit{cm^3/mol}.
$$

Per oxygen, quartz takes only 3% more room. But forsterite carries $35.2\unit{g}$ of matter per mole of oxygen against $30.0\unit{g}$, which is 17% more. The product, $1.17\times1.03 = 1.21$, is the density ratio. Most of the difference comes from the metal ions tucked among the oxygens. Under the pressures of the deep mantle packing does matter: silicon itself then takes six oxygen neighbours, as in stishovite.

## How the structures are known

Cleavage and crystal shape gave the first hints. The proof came from [X-ray diffraction](../../condensed-matter-physics/crystal-structure/bragg-and-laue-diffraction.md), which locates the atoms. Under the [petrographic microscope](optical-mineralogy.md) the angles of pyroxene and amphibole can be measured on grains a fraction of a millimetre wide.

## Common mistakes and limits

- **Deducing the structure from the formula alone.** Rings and single chains have the same ratio 1 : 3. Aluminium must be counted in the tetrahedra only when it sits there.
- **Picturing a silicate as separate anions in a box of cations.** The bonds between oxygen and the metals are also strong; "isolated" refers only to the links between tetrahedra.
- **Expecting angles to be exactly $90^\circ$.** Pyroxenes range from about $88^\circ$ to $92^\circ$ in most descriptions, and the value moves with composition and with the plane in which it is seen.
- **Reading cleavage as softness.** Hardness and cleavage are distinct: feldspar cleaves well and has hardness 6.

Under surface conditions the early-crystallising minerals weather fastest and quartz slowest. More links between tetrahedra help to explain this, since Si-O-Si bridges resist water better than bonds to magnesium or iron. Composition, temperature and grain size also matter.

## Connections

Exchange of ions within a fixed skeleton is the subject of [solid solution in minerals](solid-solution-in-minerals.md). The individual families are described in [feldspars and quartz](feldspars-and-quartz.md), [olivine, pyroxenes, amphiboles and micas](ferromagnesian-silicates.md) and [clay minerals](clay-minerals.md).
