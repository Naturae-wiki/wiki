---
id: cell-biology/organelles-and-compartments/cell-size-and-surface-to-volume-ratio
title: "Cell size and surface-to-volume ratio"
summary: "Why most cells are micrometres across: exchange through the surface, supply by diffusion, and the shapes and compartments that get around the limit."
prerequisites: [microbiology/bacteria/prokaryotic-and-eukaryotic-cells, differential-equations/partial-differential-equations/heat-equation]
tags: [cell-biology, cell-size, surface-to-volume-ratio, diffusion, scaling]
aliases: [dimensioni cellulari e rapporto superficie/volume, rapporto superficie-volume della cellula]
references:
  - title: "Biology 2e, Prokaryotic Cells"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66446/index.cnxml"
    license: "CC-BY-4.0"
    note: "Prokaryotes 0.1 to 5 um and eukaryotic cells 10 to 100 um across; surface as the square and volume as the cube of the radius; folding, flattening and organelles as ways round."
  - title: "Biology 2e, Systems of Gas Exchange"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66645/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ventricaria ventricosa one to five centimetres in diameter; direct diffusion efficient for organisms less than 1 mm in diameter; flat shape of flatworms."
  - title: "Thiomargarita namibiensis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thiomargarita_namibiensis"
    license: "CC-BY-SA-4.0"
    note: "Usual diameter 0.1 to 0.3 mm; vacuole about 98% of the volume; layer of cytoplasm 0.5 to 2 um thick; uptake by diffusion."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An elephant is built of cells of much the same size as those of a mouse; it simply has many more of them. Bacteria are mostly between $0.1$ and $5\unit{\mu m}$ across, and typical plant and animal cells between $10$ and $100\unit{\mu m}$. Why not a millimetre, or a metre?

A cell lives on what crosses its surface, but the consumer is its volume. Picture a round space station whose food must all come through hatches in its hull. Double its width: there is room for four times as many hatches, but eight times as many people to feed. Food must also be carried from the hatch to the centre, and inside a cell the default carrier is diffusion, which is quick over a micrometre and hopeless over a centimetre. These are two separate limits. This page derives both, then shows how real cells get round them.

## Surface against volume

For a sphere of radius $R$, the surface is $S = 4\pi R^2$ and the volume is $V = \tfrac43\pi R^3$, so

$$
\frac{S}{V} = \frac{3}{R}.
$$

For any fixed shape, multiplying every length by $k$ multiplies $S$ by $k^2$ and $V$ by $k^3$, so $S/V$ is divided by $k$. The unit is an inverse length: $S/V = 0.3\unit{\mu m^{-1}}$ means that each cubic micrometre of cell is served by $0.3\unit{\mu m^2}$ of membrane.

Now suppose that every unit volume of cytoplasm uses some nutrient at a rate $q$, in molecules per $\mathrm{\mu m^3}$ per second, and that the membrane can import at most $J$ molecules per $\mathrm{\mu m^2}$ per second, because it holds a limited number of [transport proteins](../../physiology/cell-physiology/membrane-transport.md). Supply covers demand if

$$
J\cdot 4\pi R^2 \ \ge\ q\cdot\tfrac43\pi R^3
\qquad\Longrightarrow\qquad
R \le \frac{3J}{q}.
$$

**Example, with assumed round values.** Let the membrane carry $1000$ glucose transporters per $\mathrm{\mu m^2}$, each passing $100$ molecules per second, so $J = 10^5$. Let a fast-growing cell use $0.8\unit{mmol/L}$ of glucose per second. One $\mathrm{\mu m^3}$ is $10^{-15}\unit{L}$, so

$$
q = (0.8\times10^{-3})(6.02\times10^{23})(10^{-15}) \approx 4.8\times10^{5}
$$

molecules per $\mathrm{\mu m^3}$ per second, and $R \le 3\times10^5/4.8\times10^5 \approx 0.6\unit{\mu m}$. That is a bacterium. A cell whose cytoplasm works a hundred times more slowly could reach $62\unit{\mu m}$ with the same membrane. The largest size is therefore not a universal number: it depends on how fast the cell lives.

