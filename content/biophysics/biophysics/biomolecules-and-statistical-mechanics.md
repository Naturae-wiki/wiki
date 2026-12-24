---
id: biophysics/biophysics/biomolecules-and-statistical-mechanics
title: "Biomolecules and their statistical mechanics"
summary: "Statistical mechanics of DNA, RNA and proteins as polymers, including elasticity and thermal fluctuations."
prerequisites: []
tags: [biophysics, polymers, entropic-elasticity, worm-like-chain, persistence-length, dna]
aliases: [biomolecole e meccanica statistica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: "Ideal chain"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ideal_chain"
    license: "CC-BY-SA-4.0"
    note: "Gaussian distribution of the end-to-end vector, entropy proportional to the log of its probability density, purely entropic force, Langevin force-extension law and its Hookean small-force limit."
  - title: "Worm-like chain"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Worm-like_chain"
    license: "CC-BY-SA-4.0"
    note: "Exponential decay of tangent correlations with decay length P, Kuhn length equal to 2P, dsDNA persistence length of 40-50 nm, the Marko-Siggia interpolation formula and its accuracy (about 15 %)."
  - title: "Persistence length"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Persistence_length"
    license: "CC-BY-SA-4.0"
    note: "Definition as the length over which tangent correlations are lost; relation to bending stiffness and temperature."
---

DNA, RNA and proteins are long chains of repeated units, and at body temperature every bond in them is shaken by collisions with water molecules carrying an energy of order $k_\text{B}T$. A biomolecule is therefore never a single rigid shape but a *distribution* of shapes, and the tools of statistical mechanics, the Boltzmann factor, entropy and free energy, decide which shapes it takes and how it responds to a pull. The picture to keep in mind is a cooked noodle being stirred in a pot: its two ends are much closer together than its length, because there are far more crumpled shapes than straight ones. Pulling the ends apart is resisted not because any bond is stretched but because the straight shapes are rare. This *entropic elasticity* is the central idea of the page.

## The energy scale and the two-state picture

At room temperature, $T = 298\unit{K}$, the thermal energy is

$$
k_\text{B}T = (1.381\times10^{-23}\unit{J/K})(298\unit{K}) = 4.11\times10^{-21}\unit{J} = 4.11\unit{pN\,nm},
$$

or $2.48\unit{kJ/mol}$ per mole. The unit $\mathrm{pN\,nm}$ is natural in biophysics: molecular forces are piconewtons and molecular lengths are nanometres. Hydrogen bonds and other non-covalent interactions that hold a folded protein or a double helix together are worth a few $k_\text{B}T$ each, so thermal motion constantly makes and breaks them, while covalent bonds (about $100\,k_\text{B}T$) survive.

The simplest statistical model of a biomolecule has only two states, say folded (F) and unfolded (U), with free energy difference $\Delta G = G_\text{U} - G_\text{F}$. Each state has a probability proportional to its Boltzmann factor, so the fraction in the folded state is

$$
f_\text{F} = \frac{e^{-G_\text{F}/k_\text{B}T}}{e^{-G_\text{F}/k_\text{B}T} + e^{-G_\text{U}/k_\text{B}T}} = \frac{1}{1 + e^{-\Delta G/k_\text{B}T}}.
$$

Here $\Delta G$ is a *free* energy, $\Delta H - T\Delta S$, because each "state" is itself a huge collection of microscopic conformations: the unfolded state has a large conformational entropy, which is what makes it win at high temperature. This is the same bookkeeping as the [Helmholtz free energy](../../thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md), applied to one molecule. For example, $\Delta G = 20\unit{kJ/mol}$ at $298\unit{K}$ gives $\Delta G/k_\text{B}T = 20/2.48 = 8.1$, so the unfolded fraction is $e^{-8.1} \approx 3\times10^{-4}$: the molecule is folded almost all the time yet spends a measurable fraction unfolded.

## The ideal chain and entropic elasticity

To describe shape, model the chain as $N$ rigid segments of length $b$ whose directions are independent and random, the **freely jointed chain**. The end-to-end vector is the sum of the segment vectors, $\vec R = \sum_{i=1}^N \vec b_i$. Because $\langle \vec b_i\rangle = 0$ and $\langle \vec b_i\cdot\vec b_j\rangle = b^2\delta_{ij}$,

$$
\langle R^2\rangle = \sum_{i,j}\langle \vec b_i\cdot\vec b_j\rangle = Nb^2 .
$$

The typical size grows as $\sqrt N\,b$, not as the contour length $L = Nb$: this is a [random walk](../../probability-and-statistics/stochastic-processes/stochastic-processes.md) in space. For large $N$ the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md) makes each Cartesian component of $\vec R$ Gaussian with variance $Nb^2/3$, so

