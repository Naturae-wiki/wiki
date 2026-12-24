---
id: condensed-matter-physics/soft-matter/membranes
title: "Membranes"
summary: "Fluid sheets of amphiphilic molecules with bending rigidity and fluctuations, like lipid bilayers."
prerequisites: []
tags: [condensed-matter-physics, soft-matter, membranes, lipid-bilayer, bending-rigidity, helfrich]
aliases: [membrane fluide, doppio strato lipidico, membrane lipidiche]
references:
  - title: "Lipid bilayer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lipid_bilayer"
    license: "CC-BY-SA-4.0"
    note: "Structure: hydrophobic core 3–4 nm, head-group regions about 0.8–0.9 nm; rupture after a few per cent stretch; Fricke and Gorter–Grendel, 1925."
  - title: "Lipid bilayer mechanics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lipid_bilayer_mechanics"
    license: "CC-BY-SA-4.0"
    note: "Area compression modulus of order 100–270 mN/m; definitions of bending and area moduli."
  - title: "Elasticity of cell membranes"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Elasticity_of_cell_membranes"
    license: "CC-BY-SA-4.0"
    note: "Helfrich's 1973 bending energy with spontaneous, mean and Gaussian curvature, motivated by nematic liquid crystals."
  - title: "Effect of amyloid-β monomers on lipid membrane mechanical parameters"
    author: "D. Drabik, G. Chodaczek, S. Kraszewski (Int. J. Mol. Sci. 22, 18, 2021)"
    url: "https://doi.org/10.3390/ijms22010018"
    license: "CC-BY-4.0"
    note: "Table 1: bending rigidity of pure POPC vesicles by flicker-noise spectroscopy at 23 °C, about 1.05e-19 J."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Soap molecules and the lipids of living cells have a split personality: one end, the head, likes water, and the other end, one or two oily tails, avoids it. Such **amphiphilic** molecules, put in water, hide their tails by standing side by side in two layers, tails facing tails and heads facing the water on both sides. The result is a **bilayer membrane**, a sheet only a few nanometres thick that can be many micrometres wide. Within the sheet the molecules move about freely, so it is a two-dimensional liquid; it resists being stretched, but it is very easy to bend. At room temperature this softness lets the sheet flicker visibly under a microscope. Membrane physics describes such sheets not molecule by molecule but as smooth surfaces with an energy that depends on how they curve.

## Structure and the three ways to deform a sheet

In a lipid bilayer the oily core is typically $3$ to $4\unit{nm}$ thick, with a head-group region of about $0.8$ to $0.9\unit{nm}$ on each side. The bilayer structure of cell membranes was inferred in 1925, when Gorter and Grendel found that the lipids extracted from red blood cells cover about twice the cells' surface area when spread as a single layer.

A thin fluid sheet can be deformed in three ways, each with its own modulus:

- **Shear in the plane** costs nothing at equilibrium, because the molecules simply flow; this is what "fluid" means here.
- **Stretching**, changing the area per molecule, is stiff. The area compression modulus $K_a$, defined by an energy $\tfrac12K_a(\Delta A/A)^2$ per unit area, is of order $0.1$ to $0.25\unit{N/m}$ for lipid bilayers, and they rupture after only a few per cent of stretch.
- **Bending** is soft, with a modulus $\kappa$ of order $10^{-19}\unit{J}$, defined below.

Because stretching is so much harder than bending, a membrane at fixed area changes its shape almost only by bending. This is why the elastic theory of membranes is a theory of curvature.

## The Helfrich bending energy

At each point of a smooth surface the two principal [curvatures](../../geometry/differential-geometry/curvature.md) $c_1=1/R_1$ and $c_2=1/R_2$ measure how it bends in the two principal directions. From them one builds the **mean curvature** $H=\tfrac12(c_1+c_2)$ and the **Gaussian curvature** $K=c_1c_2$. In 1973 Wolfgang Helfrich proposed, by analogy with the elasticity of nematic liquid crystals (see the page *Liquid crystals*), that the bending energy of a fluid membrane is the integral over its area of

$$
f = \frac{\kappa}{2}\left(2H-c_0\right)^2 + \bar\kappa\,K ,
$$

