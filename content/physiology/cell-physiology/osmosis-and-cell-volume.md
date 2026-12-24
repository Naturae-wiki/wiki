---
id: physiology/cell-physiology/osmosis-and-cell-volume
title: "Osmosis and cell volume"
summary: "The movement of water across membranes driven by solute concentration differences, and how tonicity makes cells swell or shrink."
prerequisites: [physiology/cell-physiology/membrane-transport]
tags: [physiology, osmosis, tonicity, osmolarity, cell-volume, donnan-effect, haemolysis]
aliases: [osmosi e volume cellulare, tonicità, osmolarità e tonicità]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Tonicity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tonicity"
    license: "CC-BY-SA-4.0"
    note: "Hypertonic, isotonic and hypotonic; only impermeant solutes count; blood near 290 mOsm/L; iso-osmolar urea bursts red cells; saline of 9 g/L."
  - title: "Comparison of Isotonic Activation of Cell Volume Regulation in Rat Peritoneal Mesothelial Cells and in Kidney Outer Medullary Collecting Duct Principal Cells"
    author: "G. S. Baturina, L. E. Katkova, C. P. Schmitt, E. I. Solenov, S. G. Zarogiannis"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8533553/"
    license: "CC-BY-4.0"
    note: "Regulatory volume increase and decrease and the osmolytes involved; entry of urea into shrunken kidney duct cells restores their volume."
  - title: "Evidence for P-Glycoprotein Involvement in Cell Volume Regulation Using Coulter Sizing in Flow Cytometry"
    author: "J. Pasquier, D. Rioult, N. Abu-Kaoud, J. Hoarau-Véchot, M. Marin, F. Le Foll"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4519844/"
    license: "CC-BY-4.0"
    note: "MCF7 cells moved to 150 mOsm/kg swell within about 2 min; a drug-resistant line recovers in under 10 min, the ordinary line had not by 20 min."
---
Drop red blood cells into distilled water and within moments the cloudy suspension turns clear and red: the cells have swollen and burst. Drop them into strong brine and they shrivel. No salt has been forced into or out of them. **Water** has moved. It crosses cell membranes easily, partly through the lipid and much faster through channel proteins, the aquaporins, and it moves towards the side where dissolved particles are more concentrated. This movement is **osmosis**.

The picture to keep in mind is a crowd of trapped particles that dilute the water around them. Water flows from where it is purer to where it is more crowded, until both sides are equally crowded or something, such as a rigid wall, stops it. An animal cell has no rigid wall, so its volume simply follows the crowd.

## How strong is the drive?

What counts is the number of dissolved particles, not their size or kind. The **osmolarity** is the total concentration of particles, in osmoles per litre: $1\unit{mmol/L}$ of glucose gives $1\unit{mOsm/L}$, while $1\unit{mmol/L}$ of NaCl gives nearly $2$, because it splits into two ions. Blood plasma has about $290\unit{mOsm/L}$, with small variations between people and over the day.

Holding back the water would take the [osmotic pressure](../../thermodynamics/open-and-chemical-systems/osmotic-pressure.md) $\Pi = cRT$. At $37\unit{^\circ C}$, with $1\unit{mOsm/L} = 1\unit{mol/m^3}$,

$$
\Pi = (1\unit{mol/m^3})(8.314\unit{J\,mol^{-1}K^{-1}})(310\unit{K}) = 2.58\unit{kPa} \approx 19\unit{mmHg}.
$$

*Dimensions:* $\mathrm{J/m^3} = \mathrm{Pa}$. Plasma against pure water would give $290 \times 2.58 = 748\unit{kPa}$, over seven atmospheres.

**Can a cell resist?** A sphere of radius $r$ whose skin has tension $\sigma$ holds an excess pressure $2\sigma/r$. Pure lipid membranes tear at tensions of a few millinewtons per metre; with $5.7\unit{mN/m}$, the value measured for one lipid (see [Biological membranes](../../biophysics/biophysics/biological-membranes.md)), and $r = 5\unit{\mu m}$, the limit is $2.3\unit{kPa}$. That is less than $1\unit{mOsm/L}$. So inside and outside osmolarity must be practically equal at all times, and any difference is removed by moving water.

## Osmolarity is not tonicity

If a solute can cross the membrane, it does not hold water on either side for long. Only solutes that stay where they are, the **impermeant** or *effective* ones, set the final volume. **Tonicity** compares a fluid with a cell in terms of impermeant solutes only:

- in a **hypertonic** fluid the cell shrinks;
- in an **isotonic** fluid it keeps its volume;
- in a **hypotonic** fluid it swells.

Sodium counts as impermeant, although it leaks, because the pump returns it as fast as it enters. A solution of $9\unit{g}$ of NaCl per litre ($154\unit{mmol/L}$, about $290\unit{mOsm/L}$ once the imperfect separation of its ions is allowed for) is therefore close to isotonic. Urea crosses many membranes. A solution of pure urea with exactly the osmolarity of plasma is *iso-osmotic* but strongly *hypotonic*: urea enters, water follows, and red cells burst as if in water.

## The volume equation

Let a cell have normal volume $V_0$ in a fluid of impermeant osmolarity $c_0$. A fraction $b$ of it is solid matter that cannot leave; the rest is water, $(1-b)V_0$. Assume that the amount $n$ of solute inside stays fixed while water moves. Equality of osmolarity before and after gives

$$
n = c_0(1-b)V_0 = c\,(V - bV_0),
$$

and therefore

$$
\frac{V}{V_0} = b + (1-b)\,\frac{c_0}{c} .
$$

