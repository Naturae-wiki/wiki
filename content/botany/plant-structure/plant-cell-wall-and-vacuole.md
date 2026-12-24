---
id: botany/plant-structure/plant-cell-wall-and-vacuole
title: "Plant cell wall and vacuole"
summary: "The cellulose wall and the large vacuole of plant cells, the turgor pressure they create together, and how cells grow against the wall."
prerequisites: [microbiology/bacteria/prokaryotic-and-eukaryotic-cells, physiology/cell-physiology/osmosis-and-cell-volume]
tags: [botany, cell-wall, vacuole, turgor, cellulose, cell-growth]
aliases: [parete cellulare vegetale, vacuolo centrale, turgore cellulare]
references:
  - title: "Cell wall"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cell_wall"
    license: "CC-BY-SA-4.0"
    note: "Middle lamella, primary and secondary wall, thickness from 0.1 µm, cellulose, hemicellulose, pectin, lignin, composition of wood walls, pore limit 30-60 kDa, acid growth and expansins."
  - title: "Concepts of Biology, Eukaryotic Cells"
    author: "Samantha Fowler, Rebecca Roush, James Wise"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m45432/index.cnxml"
    license: "CC-BY-4.0"
    note: "Central vacuole fills most of the cell, stores and degrades, enlarges the cell without more cytoplasm; plasmodesmata; wilting."
  - title: "Biology 2e, Transport of Water and Solutes in Plants"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66600/index.cnxml"
    license: "CC-BY-4.0"
    note: "Typical turgor of 0.6-0.8 MPa, up to 1.5 MPa in a well-watered plant; loss of turgor at wilting."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A bicycle tyre is firm because air presses outwards on a casing that resists stretching. Remove the air and the casing is limp; remove the casing and the inner tube swells until it bursts. A young plant cell is firm for the same reason. The casing is the **cell wall**, a thin fabric of cellulose outside the plasma membrane. What presses on it is water, drawn in by dissolved solutes, most of them held in a large **vacuole**. The pressure is called **turgor**.

Wall and vacuole are best understood together. The wall makes high pressure safe; the vacuole makes large size cheap; and a controlled weakness of the wall turns pressure into growth.

## The wall: a fabric in three layers

Between two neighbouring cells lies the **middle lamella**, rich in pectin, which glues them together. On its inner side each cell builds a **primary wall** while it grows. Some cells, after they stop growing, add a thicker **secondary wall** between the primary wall and the plasma membrane. Plant walls range from about $0.1\unit{\mu m}$ to several micrometres in thickness.

The primary wall is a composite material. Its strong element is **cellulose**: long unbranched chains of glucose, packed side by side by hydrogen bonds into **microfibrils**. Enzyme complexes in the plasma membrane spin the microfibrils directly into the wall. Around them lies a softer matrix of **hemicelluloses**, which bind to cellulose, and **pectins**, which form a hydrated gel. The matrix polysaccharides are made in the Golgi apparatus and exported in vesicles. The wall also contains a few per cent of structural protein.

Secondary walls contain more cellulose and, in wood, **lignin**, a phenolic polymer that fills the spaces, drives out water and makes the wall rigid. One published range for wood is 35–50% cellulose, 20–35% xylan and 10–25% lignin.

An ordinary primary wall is not the barrier that selects what enters. Water, ions, sugars and small proteins pass through its pores, with a limit estimated at 30–60 kDa; selection happens at the plasma membrane. **Plasmodesmata**, fine channels lined by membrane, cross the wall and join the cytoplasm of neighbouring cells.

## The vacuole: volume at a low price

In a mature plant cell the vacuole often fills most of the volume and presses the cytoplasm into a thin layer against the wall. Its membrane, the **tonoplast**, carries proton pumps. They make the vacuole more acidic than the cytosol, and the proton gradient drives the uptake of ions, sugars and other solutes. The vacuole also stores pigments, defensive compounds and wastes, and contains enzymes that digest macromolecules.