where $\kappa$ is the **bending rigidity** (in joules), $\bar\kappa$ the **Gaussian (saddle-splay) modulus** (in joules) and $c_0$ the **spontaneous curvature** (in $\mathrm{m^{-1}}$), which is zero for a bilayer whose two leaflets are identical. This is the most general energy that is quadratic in the curvatures and does not depend on the orientation of the principal directions in the surface, as must be true for a fluid with no preferred in-plane direction.

**Mechanism.** Bending a bilayer stretches the outer leaflet and compresses the inner one. If each leaflet has area modulus $K_a/2$ and its middle sits a distance $\delta$ from the mid-surface, bending into a cylinder of radius $R$ strains the leaflets by $\pm\delta/R$, costing $2\times\tfrac12(K_a/2)(\delta/R)^2=K_a\delta^2/(2R^2)$ per unit area. A cylinder has $c_1=1/R$, $c_2=0$, so Helfrich's energy is $\kappa/(2R^2)$. Comparing, $\kappa\approx K_a\delta^2$. With $K_a=0.2\unit{N/m}$ and $\delta\approx1\unit{nm}$, roughly a quarter of the bilayer thickness, this gives $\kappa\approx2\times10^{-19}\unit{J}$, the right order of magnitude. The bending rigidity is small because the sheet is thin: it scales with the square of the thickness.

**A sphere costs the same whatever its size.** For a sphere of radius $R$, $c_1=c_2=1/R$, so with $c_0=0$ the first term gives $\tfrac{\kappa}{2}(2/R)^2\times4\pi R^2=8\pi\kappa$. The second gives $\bar\kappa\times4\pi$, because the integral of $K$ over any closed surface without handles is $4\pi$ (the Gauss–Bonnet theorem). The energy to close a flat sheet into a vesicle is therefore independent of its radius, and the $\bar\kappa$ term matters only when the topology changes, for instance when a vesicle buds off or two membranes fuse.

## Thermal undulations

A nearly flat membrane can be described by its height $h(x,y)$ above a reference plane. For small slopes $2H\approx\nabla^2h$, and adding a tension $\sigma$ (in $\mathrm{N/m}$) that penalises excess area, the energy of a patch of projected area $A$ is

$$
E = \int\left[\frac{\kappa}{2}(\nabla^2h)^2 + \frac{\sigma}{2}|\nabla h|^2\right]\dd x\,\dd y .
$$

Write $h$ as a sum of plane waves, $h=\sum_{\vec q}h_{\vec q}\,e^{i\vec q\cdot\vec r}$ (a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) on the patch). Each derivative brings down a factor $i\vec q$, the cross terms between different waves integrate to zero, and

$$
E = \frac{A}{2}\sum_{\vec q}\left(\kappa q^4+\sigma q^2\right)|h_{\vec q}|^2 .
$$

Because $h$ is real, $h_{-\vec q}$ is the complex conjugate of $h_{\vec q}$, and the pair of terms $\pm\vec q$ together contribute $A(\kappa q^4+\sigma q^2)(a^2+b^2)$, where $a$ and $b$ are the real and imaginary parts of $h_{\vec q}$. These are two independent quadratic degrees of freedom, so by the [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md) each carries an average energy $\tfrac12k_BT$. Hence $\langle a^2\rangle=\langle b^2\rangle=k_BT/[2A(\kappa q^4+\sigma q^2)]$ and

$$
\langle|h_{\vec q}|^2\rangle = \frac{k_BT}{A\left(\kappa q^4+\sigma q^2\right)} .
$$

Long waves fluctuate enormously. Below the crossover $q_c=\sqrt{\sigma/\kappa}$ tension dominates and the spectrum falls as $q^{-2}$; above it bending dominates and it falls as $q^{-4}$. Measuring this spectrum on the flickering outline of a giant vesicle, a method called flicker-noise spectroscopy, is a standard way to determine $\kappa$.

![Left: a lipid bilayer, two layers of molecules with their water-loving heads outwards and oily tails inwards, following an undulating mid-surface. Right: mean-square undulation amplitude per mode against wavenumber on logarithmic axes, falling as q to the minus four for a tensionless membrane, and as q to the minus two below the crossover wavenumber when a tension of 10⁻⁶ N/m is present.](../../../figures/condensed-matter-physics/soft-matter/membrane-fluctuation-spectrum.svg)