$$
p(\vec R) = \left(\frac{3}{2\pi N b^2}\right)^{3/2} \exp\!\left(-\frac{3R^2}{2Nb^2}\right).
$$

The number of conformations with a given $\vec R$ is proportional to $p(\vec R)$, so by Boltzmann's formula the [entropy](../../thermodynamics/second-law/entropy.md) is $S(\vec R) = k_\text{B}\ln p(\vec R) + \text{const}$. All conformations have the same energy, so the free energy at fixed ends is purely entropic:

$$
F(\vec R) = -TS(\vec R) = \text{const} + \frac{3k_\text{B}T}{2Nb^2}R^2 .
$$

Holding the ends apart therefore needs a force $\vec f = \partial F/\partial\vec R$,

$$
\vec f = \frac{3k_\text{B}T}{Nb^2}\,\vec R ,
$$

a Hookean spring with constant $k = 3k_\text{B}T/(Nb^2)$, where $f$ is in newtons, $R$ in metres and $k$ in $\mathrm{N/m}$. *Dimensional check:* $k_\text{B}T$ is an energy and $Nb^2$ an area, so $k$ is energy per area, $\mathrm{J/m^2} = \mathrm{N/m}$. The spring gets *stiffer* when the temperature rises, the opposite of a metal spring, and that is the signature of an entropic force.

The Gaussian result fails when $R$ approaches $L$, because a chain cannot be stretched beyond its length. The exact force-extension law of the freely jointed chain follows from one segment in a force $f$ along $z$: its energy is $-fb\cos\theta$, its partition function is $Z = \int e^{y\cos\theta}\,\dd\Omega = 4\pi\sinh y/y$ with $y = fb/k_\text{B}T$, and $\langle\cos\theta\rangle = \dd\ln Z/\dd y$. Hence

$$
\frac{\langle x\rangle}{L} = \coth y - \frac{1}{y} \equiv \mathcal L(y), \qquad y = \frac{fb}{k_\text{B}T},
$$

the Langevin function. For small $y$, $\mathcal L(y) \approx y/3$, which gives back $f = 3k_\text{B}T\,x/(Nb^2)$; for large $y$, $\mathcal L \to 1 - 1/y$, so the force diverges as $x \to L$.

## The worm-like chain and the persistence length

Double-stranded DNA is not a chain of hinges but a continuous elastic rod that bends a little everywhere. The **worm-like chain** describes it by a bending energy $\tfrac12\kappa\int_0^L (\dd\hat t/\dd s)^2\,\dd s$, where $\hat t(s)$ is the unit tangent at arc length $s$ and $\kappa$ (units $\mathrm{J\,m}$) is the bending stiffness. Thermal bending makes the tangent forget its direction: over a short piece $\Delta s$, each of the two bending angles has mean square $k_\text{B}T\,\Delta s/\kappa$ by [equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md), so $\langle\cos\theta\rangle \approx 1 - \Delta s/P$ with

$$
P = \frac{\kappa}{k_\text{B}T}.
$$

Independent pieces multiply their $\langle\cos\theta\rangle$ factors, which in the limit gives the exponential decay $\langle\hat t(s)\cdot\hat t(s')\rangle = e^{-|s-s'|/P}$. The **persistence length** $P$ is the length over which the chain "remembers" its direction. Integrating the correlation twice, with $\vec R = \int_0^L\hat t\,\dd s$,

