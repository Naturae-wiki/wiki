---
id: pathology/cell-injury/cell-injury-and-death
title: "Cell injury and cell death"
summary: "How stresses beyond a cell's capacity to adapt cause reversible injury such as cell swelling and, past a point of no return, cell death by necrosis or apoptosis."
prerequisites: [pathology/cell-injury/cellular-adaptations-to-stress, physiology/cell-physiology/membrane-transport]
tags: [pathology, cell-injury, necrosis, apoptosis, cell-death, atp]
aliases: [danno cellulare e morte cellulare, danno reversibile e irreversibile, necrosi e apoptosi]
references:
  - title: "Transient receptor potential melastatin 4 and cell death"
    author: "J. M. Simard, S. K. Woo, V. Gerzanich"
    url: "https://doi.org/10.1007/s00424-012-1166-z"
    license: "CC-BY-4.0"
    note: "Accidental and regulated necrosis, swelling by sodium entry, blebs and membrane rupture, mitochondrial transition pore, ATP depletion of 80 to 85 % before necrosis."
  - title: "Host Cell Death and Modulation of Immune Response against Mycobacterium tuberculosis Infection"
    author: "A. Vu, I. Glassman, G. Campbell, S. Yeganyan, J. Nguyen, A. Shin, V. Venketaraman"
    url: "https://doi.org/10.3390/ijms25116255"
    license: "CC-BY-4.0"
    note: "Intrinsic and extrinsic apoptosis, caspases, clearance by phagocytes, inflammation after necrosis; necroptosis, pyroptosis, ferroptosis."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A cell is a leaky boat that stays afloat because its pumps never stop. Sodium seeps in, and pumps throw it out again, at a constant cost in ATP. Many different insults, from lack of oxygen to a poison, end in the same way: the pumps slow down, or the hull is damaged. If the cause is removed in time, the boat is baled out and sails on. If not, there comes a moment after which repair is no longer possible. This page describes the road from stress to that moment, and the two main ways in which a cell then dies.

## Definitions

When demands on a cell change moderately and slowly, it adjusts its size, number or type: these are the [adaptations](cellular-adaptations-to-stress.md), such as hypertrophy and atrophy. **Cell injury** begins when the stress is too great, too sudden or too long for adaptation, or when it damages the cell's parts directly.

- **Reversible injury** disturbs function and structure, but the cell recovers if the cause is removed.
- **Irreversible injury** has passed a **point of no return**: the cell will die even if conditions become normal again.
- **Necrosis** is death with swelling and rupture of the membrane. The contents escape and provoke inflammation.
- **Apoptosis** is an orderly death, carried out by the cell's own enzymes. The cell shrinks and breaks into pieces that remain wrapped in membrane and are eaten by neighbours or phagocytes.

The causes fall into a few groups: lack of oxygen or of blood supply, physical agents such as heat and radiation, chemicals and drugs, microbes, immune reactions, genetic defects, and nutritional imbalance. What a given cause does depends on its strength and duration, and on the cell: a neuron tolerates lack of oxygen far less well than a fibroblast.

## How a cell is damaged

Whatever the cause, four systems matter most. They depend on one another, so that failure of one spreads to the others.

1. **Energy.** Without oxygen or working mitochondria, ATP production falls to what glycolysis can supply.
2. **Membranes.** They separate the inside from the outside, and the digestive enzymes of the lysosomes from the rest.
3. **Calcium.** Its concentration in the cytosol is kept some ten thousand times lower than outside. If it rises and stays high, it activates enzymes that digest proteins, lipids and DNA.
4. **Proteins and DNA.** Misfolded proteins or broken DNA, if not repaired, set off the cell's own programme of death. Reactive oxygen species attack both, as well as membranes; see *free radical injury and oxidative stress*.

**From lack of ATP to swelling.** The sodium pump moves 3 Na⁺ out and 2 K⁺ in for each ATP, as described under [membrane transport](../../physiology/cell-physiology/membrane-transport.md). When ATP runs short, sodium that leaks in is no longer removed. The membrane potential falls, chloride follows sodium, and water follows both. The cell swells, and so do its endoplasmic reticulum and mitochondria. Because glycolysis goes on without oxygen, lactic acid builds up and the cell becomes acid. Blisters of membrane, called **blebs**, appear where the skeleton of the cell lets go of its membrane.

**Up to here everything can be undone.** If oxygen returns, the pumps restart and the volume goes back to normal.

**The point of no return** is not marked by a single event. Two changes characterise it: mitochondria that cannot recover, because pores open in their inner membrane and abolish the gradient that drives ATP synthesis, and severe damage to membranes. In experiments, necrosis generally needs ATP to fall by 80 to 85 % or more.

![Upper row: a healthy cell with round nucleus and small mitochondria; a reversibly injured cell, larger, with swollen mitochondria and blebs but a whole membrane, linked to the healthy cell by arrows in both directions; then, beyond a dashed line marked point of no return, a necrotic cell with a broken red outline from which the contents escape. Lower row, apoptosis: after a signal to die, with ATP available, the cell shrinks and its chromatin condenses, it divides into bodies wrapped in membrane, and a phagocyte eats them.](../../../figures/pathology/cell-injury/injury-necrosis-apoptosis.svg)