The figure shows the molecular picture on the left and, on the right, the spectrum above for the bending rigidity of the worked example, with and without a small tension.

## Worked example: a POPC membrane

Flicker-noise measurements on vesicles of the common lipid POPC at $23\,^\circ\mathrm{C}$ give $\kappa\approx1.05\times10^{-19}\unit{J}$. At $T=296\unit{K}$, $k_BT=4.09\times10^{-21}\unit{J}$, so $\kappa\approx26\,k_BT$.

- **Closing a vesicle.** $8\pi\kappa=8\pi\times1.05\times10^{-19}=2.6\times10^{-18}\unit{J}\approx650\,k_BT$, for a vesicle of any size.
- **Bending versus stretching.** For a patch $10\unit{\mu m}\times10\unit{\mu m}$, bending it into part of a sphere of radius $10\unit{\mu m}$ costs $2\kappa/R^2\times A=2\times1.05\times10^{-19}/10^{-10}\times10^{-10}=2.1\times10^{-19}\unit{J}$, about $51\,k_BT$. Stretching the same patch by $1\,\%$ with $K_a=0.2\unit{N/m}$ costs $\tfrac12\times0.2\times(0.01)^2\times10^{-10}=1.0\times10^{-15}\unit{J}$, about $2.4\times10^5\,k_BT$: five thousand times more.
- **How much does it flicker?** For a tensionless square patch of side $L$, summing the spectrum over all modes from the longest wave, $q_\text{min}=2\pi/L$, turns into the integral $\langle h^2\rangle=\frac{1}{(2\pi)^2}\int\frac{k_BT}{\kappa q^4}\,2\pi q\,\dd q=\frac{k_BT}{4\pi\kappa q_\text{min}^2}=\frac{k_BT\,L^2}{16\pi^3\kappa}$. For $L=10\unit{\mu m}$ this gives a root-mean-square height of $L/\sqrt{16\pi^3\times25.7}=89\unit{nm}$, more than fifteen times the bilayer thickness, and enough to be seen in an optical microscope.
- **With tension.** For $\sigma=10^{-6}\unit{N/m}$, $q_c=\sqrt{10^{-6}/1.05\times10^{-19}}=3.1\times10^6\unit{m^{-1}}$, a wavelength $2\pi/q_c=2.0\unit{\mu m}$. Waves longer than this are flattened by the tension.

## Checks

- **Dimensions.** $\kappa$ is an energy and curvature squared times area is dimensionless, so $f\,\dd A$ is in joules. In the spectrum, $\kappa q^4$ and $\sigma q^2$ are both in $\mathrm{J/m^4}$, and $k_BT/(A\kappa q^4)$ is in $\mathrm{m^2}$, the units of a squared height.
- **Stiff limit.** As $\kappa\to\infty$ the fluctuations vanish and the membrane is flat.
- **Size dependence.** $\langle h^2\rangle\propto L^2$: the larger the patch, the rougher it is in absolute terms, while the typical slope stays small as long as $\kappa\gg k_BT$.

## Common mistakes

- **Treating a membrane as a thin elastic plate.** A plate resists in-plane shear; a fluid membrane does not, which is why only curvature invariants appear in its energy.
- **Confusing tension with the area modulus.** $\sigma$ is the small effective tension that pulls out undulations; $K_a$ resists changing the area per molecule and is about $10^5$ times larger in the example above.
- **Forgetting that $\kappa$ is only a few tens of $k_BT$.** Thermal undulations are not a small correction: they set the shapes and interactions of vesicles.
- **Using the small-slope spectrum for strongly curved shapes.** The plane-wave result assumes $|\nabla h|\ll1$; closed vesicles need spherical harmonics instead.

## Connections

Membranes use the geometry of [curvature](../../geometry/differential-geometry/curvature.md), the [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md) and [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md). Their energy borrows its form from the elasticity of nematics, described on the page *Liquid crystals*. They separate compartments of different composition, which is the setting of [osmotic pressure](../../thermodynamics/open-and-chemical-systems/osmotic-pressure.md). In soft matter they sit alongside *Polymers*, one-dimensional chains whose shapes are likewise ruled by thermal fluctuations, and *Colloids*, whose vesicles and micelles are made of the same amphiphiles.
