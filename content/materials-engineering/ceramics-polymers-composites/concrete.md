---
id: materials-engineering/ceramics-polymers-composites/concrete
title: "Concrete"
summary: "Cement hydration, the water-cement ratio, strength in compression and tension, curing, shrinkage and durability."
prerequisites: [materials-engineering/mechanical-behaviour/classes-of-engineering-materials, materials-engineering/mechanical-behaviour/tensile-test]
tags: [concrete, cement, hydration, porosity, durability]
aliases: ["calcestruzzo", "rapporto acqua-cemento", "idratazione del cemento"]
references:
  - title: "Concrete"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Concrete"
    license: "CC-BY-SA-4.0"
    note: "Checked: hydration of tricalcium silicate, lower water-cement ratio gives stronger concrete, low tensile strength, moist curing, carbonation lowers pH. Powers model and formulas not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Concrete is poured as a thick suspension and becomes an artificial stone within hours. It does not harden by drying. The cement **reacts with the water**, and the solid products grow into the space that the water occupied, binding sand and gravel together. The space they fail to fill remains as pores, and the pores largely decide how strong and how durable the concrete is. Most of the practical rules, such as using little water and keeping the surface wet, follow from this one picture.

## What happens when cement meets water

Concrete is a composite of **aggregate** (sand and gravel) in a matrix of **cement paste** (cement and water). Among the [classes of engineering materials](../mechanical-behaviour/classes-of-engineering-materials.md) it behaves like a ceramic: brittle, and much stronger in compression than in tension.

The main compound of Portland cement is tricalcium silicate, which reacts approximately as

$$
\mathrm{2\,Ca_3SiO_5 + 7\,H_2O \rightarrow Ca_3Si_2O_7\!\cdot\!4H_2O + 3\,Ca(OH)_2} + \text{heat} .
$$

The first product, calcium silicate hydrate, is a gel with very fine pores and variable composition, and it is the main binder. The second, calcium hydroxide, keeps the pore water strongly alkaline. The reaction is called **hydration**. The **degree of hydration** $\alpha$ is the fraction of cement that has reacted, from 0 to 1.

## Water-cement ratio and strength

The **water-cement ratio** $w/c$ is the mass of mixing water divided by the mass of cement. A simple volume balance, due to T. C. Powers, shows its effect. Count volumes per gram of cement.

1. The cement occupies $0.32\unit{cm^3}$, since its density is about $3.1\unit{g/cm^3}$. The water occupies $w/c$ in $\mathrm{cm^3}$.
2. A gram of cement that reacts binds about $0.23\unit{g}$ of water chemically and holds about $0.19\unit{g}$ in the gel pores, $0.42\unit{g}$ in all.
3. The products occupy slightly less than the reactants: the volume falls by about $0.064\unit{cm^3}$. The gel therefore fills $0.32 + 0.42 - 0.064 = 0.68\unit{cm^3}$.

After a degree of hydration $\alpha$ the gel fills $0.68\,\alpha$. The space open to it was that of the reacted cement and of the water, $0.32\,\alpha + w/c$. Their ratio is the **gel-space ratio**

$$
X = \frac{0.68\,\alpha}{0.32\,\alpha + w/c} .
$$

What remains are the **capillary pores**, with volume

$$
\left(0.32\,\alpha + \frac wc\right) - 0.68\,\alpha = \frac wc - 0.36\,\alpha .
$$

Tests on mortars are described well by the empirical law

$$
f_c = f_0\,X^3 ,
$$

where $f_c$ is the compressive strength and $f_0$ the strength that a gel without capillary pores would have, both in $\mathrm{MPa}$. Take $f_0 = 200\unit{MPa}$ as a round value.

| $w/c$ | $X$ at $\alpha = 0.7$ | $f_c$ at $\alpha = 0.7$ | $f_c$ at $\alpha = 0.3$ |
|---|---|---|---|
| 0.4 | 0.763 | $89\unit{MPa}$ | $14\unit{MPa}$ |
| 0.5 | 0.657 | $57\unit{MPa}$ | $8\unit{MPa}$ |
| 0.6 | 0.578 | $39\unit{MPa}$ | $5\unit{MPa}$ |
| 0.7 | 0.515 | $27\unit{MPa}$ | $3\unit{MPa}$ |

At $\alpha = 0.7$, going from 0.4 to 0.7 divides the strength by about 3. Along a row, strength grows with $\alpha$, that is, with time.

![Left: volume fractions of a cement paste with water-cement ratio 0.5 against degree of hydration, from the volume balance in the text; gel replaces cement and part of the capillary space. Right: strength from the cubic gel-space law with 200 MPa for pore-free gel, against water-cement ratio, at three degrees of hydration. The marker is the worked example.](../../../figures/materials-engineering/ceramics-polymers-composites/paste-volumes-and-strength.svg)

**Checks.** At $\alpha = 0$ the strength is zero. If capillary pores vanish, $w/c = 0.36\,\alpha$, then $X = 1$ and $f_c = f_0$. In a sealed paste, complete hydration needs $w/c \ge 0.42$, because water held in the gel is not available for more reaction. Concretes with less water are still strong: the unreacted cement grains act as hard aggregate.

## Curing, tension and shrinkage

