---
id: geology/minerals/what-is-a-mineral
title: What is a mineral
summary: The definition of a mineral as a natural, solid, crystalline substance of defined composition, how its chemical formula reflects its structure and bonding, and how minerals differ from rocks, glasses and mineraloids.
prerequisites: [general-chemistry/chemical-bonding/ionic-bonding]
tags: [geology, mineralogy, crystallography]
aliases: [minerale, mineraloide, specie mineralogica]
references:
  - title: "Mineral"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mineral
    license: CC-BY-SA-4.0
    note: Checked the IMA criteria, mercury and ice, obsidian and opal as mineraloids, quartz and stishovite, the olivine and plagioclase series, coupled substitution and silicates in the crust.
  - title: "Lattice Structures in Crystalline Solids"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68773/index.cnxml
    license: CC-BY-4.0
    note: Checked that sodium chloride has chloride ions on a face-centred cubic lattice with sodium in the octahedral holes, and the ionic radii of 102 pm and 181 pm.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Pick up a pebble and it is almost certainly made of minerals: small crystals of a few kinds, packed together. A mineral is the basic material unit of geology in the way a chemical compound is the basic unit of chemistry, but with two extra requirements. It must have been made by nature, not in a laboratory, and its atoms must sit in a regular, repeating arrangement. Those requirements matter because the arrangement of atoms, not just their identity, sets almost everything a geologist can observe: the shape of crystals, how they break, how hard they are and how they respond to heat and pressure. Two minerals with the same formula but different structures are different minerals, and a natural glass with the composition of a mineral is not one at all.

## The definition

The body that decides which substances count as mineral species is the International Mineralogical Association (IMA). Its working definition has four parts. A mineral is **formed by natural geological processes**, on Earth or on another body; compounds made only by people, such as tungsten carbide, or only inside living organisms, such as the aragonite of a seashell, are excluded, although substances derived from such material can qualify if geological processes took part in forming them. It is **solid** in its natural occurrence. It has an **ordered atomic arrangement**, which in practice means it is crystalline. And it has a **fairly well-defined chemical composition**, expressed by a formula that may allow for some variation.

Each part has edge cases. Native mercury is liquid at the Earth's surface yet keeps its place on the list because it was named before the present rules; liquid water is not a mineral, but ice is. The IMA approved several thousand species, a number that grows each year as new ones are described, but a few dozen make up nearly all the rock we see. Some authors also want a mineral to be stable at room temperature, but the IMA requires only that the structure and composition can be determined.

![Decision chart for the mineral definition: a natural material is tested in turn for natural geological origin, solidity, an ordered atomic arrangement and a well-defined composition; failing each test gives a different outcome, from synthetic or biogenic solids to liquids, amorphous mineraloids such as obsidian and opal, and rocks such as granite that are aggregates of several minerals.](../../../figures/geology/minerals/mineral-or-not.svg)

## Formula, structure and bonding

A mineral formula is a statement about the crystal structure. Halite, $\mathrm{NaCl}$, is the simplest example. As the page on [ionic bonding](../../general-chemistry/chemical-bonding/ionic-bonding.md) explains, sodium gives an electron to chlorine and the resulting ions attract each other in all directions. Nothing in that attraction picks out a particular partner, so the ions do not form molecules; they pack into the arrangement that brings opposite charges close and keeps like charges apart. In halite the chloride ions sit on a face-centred cubic lattice and the smaller sodium ions occupy the octahedral holes between them, so each ion has six neighbours of the opposite charge. The formula $\mathrm{NaCl}$ is not a molecule but the ratio of ions in the repeating unit, fixed by charge neutrality.

Most rock-forming minerals are silicates, whose basic unit is a silicon ion surrounded by four oxygen ions at the corners of a tetrahedron. The bonding between silicon and oxygen has a large covalent share, so the tetrahedra behave as tight units; the bonds between the tetrahedra and other cations such as magnesium, iron, calcium, sodium and potassium are more ionic. How the tetrahedra share corners, in isolated units, chains, sheets or three-dimensional frameworks, is the subject of *silicate mineral structures*. Silicates make up the great majority of the crust, with quartz, the feldspars, micas, amphiboles, pyroxenes and olivines as the main rock-forming members, alongside the carbonate calcite.

Because ions of similar size and charge can replace one another, many formulas allow variable proportions. Olivine is written $\mathrm{(Mg,Fe)_2SiO_4}$: magnesium and iron share the same sites in any proportion, and the end-members forsterite, $\mathrm{Mg_2SiO_4}$, and fayalite, $\mathrm{Fe_2SiO_4}$, are named separately. That is a solid solution, treated in *solid solution in minerals*.

