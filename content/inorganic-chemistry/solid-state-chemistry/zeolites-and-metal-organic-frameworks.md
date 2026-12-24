---
id: inorganic-chemistry/solid-state-chemistry/zeolites-and-metal-organic-frameworks
title: "Zeolites and metal-organic frameworks"
summary: "Crystalline solids with pores of molecular size, how they are built, and their use in ion exchange, separation, storage and catalysis."
prerequisites: [inorganic-chemistry/solid-state-chemistry/silicates-and-glass, physical-chemistry/mixtures-and-interfaces/adsorption-isotherms]
tags: [solid-state-chemistry, zeolites, metal-organic-frameworks, porous-materials, ion-exchange, adsorption]
aliases: ["zeoliti", "strutture metallo-organiche (MOF)", "setacci molecolari"]
references:
  - title: "Zeolite"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Zeolite"
    license: "CC-BY-SA-4.0"
    note: "General formula, openings of 0.41 nm (8-ring) and 0.74 nm (12-ring), ring sizes, over 200 framework types, uses in detergents, cracking, drying and oxygen concentrators."
  - title: "MOF-5"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/MOF-5"
    license: "CC-BY-SA-4.0"
    note: "Formula, linker, cubic crystal, surface area of 2200 m2 per cm3, first MOF studied for hydrogen storage."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A sieve separates grains by size: small ones fall through, large ones stay. Imagine a sieve whose holes are as wide as a molecule and exactly equal, because they are part of the structure of a crystal. Such solids exist. A few grams of the best contain as much internal surface as a football pitch, and what happens inside depends on whether a molecule fits, how strongly the walls attract it, and which ions or active sites it meets.

There are two great families. **Zeolites** are aluminosilicates, built of the same tetrahedra as quartz and feldspar, but arranged around empty cages and channels. **Metal-organic frameworks** (MOFs) are made of metal ions, or small clusters of them, joined by organic molecules like the struts of a scaffold. Zeolites are robust and used on an enormous scale; MOFs offer more empty space and an almost unlimited choice of building pieces.

## How a zeolite is built

In a zeolite every $\mathrm{SiO_4}$ and $\mathrm{AlO_4}$ tetrahedron shares its four oxygens with neighbours. The page on [silicates](silicates-and-glass.md) shows that such a framework has two oxygens per tetrahedral atom and that each aluminium brings a charge $-1$. The general formula is

$$
\mathrm{M}_{x/n}\left[(\mathrm{AlO_2})_x(\mathrm{SiO_2})_y\right]\cdot w\,\mathrm{H_2O},
$$

where $\mathrm{M}$ is a cation of charge $+n$, and $x$, $y$, $w$ count the units in the cell. The cations and the water sit in the cavities, not in the framework, so both can move. When a zeolite is heated the water leaves and the framework remains standing, with its pores empty.

The ratio $y/x$ of silicon to aluminium is at least 1 in ordinary zeolites, because two aluminium atoms avoid sharing an oxygen. It is an important control. Much aluminium means many cations and an affinity for water and other polar molecules. Little aluminium means a nearly neutral framework, more resistant to heat and acids, which prefers hydrocarbons to water.

The width of the entrance is set by the ring of tetrahedra around it. The figure shows a ring of eight, with a free opening of $0.41\unit{nm}$. Rings of ten open to about $0.55\unit{nm}$ and rings of twelve to about $0.74\unit{nm}$. More than 200 framework types are known.

![Left: the window of zeolite A drawn to scale, with eight silicon or aluminium atoms (dots) and eight oxygens (circles) around a free opening of 0.41 nm. Below, four molecules at the same scale: water, nitrogen and butane can enter, isobutane cannot (calcium form). Centre: one cage of MOF-5, with metal clusters at the corners and organic linkers along the edges. Right: fraction of its capacity that an adsorbent delivers between 65 and 5 bar, largest for an intermediate adsorption constant.](../../../figures/inorganic-chemistry/solid-state-chemistry/zeolite-window-mof-cage-and-working-capacity.svg)

