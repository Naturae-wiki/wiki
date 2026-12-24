---
id: biophysics/biophysics/biological-membranes
title: "Biological membranes"
summary: "Lipid bilayers as fluid two-dimensional structures with bending elasticity and selective permeability."
prerequisites: [biophysics/biophysics/biomolecules-and-statistical-mechanics]
tags: [biophysics, membranes, lipid-bilayer, bending-elasticity, permeability, thermal-fluctuations]
aliases: [membrane biologiche, doppio strato lipidico, membrana cellulare]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Lipid bilayer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lipid_bilayer"
    license: "CC-BY-SA-4.0"
    note: "Hydrated, boundary and core regions and their thickness, lateral exchange of lipids, slow flip-flop, small strain before rupture, ranking of permeabilities."
  - title: "Lipid bilayer mechanics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lipid_bilayer_mechanics"
    license: "CC-BY-SA-4.0"
    note: "Area expansion modulus of about 220-270 mN/m after correction for thermal undulations, zero shear modulus of a fluid bilayer, rupture at a few per cent strain."
  - title: "Determining the Bending Rigidity of Free-Standing Planar Phospholipid Bilayers"
    author: "O. Zabala-Ferrera, P. Liu, P. J. Beltramo"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC9959114/"
    license: "CC-BY-4.0"
    note: "Published bending rigidities of DOPC and their spread between methods, hydrophobic thickness 2.69 nm, dielectric constant 2.5, thin-plate link between moduli."
---

A biological membrane is a sheet two molecules thick that separates the inside of a cell, or of an organelle, from what lies outside. Its fabric is the **lipid bilayer**: molecules with a water-loving head and two oily tails, arranged tail to tail so that only heads touch water. Three pictures are worth keeping in mind at once. Within its own plane the sheet is a *liquid*, in which molecules wander freely. Out of its plane it is an *elastic* sheet, soft enough to ripple under thermal agitation. To a dissolved ion it is a *wall*, a layer of oil that costs far more energy to enter than thermal motion supplies. This page puts numbers on all three.

## Structure: why a sheet forms and stays

Lipids assemble because of the **hydrophobic effect**: hydrocarbon in contact with water restricts the arrangements of the surrounding water molecules, so hiding the tails lowers the free energy. No covalent bond joins one lipid to the next. A free edge would expose tails, so a large sheet tends to close into a vesicle, and small holes tend to reseal.

Across the sheet there are three zones. Each outer layer of heads is fully hydrated and about $0.8$ to $0.9\unit{nm}$ thick; a boundary layer of about $0.3\unit{nm}$ follows, in which water almost vanishes; the oily core is typically $3$ to $4\unit{nm}$ thick, or a little less for some lipids ($2.7\unit{nm}$ for DOPC, a common laboratory lipid with two unsaturated tails). A cell is thousands of times wider than this, so a two-dimensional description is natural.

Real membranes also contain cholesterol and many proteins, and their two leaflets differ in composition. The bilayer supplies the barrier and the mechanics; the proteins supply most of the specific functions.

## A two-dimensional liquid

In the fluid state a lipid changes places with its neighbours millions of times a second. Over longer times this is diffusion in a plane. Each Cartesian coordinate of a [random walk](../../probability-and-statistics/stochastic-processes/stochastic-processes.md) spreads as $\langle x^2\rangle = 2Dt$, where $D$ is the diffusion coefficient in $\mathrm{m^2/s}$, so in two dimensions

$$
\langle r^2\rangle = \langle x^2\rangle + \langle y^2\rangle = 4Dt .
$$

For DOPC, fluorescence measurements gave $D = 7.8\unit{\mu m^2/s}$ in free vesicles, but only $3.1\unit{\mu m^2/s}$ when the bilayer rested on mica. A lipid in the free membrane therefore covers a root-mean-square distance of $10\unit{\mu m}$, the size of a cell, in

$$
t = \frac{(10\unit{\mu m})^2}{4(7.8\unit{\mu m^2/s})} = 3.2\unit{s}.
$$

Moving to the other leaflet ("flip-flop") is a different matter. The polar head would have to cross the oil, so unaided flip-flop is extremely slow. That is why cells can keep different lipids on the two sides.

A fluid sheet has no resistance to in-plane shear, but it does resist stretching, because stretching exposes tails to water. If the area grows from $A_0$ to $A_0 + \Delta A$, the tension is

$$
\sigma = K_A\,\frac{\Delta A}{A_0},
$$