## Supply by diffusion

Suppose now that the surface poses no obstacle. Oxygen crosses membranes easily, so take its concentration just inside the surface to be fixed at $c_0$. It then has to diffuse inwards while being consumed at a constant rate $q$ per unit volume. With consumption, the [diffusion equation](../../differential-equations/partial-differential-equations/heat-equation.md) becomes $\partial c/\partial t = D\nabla^2c - q$. In the steady state $\partial c/\partial t = 0$, and we can use a simple balance instead of solving it in general.

*Step 1.* All the oxygen consumed inside a sphere of radius $r$ must flow in through its surface. Fick's law gives an inward flux $D\,\dd c/\dd r$, so

$$
4\pi r^2\,D\,\frac{\dd c}{\dd r} = \tfrac43\pi r^3\,q
\qquad\Longrightarrow\qquad
\frac{\dd c}{\dd r} = \frac{q\,r}{3D}.
$$

*Step 2.* Integrate from $r$ to the surface $R$, where $c = c_0$:

$$
c(r) = c_0 - \frac{q}{6D}\left(R^2 - r^2\right).
$$

*Step 3.* The centre is the worst-supplied point, with $c(0) = c_0 - qR^2/6D$. It still receives oxygen only if

$$
R < R_\text{max} = \sqrt{\frac{6Dc_0}{q}} .
$$

*Dimensions:* $D$ is in $\mathrm{\mu m^2/s}$ and $c_0/q$ in seconds, so the root is a length. *Limits:* as $q \to 0$ any size is allowed; as $R \to 0$ the concentration is $c_0$ throughout.

**Example.** Take $D = 1500\unit{\mu m^2/s}$, $c_0 = 50\unit{\mu mol/L}$ and $q = 20\unit{\mu mol/L}$ per second, again assumed values of a plausible order. Then $R_\text{max} = \sqrt{6\times1500\times50/20} = 150\unit{\mu m}$. With demand a hundred times higher it falls by a factor of ten, to $15\unit{\mu m}$, because of the square root.

![Left, a logarithmic plot of surface per volume against radius: a line falls from 6 per micrometre at 0.5 micrometres to 0.3 at 10 and 0.03 at 100. A dashed arrow at 100 micrometres rises to 1.0, the value if only a layer of cytoplasm 1 micrometre thick is counted. Right, computed oxygen concentration inside spheres of radius 50, 100, 150 and 200 micrometres, all with 50 micromoles per litre at the surface: the centre has 44, 28, 0 and 0, and in the largest the inner 92 micrometres hold no oxygen.](../../../figures/cell-biology/organelles-and-compartments/cell-size-limits.svg)

In the right-hand graph, a sphere of $50\unit{\mu m}$ keeps 89 % of the surface concentration at its centre, while one of $200\unit{\mu m}$ has a core of radius $92\unit{\mu m}$ without oxygen. (Beyond $R_\text{max}$ the formula of step 2 would give negative values; the curve is computed with consumption stopping where oxygen runs out.)

## The time it takes

Diffusion also sets how quickly the parts of a cell can communicate. In three dimensions the mean squared displacement is $6Dt$, so spreading over a distance $R$ takes about $t = R^2/6D$. With $D = 300\unit{\mu m^2/s}$ for a small metabolite and $10\unit{\mu m^2/s}$ for a protein in cytoplasm (orders of magnitude):

| Distance $R$ | Small metabolite | Protein |
|---|---|---|
| $0.5\unit{\mu m}$ | $0.14\unit{ms}$ | $4\unit{ms}$ |
| $10\unit{\mu m}$ | $0.06\unit{s}$ | $1.7\unit{s}$ |
| $100\unit{\mu m}$ | $5.6\unit{s}$ | $170\unit{s}$ |

A bacterium is mixed in milliseconds without any machinery. In a cell $100\unit{\mu m}$ in radius a protein needs minutes. Along a nerve fibre $1\unit{m}$ long, where the motion is in one dimension and $t = L^2/2D$, it would need some 1600 years.