*Limits.* For $c = c_0$ the volume is $V_0$. For very large $c$ it falls to $bV_0$, a cell without free water, never to zero. As $c \to 0$ it grows without bound, which means that the cell bursts.

### Worked example

Take $b = 0.4$ and $c_0 = 290\unit{mOsm/L}$.

| Fluid outside (impermeant) | $V/V_0$ |
|---|---|
| $580\unit{mOsm/L}$ | $0.4 + 0.6\times0.5 = 0.70$ |
| $290\unit{mOsm/L}$ | $1.00$ |
| $250\unit{mOsm/L}$ | $0.4 + 0.6\times1.16 = 1.10$ |
| $145\unit{mOsm/L}$ | $0.4 + 0.6\times2 = 1.60$ |

Doubling the osmolarity does not halve the volume, because the solid part does not shrink.

**When does a red cell burst?** It can swell by becoming round, without stretching its membrane, until it is a sphere. With a normal volume of $90\unit{\mu m^3}$ and an area of $140\unit{\mu m^2}$ (round values assumed here), the sphere has $r = \sqrt{140/4\pi} = 3.34\unit{\mu m}$ and volume $156\unit{\mu m^3}$, or $1.73\,V_0$. Setting $V/V_0 = 1.73$ gives $c = 0.6\times290/1.33 = 131\unit{mOsm/L}$. Below this the membrane must tear. A cell that started as a sphere would have no such reserve: the disc shape is what lets the red cell tolerate swelling.

![Left, a cell in three fluids. In hypertonic fluid of 580 milliosmoles per litre water leaves and the cell is shrunken and spiky, volume times 0.7. In isotonic fluid of 290 water exchange is equal and the red cell keeps its disc profile. In hypotonic fluid of 145 water enters and the cell is a swollen ball, volume times 1.6. Right, computed relative volume against outside osmolarity: the curve falls steeply, passes 1 at 290, and flattens towards the solid part at 0.4; a dashed line at 1.73 marks where a red cell has become a sphere and bursts beyond](../../../figures/physiology/cell-physiology/cell-volume-tonicity.svg)

### Two solutes at once

Put the same cell into $145\unit{mOsm/L}$ of NaCl plus $290$ of urea. The total, $435$, is *hyperosmotic*. At first, before urea has entered, the cell shrinks towards $0.4 + 0.6\times290/435 = 0.80$. Then urea spreads evenly and no longer counts. The impermeant part is $145$, and the cell ends at $1.60$. The same fluid is hyperosmotic and hypotonic: shrinkage first, lasting swelling afterwards.

## Why cells need a pump to keep their volume

There is a hidden danger in every cell. It contains proteins and other charged molecules that cannot leave. Suppose that it had no pump, and that small ions of a salt, at concentration $c$ each outside, could all cross freely. Inside, let $p$ be the concentration of positive ions, $n$ that of negative ions and $x$ that of trapped molecules, each with $z$ negative charges.

- *Neutrality:* $p = n + zx$.
- *Balance of both ions at one common voltage* (each at its Nernst potential): $p/c = c/n$, so $pn = c^2$.

For any two positive numbers, $(p-n)^2 \ge 0$ gives $p + n \ge 2\sqrt{pn} = 2c$. The total inside is therefore

$$
p + n + x \;\ge\; 2c + x \;>\; 2c .
$$

The inside is *always* more concentrated than the outside. Water enters and dilutes $x$, but the inequality still holds for the diluted value, so swelling never reaches a balance. This is the **Donnan effect**. With $c = 145\unit{mmol/L}$, $x = 50\unit{mmol/L}$ and $z = 1$, chosen as an example, $p + n = \sqrt{x^2 + 4c^2} = 294$; the total is $344\unit{mOsm/L}$ against $290$ outside. The excess, $54\unit{mOsm/L}$ or $140\unit{kPa}$, is some sixty times what the membrane could bear.

The sodium pump removes the danger. By expelling sodium as fast as it leaks in, it makes sodium behave as an impermeant solute *outside*, which balances the trapped molecules *inside*. This is the **pump–leak** mechanism. If the pump stops, sodium and chloride enter, and the cell slowly swells. Plant cells take another way: a stiff wall holds the pressure.

## Active correction

Many cells do more than follow the equation. After swelling, they open channels and carriers that release potassium, chloride and small organic molecules; water follows them out. This is a **regulatory volume decrease**. After shrinking, they take up ions and organic solutes, a **regulatory volume increase**. In one experiment human breast cancer cells moved to $150\unit{mOsm/kg}$ swelled within about two minutes. One drug-resistant line was back to size in under ten minutes, while the ordinary line had not recovered after twenty. The equation above describes the first minutes, not the final state of such cells.

The brain is where swelling matters most, because the skull leaves little room. When sodium in the blood falls quickly, brain cells take up water; with slower change they have time to lose solutes and adapt.

## Common mistakes and limits

- **"Isotonic and iso-osmotic are the same."** Osmolarity belongs to a solution alone; tonicity is a relation between a solution and a particular cell.
- **"Water moves because salt pulls it."** No force acts between separated molecules. Water moves down its own [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md), which solutes lower.
- **"In isotonic fluid no water moves."** It moves equally in both directions.
- **"More sodium inside is only an electrical problem."** It is a volume problem too.
- The equation assumes ideal solutions, a constant $b$ and no regulation. Since $b$ differs between cell types, its value here is only illustrative.

## Place in the wiki

This page completes [Membrane transport](membrane-transport.md): solutes move, and water follows. *Resting membrane potential* follows the electrical side of the same pump–leak balance. *Body fluid compartments* applies tonicity to the whole body, and *Capillary exchange* uses the small osmotic pressure of plasma proteins across a vessel wall.