## Same composition, different minerals

The structural part of the definition has a striking consequence. Silicon dioxide, $\mathrm{SiO_2}$, occurs naturally as quartz, as the high-temperature forms tridymite and cristobalite, as coesite and, at the highest pressures, as stishovite, in which silicon is surrounded by six oxygens instead of four. Each is a separate mineral, a *polymorph* of the same compound. Carbon gives the most familiar pair, graphite and diamond, with nothing in common in their properties except their composition. The aluminosilicates kyanite, andalusite and sillimanite, all $\mathrm{Al_2SiO_5}$, differ in the coordination of aluminium and record the pressure and temperature at which a metamorphic rock formed.

## Checking a formula and a structure

Two short calculations show how much a formula and a lattice encode. First, charge balance in plagioclase feldspar. Albite is $\mathrm{NaAlSi_3O_8}$: charges $+1 + 3 + 3\times4 = +16$ against $8 \times (-2) = -16$. Anorthite is $\mathrm{CaAl_2Si_2O_8}$: $+2 + 2\times3 + 2\times4 = +16$, again balanced. Replacing $\mathrm{Na^+}$ by $\mathrm{Ca^{2+}}$ adds one positive charge, so one $\mathrm{Si^{4+}}$ must be replaced by $\mathrm{Al^{3+}}$ at the same time. This *coupled substitution* is why albite and anorthite form a continuous series in nature.

Second, the density of halite from its structure. With ionic radii of $102\unit{pm}$ for sodium and $181\unit{pm}$ for chloride, and the ions touching along the cube edge, the edge of the cubic cell is $a = 2(102 + 181)\unit{pm} = 566\unit{pm}$. A face-centred cubic cell holds four chloride ions and four sodium ions, that is four formula units. With the molar mass of $\mathrm{NaCl}$, $58.44\unit{g/mol}$,

```python
NA, M = 6.022e23, 58.44           # 1/mol, g/mol
a = 2 * (102 + 181) * 1e-10       # cell edge in cm (1 pm = 1e-10 cm)
rho = 4 * M / (NA * a**3)
print(f"a = {a*1e10:.0f} pm, density = {rho:.2f} g/cm^3")
```

```output
a = 566 pm, density = 2.14 g/cm^3
```

The answer, a little over twice the density of water, is the right size for a salt crystal, and it comes entirely from the ion sizes and the packing. As a check on units, $\mathrm{g/mol}$ divided by $\mathrm{mol^{-1}}\,\mathrm{cm^3}$ gives $\mathrm{g/cm^3}$. Tabulated radii are themselves derived from measured lattices, so the agreement is a consistency check rather than an independent prediction.

## Rocks, glasses and mineraloids

A **rock** is an aggregate of one or more minerals or mineraloids, coherent at a scale large enough to be mapped. Limestone may be almost entirely calcite, quartzite almost entirely quartz, while granite is defined by its proportions of quartz, alkali feldspar and plagioclase. A rock has no single formula and no single crystal structure, so it fails the definition of a mineral even when each grain in it passes. Coal is a rock built mostly of organic carbon and contains few minerals.

A **mineraloid** is a natural solid that resembles a mineral but lacks an ordered structure. Obsidian is volcanic glass: lava that cooled too quickly for crystals to grow, so its atoms are frozen in a disordered arrangement like that of a liquid. Opal is hydrated silica, again without long-range atomic order. Both have chemical compositions close to those of minerals, but the missing order means they have no cleavage, break with curved fractures and lack a definite melting point.

## Common misconceptions

"Mineral" in nutrition means a chemical element in the diet, such as iron or calcium, which is a different use of the word. Gemstone names are often varieties, not species: amethyst is purple quartz. A substance does not stop being a mineral when made synthetically; it is the synthetic sample that is not a mineral, while the species stays on the list. Conversely, being natural and solid is not enough: obsidian, amber and coal are natural solids but not minerals. Finally, two samples with the same formula are not necessarily the same mineral, as the silica polymorphs show.

## Where this leads

This page rests on the picture of ionic and partly covalent bonding. The pages that follow build on the definition: *crystal systems and symmetry of minerals* describes the ordered arrangement in terms of symmetry, *physical properties of minerals* shows how structure becomes hardness, cleavage and lustre, and *silicate mineral structures* explains how the linking of tetrahedra produces the main mineral families.