## Ways round the limit

**Shape.** Stretching a cell into a thread or flattening it into a sheet lets the volume grow while the smallest dimension stays small. A long cylinder of radius $a$ has $S/V = 2/a$ however long it is, and a wide sheet of thickness $h$ has $2/h$. A human red cell, with about $140\unit{\mu m^2}$ of membrane around $90\unit{\mu m^3}$, has 44 % more surface than a sphere of that volume ($97\unit{\mu m^2}$), and no point of its interior is far from the membrane.

**Folding.** Cells lining the small intestine carry finger-like **microvilli**. If each is a cylinder of radius $0.05\unit{\mu m}$ and height $1\unit{\mu m}$, with $50$ on every $\mathrm{\mu m^2}$ (round values), its side adds $2\pi(0.05)(1) = 0.31\unit{\mu m^2}$, and the surface grows by a factor $1 + 50\times0.31 \approx 17$. Folding raises $S$ but does nothing for the distance to the centre.

**An inert centre.** The bacterium *Thiomargarita namibiensis* is usually $100$ to $300\unit{\mu m}$ across, far outside the ordinary range. Most of it is a vacuole; the cytoplasm is a layer $0.5$ to $2\unit{\mu m}$ thick beneath the membrane.

**Compartments and transport.** Eukaryotic cells place membrane inside: the enzymes of respiration sit in the folded inner membranes of mitochondria, so making ATP is no longer tied to the area of the plasma membrane. Organelles also gather enzymes and substrates into small volumes, where the distances are short again. For long hauls, [molecular motors](../../biophysics/biophysics/molecular-motors.md) carry cargo along the cytoskeleton. At $1\unit{\mu m/s}$, a metre takes about 12 days instead of 1600 years, because the time grows as $L$ and not as $L^2$.

**Division.** Splitting a sphere into two equal spheres of the same total volume multiplies the surface by $2^{1/3} = 1.26$. Large organisms are made of many cells, and in most large animals a circulation brings supplies close to each one.

## Check: the giant bacterium

Test the idea on *T. namibiensis*. Take $R = 100\unit{\mu m}$ and a cytoplasmic layer of $1\unit{\mu m}$. The layer occupies $1 - 0.99^3 = 3.0\,\%$ of the cell, so the vacuole fills $97\,\%$, close to the reported figure of about $98\,\%$. As a solid sphere the cell would have $S/V = 0.03\unit{\mu m^{-1}}$. Counting only the living layer, it has $0.03/0.0297 = 1.0\unit{\mu m^{-1}}$, the same as a sphere of radius $3\unit{\mu m}$. What looks like an exception obeys the rule once the right volume is used.

## Common mistakes and limits

- **"Large cells have less surface."** They have more. What falls is the surface *per unit volume*.
- **"The two limits are one."** The surface limit gives $R \propto 1/q$, the diffusion limit $R \propto 1/\sqrt q$. More transporters relieve the first and leave the second untouched.
- **"There is a maximum cell size."** The unicellular alga *Ventricaria ventricosa* reaches one to five centimetres. The limits apply to compact, active, unstirred cytoplasm.
- **"Surface and diffusion explain cell size completely."** They bound it. The size of a given cell type is regulated, and other factors matter: how much RNA one genome can supply, and mechanical strength. There is a lower bound too, since a cell must hold its genome and enough ribosomes and enzymes.
- The model assumes a sphere, uniform consumption and a fixed concentration at the surface. In still water the surroundings are also depleted, which makes matters worse for a large cell.

## Connections

This page puts numbers on the contrast between [prokaryotic and eukaryotic cells](../../microbiology/bacteria/prokaryotic-and-eukaryotic-cells.md). The pages on single organelles, from the *Endoplasmic reticulum* to *Mitochondria*, describe the internal membranes that relax the limit. The same geometry returns for whole bodies in *Allometry and metabolic scaling*, where heat and food replace oxygen and glucose, and in *Gas exchange in animals*, where gills and lungs are folded surfaces on the scale of an organ.