with $\sigma$ and the **area expansion modulus** $K_A$ both in $\mathrm{N/m}$. Micropipette experiments on the lipid SOPC found $K_A \approx 0.20\unit{N/m}$ and rupture at $\sigma = 5.7\unit{mN/m}$, that is at a strain of only $5.7/200 \approx 3\,\%$. With an equal amount of cholesterol, $K_A$ rose to about $0.6\unit{N/m}$ and the rupture tension to $13.2\unit{mN/m}$. A cell that must swell or change shape therefore cannot rely on stretching; it uses folds, extra membrane, or bending.

## Bending elasticity

Bending is cheap by comparison. Let the sheet have principal curvatures $c_1$ and $c_2$ (in $\mathrm{m^{-1}}$). For a symmetric bilayer the lowest-order bending energy, due to Canham and Helfrich, is

$$
E = \int \frac{\kappa}{2}\,(c_1 + c_2)^2\,\dd A ,
$$

where the **bending modulus** $\kappa$ is an energy, in joules. It is the two-dimensional counterpart of the rod's $\tfrac12\kappa\int(\dd\hat t/\dd s)^2\dd s$ in *[Biomolecules and their statistical mechanics](biomolecules-and-statistical-mechanics.md)*. A second term, proportional to $c_1c_2$, depends only on the topology for a closed uniform membrane, so it does not affect smooth changes of shape.

**Where $\kappa$ comes from.** Treat the core as an elastic slab of thickness $d$ bent to a curvature $c$ about its mid-plane. A layer at height $z$ is stretched by the strain $zc$. If the slab's stretching modulus $K_A$ is spread evenly over the thickness, a layer $\dd z$ carries $K_A\,\dd z/d$, and the energy per unit area is

$$
\frac{E}{A} = \int_{-d/2}^{d/2}\frac12\,\frac{K_A}{d}\,(zc)^2\,\dd z = \frac12\left(\frac{K_A d^2}{12}\right)c^2
\quad\Longrightarrow\quad \kappa = \frac{K_A d^2}{12}.
$$

If instead the two leaflets slide freely, each is a separate slab with thickness $d/2$ and modulus $K_A/2$. Each contributes $(K_A/2)(d/2)^2/12 = K_Ad^2/96$, and together they give $\kappa = K_A d^2/48$, four times softer. With $K_A = 0.20\unit{N/m}$ and $d = 2.7\unit{nm}$ the two limits are $1.2\times10^{-19}\unit{J}$ and $3.0\times10^{-20}\unit{J}$, or $30$ and $7.4\,k_\text{B}T$ at $298\unit{K}$. Published values for DOPC run from about $2$ to $13\times10^{-20}\unit{J}$ ($5$ to $32\,k_\text{B}T$), depending strongly on method and salt. The crude slab lands in the right range. The numbers below use a round $\kappa = 20\,k_\text{B}T = 8.2\times10^{-20}\unit{J}$.

**The cost of a vesicle.** On a sphere $c_1 = c_2 = 1/R$, so

$$
E = \frac{\kappa}{2}\left(\frac{2}{R}\right)^2 4\pi R^2 = 8\pi\kappa \approx 500\,k_\text{B}T ,
$$

independent of $R$. A small vesicle costs as much as a large one, so making many tiny ones is expensive. Such energies are far beyond a thermal fluctuation, and cells pay for budding with proteins that bend the membrane.

## Worked example: how much a membrane ripples

Take a square patch of side $L$ and area $A = L^2$, nearly flat, with height $h(x,y)$. For small slopes $c_1 + c_2 \approx \nabla^2h$, and a tension $\sigma$ adds $\tfrac12\sigma|\nabla h|^2$ per unit area. Write $h = \sum_{\vec q} h_{\vec q}\,e^{i\vec q\cdot\vec r}$; each derivative brings a factor $q$, and the energy separates into independent modes:

$$
E = \frac{A}{2}\sum_{\vec q}\left(\kappa q^4 + \sigma q^2\right)|h_{\vec q}|^2 .
$$

Since $h$ is real, the modes $\vec q$ and $-\vec q$ form a pair with two real degrees of freedom (a real and an imaginary part) and energy $A(\kappa q^4+\sigma q^2)|h_{\vec q}|^2$. By [equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md) its mean is $2\times\tfrac12k_\text{B}T$, so

$$
\langle|h_{\vec q}|^2\rangle = \frac{k_\text{B}T}{A\,(\kappa q^4 + \sigma q^2)} .
$$

Set $\sigma = 0$, replace the sum by $A\int\dd^2q/(2\pi)^2$, and let $q$ run upwards from $\pi/L$. The upper limit, set by the molecular size, hardly matters:

$$
\langle h^2\rangle = \frac{k_\text{B}T}{2\pi\kappa}\int_{\pi/L}^{\infty}\frac{\dd q}{q^3} = \frac{k_\text{B}T}{4\pi\kappa}\,\frac{L^2}{\pi^2}
\quad\Longrightarrow\quad
h_\text{rms} = L\sqrt{\frac{k_\text{B}T}{4\pi^3\kappa}} .
$$

For $\kappa = 20\,k_\text{B}T$ the root is $1/\sqrt{80\pi^3} = 0.020$: a patch $1\unit{\mu m}$ wide ripples by $20\unit{nm}$, and one $10\unit{\mu m}$ wide by $0.2\unit{\mu m}$, many times the membrane's own thickness and visible in a light microscope.

![Left, cross-section of a lipid bilayer: two leaflets of lipids with heads facing water on both sides and tails meeting in an oily core about 3 nm thick; an arrow in the plane marks fast lateral diffusion, a dashed arrow across marks very slow flip-flop, and an ion is turned back at the surface. Right, computed root-mean-square height of thermal ripples against patch size for a bending modulus of 20 kT, on logarithmic axes: a straight line at zero tension, reaching 20 nm at 1 micrometre, and lower, flattening curves at tensions of 0.001 and 0.01 mN/m](../../../figures/biophysics/biophysics/membrane-structure-and-ripples.svg)

**Checks.** $k_\text{B}T/\kappa$ is dimensionless, so $h_\text{rms}$ is a length. As $\kappa\to\infty$ the sheet becomes flat. Tension dominates bending for $q < \sqrt{\sigma/\kappa}$: with $\sigma = 0.01\unit{mN/m}$, some 500 times below rupture, this means wavelengths beyond $2\pi\sqrt{\kappa/\sigma} \approx 0.57\unit{\mu m}$, and the figure shows how the long ripples are pulled flat.

## Selective permeability

**Why ions are kept out.** An ion of charge $ze$ and radius $a$ in a medium of relative permittivity $\varepsilon$ stores the electrostatic energy $z^2e^2/(8\pi\varepsilon_0\varepsilon a)$ in the field around it. Moving it from water ($\varepsilon_w \approx 80$) into the core ($\varepsilon_m \approx 2.5$) therefore costs

$$
\Delta G = \frac{z^2e^2}{8\pi\varepsilon_0 a}\left(\frac{1}{\varepsilon_m} - \frac{1}{\varepsilon_w}\right),
$$

the **Born energy**. For $\mathrm{K^+}$, with $a = 0.133\unit{nm}$, it is about $82\,k_\text{B}T$, and $e^{-82} \approx 10^{-36}$. The estimate exaggerates, because a real membrane is thin and deforms, letting water follow the ion in. The conclusion stands: ions need proteins. If the two media had equal permittivities the cost would vanish, as it should.

**Neutral molecules.** A small uncharged solute dissolves in the core, diffuses across and leaves. Let $K$ be its oil-to-water partition coefficient, so that the concentrations just inside the two faces are $Kc_1$ and $Kc_2$. In a steady state the gradient is uniform, and with $D_m$ the diffusion coefficient in the core

$$
J = D_m\,\frac{Kc_1 - Kc_2}{d} = P\,(c_1 - c_2), \qquad P = \frac{KD_m}{d}.
$$

Here $J$ is a flux in $\mathrm{mol/(m^2\,s)}$ and the **permeability** $P$ has units $(\mathrm{m^2/s})/\mathrm{m} = \mathrm{m/s}$. This *solubility–diffusion model* explains why permeability follows oil solubility: in experiments on 22 solutes it correlated closely with their partitioning into hexadecane. Measurements with lipids of increasing length also found that permeability to water, urea and glycerol falls only gently with thickness, as $1/d$ suggests.

## Common mistakes and limits

- **"The membrane is a rubber sheet."** Rubber resists shear. A fluid bilayer does not; it stores energy only when stretched or bent.
- **"Fluid means leaky."** Lipids move sideways without opening holes. Fluidity and permeability to ions are different properties.
- **"Bending modulus is a stiffness in newtons per metre."** For a sheet, $\kappa$ is an energy; for the rod in the prerequisite page it is an energy times a length.
- **A pure bilayer is not a cell membrane.** Proteins, an attached cytoskeleton and lipid domains slow diffusion and add shear stiffness. Below a few nanometres the continuum picture fails altogether.

## Where this leads

The large energy barrier derived here is the reason for *Ion channels*, proteins that offer ions a watery path, and for the carriers and pumps in *Transport across the cell membrane*. The insulating core, a few nanometres thick, lets a cell hold a voltage, which the *Hodgkin-Huxley model* turns into a nerve impulse. *Fluorescence microscopy* is how much of the diffusion and rippling is observed.