**Curing** means keeping the concrete moist and at a suitable temperature, so that hydration can continue. If the surface dries early, $\alpha$ stops growing just where protection is needed. Strength is usually specified at 28 days, when most of it has developed.

**Tension.** Small cracks exist from the start, mostly around the aggregate. Compression tends to close many of them, while tension opens them. The tensile strength is typically about a tenth of the compressive strength. The European code EN 1992-1-1 (2004 edition) estimates, for ordinary concretes with characteristic strength $f_{ck}$ in $\mathrm{MPa}$ and mean strength $f_{cm} = f_{ck} + 8$,

$$
f_{ctm} = 0.30\,f_{ck}^{2/3}, \qquad E_{cm} = 22\left(\frac{f_{cm}}{10}\right)^{0.3} ,
$$

with $f_{ctm}$ in $\mathrm{MPa}$ and $E_{cm}$ in $\mathrm{GPa}$. These are empirical fits, so the units must be respected. A [tensile test](../mechanical-behaviour/tensile-test.md) by direct pulling is difficult on such a brittle material, and splitting or bending tests are usual.

**Shrinkage.** As water leaves the finest pores, the paste contracts. The aggregate restrains it, and the concrete as a whole shortens by a few parts in ten thousand. If the element is free, nothing breaks. If it is held at its ends, the prevented strain $\varepsilon_{sh}$ becomes a tensile stress. Creep relaxes part of it. With a creep coefficient $\varphi$ (creep strain divided by elastic strain),

$$
\sigma \approx \frac{E_{cm}\,\varepsilon_{sh}}{1 + \varphi} .
$$

## Worked example

A concrete contains $350\unit{kg}$ of cement and $175\unit{kg}$ of water per cubic metre, so $w/c = 0.50$.

**Strength and pores.** At $\alpha = 0.7$, $X = 0.476/0.724 = 0.657$ and $f_c = 200\cdot0.657^3 = 57\unit{MPa}$. The capillary pores are $0.50 - 0.252 = 0.248\unit{cm^3}$ per gram of cement, $30\%$ of the original paste volume of $0.82\unit{cm^3}$.

**Water.** The gel holds $0.42\cdot0.7\cdot350 = 103\unit{kg}$. The other $72\unit{kg}$ is in the capillary pores. Even complete hydration would take only $0.42\cdot350 = 147\unit{kg}$: the last $28\unit{kg}$ serves only to make the mix flow. Plasticising admixtures make it possible to use less.

**Restrained shrinkage.** Consider separately a code class with $f_{ck} = 30\unit{MPa}$. Then $f_{ctm} = 2.9\unit{MPa}$ and $E_{cm} = 33\unit{GPa}$. With $\varepsilon_{sh} = 400\times10^{-6}$ and $\varphi = 2$, full restraint gives $\sigma = 33\,000\cdot400\times10^{-6}/3 = 4.4\unit{MPa}$. This exceeds the tensile strength, so the concrete cracks. Joints and distributed reinforcement keep such cracks harmless: joints choose their position, and steel keeps them narrow.

## Durability

Steel bars in sound concrete are protected by the alkaline pore water, in which a thin passive film forms. Two processes can destroy it. Chlorides from sea water or de-icing salt break the film locally. **Carbonation** lowers the pH: carbon dioxide diffuses in and turns calcium hydroxide into carbonate.

A simple model gives its rate. The gas crosses the carbonated layer of depth $x$ from surface concentration $c_0$ to nearly zero at the front, so by [Fick's law](../microstructure-and-metals/solid-state-diffusion.md) the flux is $D\,c_0/x$. Each cubic metre consumes $a$ moles, so the front advances as

$$
a\,\frac{\dd x}{\dd t} = \frac{D\,c_0}{x}
\quad\Rightarrow\quad
x = \sqrt{\frac{2Dc_0}{a}\,t} = K\sqrt t .
$$

With an assumed $K = 4\unit{mm/year^{1/2}}$, the front reaches bars under $20\unit{mm}$ of cover in 25 years and under $40\unit{mm}$ in 100 years. Doubling the cover quadruples the time. Fewer capillary pores reduce $D$, so a low $w/c$ helps here too. Once the film is lost, [corrosion](../../physical-chemistry/electrochemistry/corrosion.md) can start if water and oxygen are present. Rust occupies more volume than the steel, and splits the cover.

## Common mistakes and limits

- **"Concrete hardens by drying."** It hardens by reaction, even under water. Drying stops the reaction.
- **Adding water on site to ease pouring.** It raises $w/c$ and lowers strength and durability.
- **Using $f_0X^3$ as a design formula.** Trapped air, aggregate and incomplete compaction also matter. Air must be added to the space in $X$. Strength is verified on specimens.
- **Mixing up cube and cylinder strengths.** A cube gives a higher value, because friction at the plates restrains more of it.
- **Counting on tensile strength.** Cracks from shrinkage or temperature may already have used it.

Because concrete is weak in tension, steel is placed where tension acts, as in [reinforced concrete beams](../../structural-engineering/structural-analysis/reinforced-concrete-beams.md). The bond between bar and concrete transfers load as in [fibre composites](fibre-composites.md). Why flaws control brittle solids is explained in [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md).