## Necrosis and apoptosis compared

| | Necrosis | Apoptosis |
|---|---|---|
| Cell size | swells | shrinks |
| Membrane | ruptures | stays whole; blebs become separate bodies |
| Nucleus | fades, shrinks or breaks up | chromatin condenses, DNA is cut in an orderly way |
| ATP | depleted | required |
| Extent | usually groups of neighbouring cells | often single cells |
| Inflammation | yes | little or none |
| Occurrence | almost always pathological | physiological or pathological |

Apoptosis is carried out by proteases called **caspases**, which exist in the cell in inactive form. They are switched on by two routes. In the **intrinsic** route, internal damage makes mitochondria release cytochrome c, which activates caspase 9. In the **extrinsic** route, a signal molecule binds a death receptor on the surface, such as Fas, and activates caspase 8. Both lead to the same executioner caspases, 3 and 7. The details belong to *apoptosis*, and the appearances of dead tissue to *patterns of necrosis*.

Much apoptosis is normal: it removes lymphocytes that react against the body, cells between the fingers of the embryo, and worn-out cells of the intestinal lining.

## Worked example: how long the ATP lasts, and how much a cell swells

**The energy reserve.** An adult holds about 0.1 mol of ATP and recycles about 100 mol a day, as worked out under [cellular energy metabolism](../../physiology/cell-physiology/cellular-energy-metabolism.md). If production stopped and use continued at the same rate, the store would last

$$
t = \frac{0.1\unit{mol}}{100\unit{mol/day}} = 10^{-3}\unit{day} = 86\unit{s} ,
$$

and a fall by 80 % would take 69 s. ATP is a flow, not a reserve. In practice cells hold out longer, some of them much longer, because creatine phosphate and glycolysis supply some ATP and because a cell short of energy cuts its consumption. This margin is what makes injury reversible for a time. The order of magnitude still explains why loss of blood supply disturbs function within a minute or so.

**The swelling.** Water crosses most cell membranes easily, so at equilibrium the osmolarity inside equals that outside, $c_o$, taken as constant. If the cell contains $N$ osmoles of solute, its water volume is $V = N/c_o$. When the pump fails and $\Delta N$ osmoles of sodium and chloride enter,

$$
\frac{V}{V_0} = \frac{N_0 + \Delta N}{N_0} = 1 + \frac{\Delta N}{N_0} .
$$

Take $c_o = 290\unit{mmol/L}$ of osmotically active particles. A net gain of 58 mmol for each litre of original cell water gives $V/V_0 = 1 + 58/290 = 1.20$: the cell water has grown by 20 %. **Checks:** with $\Delta N = 0$ the volume is unchanged; if $\Delta N$ is negative, because potassium and chloride leave, the cell shrinks, which is what happens in apoptosis. The net gain is what counts: sodium that merely replaces potassium one for one leaves $N$, and so the volume, as it was. The numbers for the gain are chosen for illustration.

## Function fails before form

Loss of function comes first, then changes visible under the electron microscope, then those visible under the light microscope, and last those visible to the naked eye. A heart muscle cell without oxygen stops contracting within minutes, while necrosis becomes visible in stained tissue only after hours. A cell that looks normal is therefore not proved to be healthy, and tissue taken from someone who died soon after a heart attack may look normal.

Rupture of the membrane also has a use in diagnosis. Proteins that belong inside cells, such as cardiac **troponin**, appear in the blood when many cells of a tissue die. They show that cells are damaged, but not by what cause.

## Misconceptions and limits

**"Necrosis is accidental and apoptosis is programmed."** This is a good first division, but there are regulated forms of death that end in rupture. **Necroptosis** and **pyroptosis** use dedicated proteins to open the membrane and are inflammatory; **ferroptosis** depends on iron and oxidised lipids. The same insult can cause apoptosis at a low dose and necrosis at a high one, because apoptosis needs ATP and a cell that has run out of it cannot complete the programme.

**"Swelling means the cell is dying."** Swelling is the classic sign of reversible injury. Without the later changes it does not predict death.

**"Restoring the blood supply only does good."** It is necessary to save cells that are still viable, yet the return of oxygen adds damage of its own; see *ischaemic and reperfusion injury*.

**"Dead cells and a dead organism look alike."** After the death of the body, cells digest themselves (autolysis) without inflammation. Necrosis happens in a living body, which reacts to it.

**Limit of the swelling model.** It takes the membrane as perfectly permeable to water and the gain of salt as given. How fast the salt enters depends on channels that differ between cells.

## Place in the wiki

This page follows [cellular adaptations to stress](cellular-adaptations-to-stress.md), of which it is the failure. *Apoptosis*, *patterns of necrosis* and *free radical injury and oxidative stress* treat its parts in depth, and *acute inflammation* describes the reaction of living tissue to necrosis.