Its greatest effect is on size. Take a cylindrical cell $100\unit{\mu m}$ long with a radius of $20\unit{\mu m}$, whose vacuole occupies 90% of the volume. If the cytoplasm forms an even layer of thickness $d$,

$$
(20-d)^2(100-2d) = 0.9\times 20^2\times 100 ,
$$

with $d$ in micrometres, which gives $d = 0.86\unit{\mu m}$. The cell has a total volume of about $126\,000\unit{\mu m^3}$ but had to make protein-rich cytoplasm for only a tenth of it. The rest is mostly water and cheap solutes. The thin layer also keeps chloroplasts close to the surface, where carbon dioxide arrives.

## Where turgor comes from

Suppose the solutes inside have total concentration $c_\text{in}$ and the solution in the wall has $c_\text{out}$. Water enters, as in an animal cell. The volume rises a little, the wall stretches and pushes back, and the pressure inside climbs. Net entry stops when the excess pressure equals the difference in [osmotic pressure](../../thermodynamics/open-and-chemical-systems/osmotic-pressure.md):

$$
P = RT\,(c_\text{in} - c_\text{out}) .
$$

*Example.* Take $c_\text{in} = 300\unit{mOsm/L}$, $c_\text{out} = 20\unit{mOsm/L}$ and $T = 298\unit{K}$. Since $1\unit{mOsm/L} = 1\unit{mol/m^3}$,

$$
P = (8.314)(298)(300-20) = 6.9\times10^5\unit{Pa} = 0.69\unit{MPa},
$$

about seven atmospheres. This falls in the range usually quoted for plants, $0.6$ to $0.8\unit{MPa}$; well-watered ones can reach about $1.5\unit{MPa}$. An animal cell in the same fluid, described by the volume equation of [Osmosis and cell volume](../../physiology/cell-physiology/osmosis-and-cell-volume.md), would have to dilute its solutes fifteenfold, and would burst long before.

The tonoplast does not bear this load. A membrane that tears at a tension of about $5.7\unit{mN/m}$ could hold, at a radius of $20\unit{\mu m}$, only $2\sigma/r = 570\unit{Pa}$. Vacuole and cytosol are therefore at practically the same pressure and the same total osmolarity, although their solutes differ.

## What the wall has to bear

Treat the cell as a closed cylinder of radius $r$ with a wall of thickness $t \ll r$. Cut it lengthwise in thought. Over a length $\ell$ the pressure pushes the halves apart with force $P\cdot 2r\ell$, and two strips of wall hold them with $\sigma_\text{h}\cdot 2t\ell$. Now cut it across: the pressure pushes with $P\pi r^2$ and a ring of wall resists with $\sigma_\text{a}\cdot 2\pi r t$. So

$$
\sigma_\text{h} = \frac{Pr}{t}, \qquad \sigma_\text{a} = \frac{Pr}{2t} .
$$

With $P = 0.6\unit{MPa}$, $r = 20\unit{\mu m}$ and $t = 0.5\unit{\mu m}$ the stresses are $24$ and $12\unit{MPa}$: forty and twenty times the turgor. This is why a strong fibre is needed.

The stress around the cell is twice the stress along it. A wall of equal strength in every direction would therefore tend to yield more in girth. Many elongating cells nevertheless become long and thin, because their newest microfibrils run mostly around the cell, like the hoops of a barrel. They resist widening and leave the wall free to extend lengthwise. **Turgor pushes equally in all directions; the wall decides the shape.**

## How a cell grows against its wall

Growth is an irreversible increase in size, and it needs two processes at once: water must enter, and the wall must yield. A simple model gives each a relative rate, the fraction of the volume added per hour:

$$
\text{uptake} = L\,(\Delta\Pi - P), \qquad \text{yielding} = \phi\,(P - Y).
$$

Here $\Delta\Pi$ is the osmotic pressure difference, $L$ measures how easily water enters, $\phi$ is the **extensibility** of the wall and $Y$ is the **yield threshold**, the turgor below which the wall stretches only elastically. Both $L$ and $\phi$ have units $\mathrm{MPa^{-1}\,h^{-1}}$. In steady growth the two rates are equal. Solving for $P$ and putting it back gives