## Molecular sieving and drying

Zeolite A has rings of eight. Its composition per cell is $\mathrm{Na_{12}[(AlO_2)_{12}(SiO_2)_{12}]\cdot27\,H_2O}$, and the cations near the windows adjust the opening:

- with $\mathrm{K^+}$, which is larger than $\mathrm{Na^+}$, the opening is about $0.3\unit{nm}$: water enters and almost nothing else does;
- with $\mathrm{Na^+}$, about $0.4\unit{nm}$;
- with $\mathrm{Ca^{2+}}$ there are only half as many cations, most windows are free, and the opening behaves as if it were nearly $0.5\unit{nm}$ wide.

In the last case butane, a chain about $0.43\unit{nm}$ across, enters, while branched isobutane, about $0.50\unit{nm}$, stays outside. That butane passes a window of $0.41\unit{nm}$ on paper shows that neither molecules nor windows are hard: diameters are effective values, and thermal vibration opens the ring a little. Straight and branched hydrocarbons are separated in this way, and solvents are dried with the potassium or sodium form, which holds water strongly.

Separation does not always depend on size. Oxygen for medical concentrators is produced from air with zeolites although both gases enter the pores. Nitrogen has the larger electric quadrupole moment, is held more firmly by the cations, and stays behind while oxygen passes.

## Ion exchange: softening water

Because the cations are mobile, a zeolite in contact with a solution exchanges them. With $\mathrm{Z^-}$ for one unit of negative framework,

$$
\mathrm{2\,NaZ(s) + Ca^{2+}(aq) \rightleftharpoons CaZ_2(s) + 2\,Na^+(aq)} .
$$

This is the job of zeolite A in many washing powders: it removes the calcium that would precipitate with the detergent.

**Worked example.** How much zeolite is needed to soften $10\unit{L}$ of water containing $2.0\unit{mmol/L}$ of $\mathrm{Ca^{2+}}$? The hydrated formula above has a molar mass of $2191\unit{g/mol}$ and 12 exchangeable charges, so the capacity is

$$
\frac{12\unit{mol}}{2191\unit{g}} = 5.48\unit{mmol/g}
$$

of charge. The water holds $20\unit{mmol}$ of calcium, $40\unit{mmol}$ of charge. At complete exchange $40/5.48 = 7.3\unit{g}$ would be enough. The real amount is larger, since exchange is an equilibrium and stops before the last sodium ion has left.

## Catalysis inside a pore

If the balancing cation is $\mathrm{H^+}$, it sits on an oxygen between silicon and aluminium, Si–O(H)–Al, and the solid is a strong acid. Acid sites in zeolites help to break the large molecules of petroleum into the smaller ones of petrol, in the process called fluid catalytic cracking, one of the largest uses of any catalyst.

The pore adds **shape selectivity**. Reactants that do not fit do not react; products that do not fit cannot leave until they have turned into something slimmer; transition states that need more room than the cage offers are disfavoured. In the ten-ring channels of the zeolite ZSM-5, 1,4-dimethylbenzene (*para*-xylene) escapes much faster than its bulkier isomers, and the product is enriched in it.

## Metal-organic frameworks

In a MOF the corners are metal ions or clusters, called **nodes**, and the edges are organic molecules with a binding group at each end, called **linkers**. The bond is that of a *Lewis acid* with a *Lewis base*. The shape of the node decides the network: a node that binds six linkers along the directions $\pm x$, $\pm y$, $\pm z$ gives a cubic lattice.

**MOF-5** is the classic example. Its node is $\mathrm{Zn_4O^{6+}}$, four zinc ions around one oxide ion, and its linker is benzene-1,4-dicarboxylate, $\mathrm{bdc^{2-}} = \mathrm{C_8H_4O_4^{2-}}$. Each node has six linkers and each linker two nodes, so there are $6/2 = 3$ linkers per node:

$$
\mathrm{Zn_4O(bdc)_3}: \qquad 4(+2) + (-2) + 3(-2) = 0 .
$$

Neutrality and geometry agree. The cubic cell has a side of $2.58\unit{nm}$, two node-to-node distances, and holds $2^3 = 8$ formula units of $769.9\unit{g/mol}$. The density of the empty crystal is

$$
\rho = \frac{8\times769.9}{6.022\times10^{23}\times(2.58\times10^{-7})^3}\unit{g/cm^3} = 0.60\unit{g/cm^3},
$$

well below that of water. With an internal surface of about $2200\unit{m^2}$ per cubic centimetre, this makes some $3700\unit{m^2}$ per gram, several times the value of a typical zeolite. Such large areas are possible because the walls are only one molecule thick, so nearly every atom is at the surface.

The construction is modular. A longer linker with the same end groups can give the same network with larger pores, and a substituent on the linker changes what the pore attracts. There are limits. A very open network may collapse when the solvent used to make it is removed, or two networks may grow inside each other and fill the space.

## Storing a gas: how strongly should it be held?

It seems obvious that a good storage material should bind the gas as strongly as possible. It is wrong. A tank is filled at a high pressure $p_2$ and is considered empty at a lower pressure $p_1$ that still feeds the engine. What counts is the difference. With the [Langmuir isotherm](../../physical-chemistry/mixtures-and-interfaces/adsorption-isotherms.md), adsorption constant $K$ and coverage $\theta = Kp/(1+Kp)$, the fraction delivered is

$$
\Delta\theta = \frac{Kp_2}{1+Kp_2} - \frac{Kp_1}{1+Kp_1} .
$$

Setting the derivative with respect to $K$ to zero gives

$$
\frac{p_2}{(1+Kp_2)^2} = \frac{p_1}{(1+Kp_1)^2} \;\Rightarrow\; \sqrt{p_2}\,(1+Kp_1) = \sqrt{p_1}\,(1+Kp_2) \;\Rightarrow\; K_\text{opt} = \frac{1}{\sqrt{p_1p_2}} .
$$

For $p_1 = 5$ and $p_2 = 65\unit{bar}$, $K_\text{opt} = 0.055\unit{bar^{-1}}$, and the material delivers $57\%$ of its full capacity. With $K$ about eighteen times larger, $1\unit{bar^{-1}}$, it delivers only $15\%$: it fills easily and does not let go. The limits confirm the picture. $\Delta\theta$ tends to zero both for $K\to0$, when nothing is adsorbed, and for $K\to\infty$, when nothing is released.

## Common mistakes and limits

- **Thinking of pores as holes drilled in a solid.** They are part of the crystal structure, and all those of one kind are equal.
- **Comparing the window with the cage.** Zeolite A has cages of about $1.1\unit{nm}$ behind windows of $0.4$. The window decides who enters, the cage how much is held.
- **Trusting a surface area in narrow pores.** The BET method assumes layers on an open surface, and in a pore two molecules wide the "area" is only a conventional measure of capacity.
- **Judging by the area alone.** MOF-5 loses its structure in moist air, because water attacks the zinc-oxygen bonds. Other MOFs, with more strongly bound nodes such as those of zirconium(IV), are far more resistant, but as a class MOFs tolerate heat less well than zeolites.
- **Forgetting diffusion.** In narrow channels molecules move slowly, and a catalyst may be used only near the outside of its crystals.

## Connections

The page combines the frameworks of [silicates](silicates-and-glass.md) with [adsorption isotherms](../../physical-chemistry/mixtures-and-interfaces/adsorption-isotherms.md). *Heterogeneous catalysis* studies the reactions on the inner surface, and *coordination compounds* the bond between metal ion and linker. The same idea of selective retention, spread along a column, is the basis of *chromatography*.