$$
\langle R^2\rangle = \int_0^L\!\!\int_0^L e^{-|s-s'|/P}\,\dd s\,\dd s' = 2PL - 2P^2\left(1 - e^{-L/P}\right).
$$

*Limiting cases:* for $L \ll P$, expanding the exponential to second order gives $\langle R^2\rangle = L^2$, a straight rod; for $L \gg P$ it gives $2PL$, which matches the freely jointed result $Nb\cdot b$ if the segment length is $b = 2P$. This $b$ is called the **Kuhn length**, and it is how one maps a stiff polymer onto a random walk.

For dsDNA in physiological salt, $P$ is about $50\unit{nm}$ (roughly 150 base pairs at $0.34\unit{nm}$ per base pair). Single-stranded nucleic acids and unfolded polypeptides are far more flexible, with persistence lengths of order a nanometre. No closed form exists for the worm-like chain's force-extension curve, but the interpolation of Marko and Siggia is accurate to about 15 %:

$$
\frac{fP}{k_\text{B}T} = \frac{1}{4\left(1 - x/L\right)^2} - \frac14 + \frac{x}{L}.
$$

Expanding for small $x/L$ gives $f \approx \tfrac32(k_\text{B}T/P)(x/L)$, the same spring as the Gaussian chain with $b = 2P$, a useful consistency check.

![Left: a freely jointed chain of 60 segments and its end-to-end vector $\vec R$. Right: force against relative extension for dsDNA ($P = 50$ nm, $T = 298$ K; the horizontal line marks $k_\text{B}T/P \approx 0.08$ pN) in the worm-like chain (solid), the freely jointed chain with $b = 2P$ (dashed) and the Gaussian spring (dotted); all agree at small force and differ near full extension](../../../figures/biophysics/biophysics/polymer-chain-elasticity.svg)

## Worked example: stretching lambda-phage DNA

The genome of bacteriophage lambda has about $48\,500$ base pairs, so its contour length is $L = 48\,500\times0.34\unit{nm} \approx 16.5\unit{\mu m}$. With $P = 50\unit{nm}$, $L \gg P$ and

$$
\sqrt{\langle R^2\rangle} \approx \sqrt{2PL} = \sqrt{2(50\unit{nm})(16\,500\unit{nm})} \approx 1.28\unit{\mu m}.
$$

Left alone, the molecule is a loose coil a little over a micrometre across. Its small-force spring constant is

$$
k = \frac{3k_\text{B}T}{2PL} = \frac{3(4.11\unit{pN\,nm})}{1.65\times10^{6}\unit{nm^2}} = 7.5\times10^{-6}\unit{pN/nm},
$$

so by equipartition the end-to-end distance along a pulling axis fluctuates by $\sqrt{k_\text{B}T/k} = \sqrt{4.11/7.5\times10^{-6}}\unit{nm} \approx 0.74\unit{\mu m}$ when the ends are held loosely: thermal fluctuations are as large as the molecule itself. From the Marko-Siggia formula, with $k_\text{B}T/P = 0.082\unit{pN}$, extending the molecule to half its length ($x/L = 0.5$) takes $0.082\times(1 - 0.25 + 0.5)\unit{pN} = 0.10\unit{pN}$, while reaching $x/L = 0.9$ takes $0.082\times(25 - 0.25 + 0.9)\unit{pN} = 2.1\unit{pN}$. Going from half to nine tenths of the length costs twenty times more force than the first half, exactly the steep rise in the figure. These forces are in the range that optical and magnetic tweezers measure.

## Common mistakes and limits of the models

- **Confusing size with length.** A polymer's size is $\sqrt{\langle R^2\rangle}$, not $L$; for lambda DNA they differ by a factor of about 13.
- **Thinking the stiffness is in the bonds.** At low force the restoring force is entropic and proportional to $T$. Bond stretching only matters near full extension, where real dsDNA departs from the worm-like chain: it stretches elastically, and at a few tens of piconewtons it undergoes an overstretching transition the model does not contain.
- **Mixing up $P$ and $b$.** The Kuhn length is twice the persistence length; using $P$ in the freely jointed formulas gives the wrong spring constant by a factor of two.
- **Forgetting the solvent.** Ideal-chain formulas ignore self-avoidance and interactions with water and ions. Real chains in good solvent swell beyond $\sqrt N$ scaling, and DNA's persistence length depends on salt because its charged backbone repels itself.
- **Treating a two-state $\Delta G$ as an energy.** It contains entropy, so it depends on temperature, and a protein can unfold on heating even though no bond energy has changed.

## Where this leads

These ideas are the starting point for the rest of biophysics. *Protein folding* extends the two-state picture to energy landscapes in which the chain's entropy competes with its interactions. *Biological membranes* use the same bending-elasticity argument in two dimensions, with a bending modulus in place of $\kappa$. *Molecular motors* work against forces of a few piconewtons, set by the scale $k_\text{B}T$ divided by a nanometre step, against the thermal fluctuations described here.