$$
P = \frac{L\,\Delta\Pi + \phi Y}{L+\phi}, \qquad
g = \frac{L\phi}{L+\phi}\,(\Delta\Pi - Y).
$$

*Example, with illustrative values.* Let $L = 2$, $\phi = 0.2$, $\Delta\Pi = 0.7\unit{MPa}$ and $Y = 0.4\unit{MPa}$. Then $P = 0.673\unit{MPa}$ and $g = 0.055\unit{h^{-1}}$, a doubling time of $\ln 2/g = 12.7\unit{h}$. If the wall loosens so that $\phi = 0.4$, growth nearly doubles, to $0.100\unit{h^{-1}}$, while turgor *falls* to $0.650\unit{MPa}$. The cell grows faster because its wall gives way, not because its pressure rises.

![Left, a plant cell in section, not to scale: from outside inwards the middle lamella, primary wall, plasma membrane, thin cytoplasm, tonoplast and a vacuole that fills most of the cell; arrows show turgor pushing outwards on every side. Right, the growth model with the values of the example: water uptake falls as turgor rises and reaches zero at 0.7 megapascals, while wall yielding begins at the threshold Y of 0.4 and rises. Growth settles where the lines cross. Loosening the wall, dashed line, moves the crossing to a higher growth rate and a slightly lower turgor](../../../figures/botany/plant-structure/turgor-and-wall-growth.svg)

Loosening is under the control of the cell. In **acid growth**, proton pumps in the plasma membrane acidify the wall. Low pH activates **expansins**, proteins that weaken the non-covalent contacts between wall polysaccharides without cutting the chains, and the stressed network creeps. Meanwhile the cell must keep adding wall material, or the wall would thin, and solutes, or $\Delta\Pi$ would be diluted by the incoming water.

**Limiting cases.** If $\phi \ll L$, then $g \approx \phi(\Delta\Pi - Y)$: the wall sets the pace. If $\Delta\Pi \le Y$, irreversible growth stops although the cell may still be turgid. In the example, lowering $\Delta\Pi$ from $0.7$ to $0.5\unit{MPa}$ cuts growth to one third while turgor is still $0.49\unit{MPa}$. This agrees with a common observation: in drying soil, leaves often slow their expansion before they wilt.

## When turgor is lost

If the solution in the wall becomes as concentrated as the cell contents, $P$ falls to zero. The cell is **flaccid**, and soft tissues that depended on turgor wilt. In a still stronger solution the protoplast shrinks and pulls away from the wall, which is **plasmolysis**. The gap fills with the outside solution, because the wall lets solutes through. In a plant wilting in air there is usually no such gap: the wall pores hold water by capillarity, and the wall is drawn inwards with the shrinking cell.

## Common mistakes and limits

- **"Plant cells have a wall instead of a membrane."** They have both. The membrane selects and the wall resists pressure.
- **"The wall is dead, rigid packaging."** A primary wall is flexible, and a growing cell keeps remodelling it.
- **"Plants stand up by turgor."** Seedlings and soft leaves largely do. Wood stands by its lignified walls, and its water-conducting cells are dead when they work and have no turgor.
- **"All plant cells have one big vacuole."** Dividing cells usually have several small ones, which enlarge and merge as the cell matures.
- **The growth model** assumes constant $L$, $\phi$ and $Y$. Living cells adjust all three, and cells in a tissue also constrain one another.

## Connections

This page adds a wall to the cell of [Prokaryotic and eukaryotic cells](../../microbiology/bacteria/prokaryotic-and-eukaryotic-cells.md); bacteria solve the same pressure problem with a wall of different chemistry. *Water potential* combines solutes and pressure in one quantity that predicts where water goes. *Plant tissues* shows how different walls make different cell types. *Stomata* describes guard cells, whose uneven walls turn changes of turgor into the opening of a pore.
