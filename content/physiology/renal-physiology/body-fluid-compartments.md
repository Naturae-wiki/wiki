---
id: physiology/renal-physiology/body-fluid-compartments
title: "Body fluid compartments"
summary: "The division of body water into intracellular and extracellular compartments, their ionic compositions, and how water shifts between them."
prerequisites: [physiology/cell-physiology/osmosis-and-cell-volume]
tags: [physiology, body-water, intracellular-fluid, extracellular-fluid, plasma, osmolarity, sodium]
aliases: [compartimenti idrici dell'organismo, liquidi corporei, liquido intracellulare ed extracellulare]
references:
  - title: "Fluid compartments"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fluid_compartments"
    license: "CC-BY-SA-4.0"
    note: "Volumes in an average man: 28 L in cells, 10.5 L interstitial, 3.5 L plasma; cerebrospinal fluid about 150 mL; third space."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
More than half of an average adult is water, but the body is not one big bottle. It is more like a harbour town: a sea outside the houses, water inside every house, and a canal system that carries goods past all of them. The sea and the water in the houses differ completely in their salts, yet both are equally concentrated, because the walls let water through and keep salt where it is. From these two facts one can predict where a litre of water goes when it is drunk, and why losing salt water is a different thing from losing water.

## The compartments

A **compartment** is a volume of fluid within which substances mix freely, bounded by a barrier that some of them cannot cross.

- **Intracellular fluid** (ICF), the fluid inside all cells, holds about two thirds of body water. It is a sum of billions of tiny volumes that behave alike.
- **Extracellular fluid** (ECF) holds the remaining third. The capillary wall divides it into **interstitial fluid**, which bathes the cells, and **blood plasma**, about a quarter of it.
- **Transcellular fluids** are small volumes enclosed by an epithelium: cerebrospinal fluid (about $150\unit{mL}$), and the fluids of the joints, the eyes, the pleura and the gut. They are left out below.

For an average man of $70\unit{kg}$ the usual round figures are:

| compartment | volume | share of body mass |
|---|---|---|
| total body water | $42\unit{L}$ | $60\,\%$ |
| intracellular | $28\unit{L}$ | $40\,\%$ |
| extracellular | $14\unit{L}$ | $20\,\%$ |
| of which interstitial | $10.5\unit{L}$ | $15\,\%$ |
| of which plasma | $3.5\unit{L}$ | $5\,\%$ |

(One litre of water is counted as $1\unit{kg}$.) Blood is more than its plasma: it also contains the water inside blood cells, which belongs to the ICF.

The share of water varies a great deal, from about 75 % in a newborn to 50 % in an elderly man. Fat tissue contains little water, so people with more fat have a smaller share, and after puberty men generally have a water content 2 to 10 per cent higher than women. The numbers in the table are a model, not a norm.

![Top, a bar of 42 litres to scale: 28 litres inside cells, rich in potassium, 10.5 litres of interstitial fluid, rich in sodium, and 3.5 litres of plasma with the same ions and proteins, all at 290 milliosmoles per litre. Bottom, four boxes against a dashed normal outline. Gain of 3 litres of pure water: cells 30, outside 15 litres, 271 milliosmoles. Gain of isotonic salt water: cells 28, outside 17, 290. Loss of pure water: cells 26, outside 13, 312. Loss of isotonic salt water: cells 28, outside 11, 290.](../../../figures/physiology/renal-physiology/fluid-compartments.svg)

## Measuring a volume you cannot pour out

Add a known amount of a marker, let it mix, and measure its concentration. If the amount is $n$ and the final concentration $c$, the marker has spread through the volume

$$
V = \frac{n}{c}.
$$

What this measures depends on where the marker can go. Heavy water (deuterium oxide) follows ordinary water everywhere and gives total body water. A substance that crosses capillaries but does not enter cells gives the ECF; a marker bound to plasma proteins gives the plasma volume. The rest follows by subtraction: ICF is total water minus ECF, and interstitial fluid is ECF minus plasma.

*Example.* A person drinks $11\unit{g}$ of heavy water, and some hours later, once it has mixed, body water contains $0.25\unit{g/L}$ more than before. Then $V = 11/0.25 = 44\unit{L}$. A correction is needed for losses in urine and for deuterium that is exchanged with other molecules.

## Two barriers, two rules

**The cell membrane** separates very different solutions. Outside, the main ions are sodium, at 135 to $145\unit{mmol/L}$ in plasma, chloride and bicarbonate. Inside, they are potassium, near $140\unit{mmol/L}$, and large, negatively charged phosphates and proteins; sodium is near $12\unit{mmol/L}$. The sodium pump maintains the difference, as explained under [membrane transport](../cell-physiology/membrane-transport.md). Water crosses easily. So sodium salts act as *effective* solutes of the ECF, making up some $90\,\%$ of its effective osmolarity, and potassium salts as those of the ICF. Each salt holds water on its own side.

**The capillary wall** lets water and small ions through and holds back proteins. Plasma has about $40\unit{g/L}$ of albumin, interstitial fluid about 10. Ion concentrations on the two sides are therefore nearly equal, with a small shift caused by the negative charge of albumin. Fluid is divided between plasma and interstitium by the balance of blood pressure and protein osmotic pressure, the subject of *Capillary exchange*.

## Where does the water go?

Let the ICF contain an amount $N_i$ of effective solute and the ECF an amount $N_e$. Water moves until both sides have the same osmolarity $c$ (a cell cannot sustain a difference, as shown under [osmosis and cell volume](../cell-physiology/osmosis-and-cell-volume.md)):

$$
\frac{N_i}{V_i} = \frac{N_e}{V_e} = c, \qquad V_i + V_e = V_t .
$$

From the first two equalities $N_i = cV_i$ and $N_e = cV_e$. Adding them gives $N_i + N_e = cV_t$, hence

$$
c = \frac{N_i + N_e}{V_t}, \qquad V_i = \frac{N_i}{c} = V_t\,\frac{N_i}{N_i + N_e}, \qquad V_e = V_t\,\frac{N_e}{N_i + N_e}.
$$

In words: **the total water and total solute set the osmolarity, and each side holds water in proportion to its solute.** In the model $N_i = 28 \times 290 = 8120\unit{mOsm}$ and $N_e = 14 \times 290 = 4060\unit{mOsm}$, together $12\,180$.

### Worked example: four times three litres

**Three litres of pure water are retained.** Solutes do not change, $V_t = 45\unit{L}$:

$$
c = \frac{12\,180}{45} = 271\unit{mOsm/L}, \qquad V_i = \frac{8120}{270.7} = 30\unit{L}, \qquad V_e = 15\unit{L}.
$$

Two litres have entered the cells. Only a twelfth of the water, $0.25\unit{L}$, stays in the plasma.

**Three litres of isotonic salt water are retained.** They bring $3 \times 290 = 870\unit{mOsm}$, all of which stay outside the cells. $N_e = 4930$, $V_t = 45$ and $c = 13\,050/45 = 290$, unchanged. $V_i = 28$, $V_e = 17\unit{L}$. The cells notice nothing, and plasma gains about a quarter, $0.75\unit{L}$.

**Three litres of pure water are lost.** $c = 12\,180/39 = 312\unit{mOsm/L}$, $V_i = 26$, $V_e = 13\unit{L}$. The cells give up two litres and protect the circulation: plasma shrinks by only $0.25\unit{L}$, or $7\,\%$.

**Three litres of isotonic fluid are lost**, as may happen in severe diarrhoea. $V_e = 11\unit{L}$ and $c$ stays at 290, so no water leaves the cells to help. Plasma falls by $0.75\unit{L}$, from $3.5$ to $2.75$, or $21\,\%$. The same number of litres costs three times as much plasma.

**Checks.** In each case $V_i + V_e = V_t$. If solute is added without water, $V_t$ stays 42 and water must leave the cells: with $290\unit{mOsm}$ of salt, $c = 12\,470/42 = 297$ and $V_i = 27.3\unit{L}$. If $N_e \to 0$, all the water would end up in the cells: without sodium there would be no extracellular fluid.

These are results before the kidney acts. In reality the kidney begins to correct a disturbance within hours, and the brain senses changes of osmolarity through thirst and antidiuretic hormone.

## What the plasma sodium concentration tells

Since sodium and its partner ions make up nearly all effective solute outside the cells, $c \approx 2[\mathrm{Na^+}]$. So the sodium *concentration* reports the ratio of solute to water in the whole body, not the *amount* of sodium. In the example of isotonic loss, sodium concentration is normal although $870\unit{mOsm}$ of salt are missing. The amount of sodium shows in the *volume* of the ECF instead.

When osmolarity changes, the brain is the organ most at risk, partly because the rigid skull leaves little room for swelling. If sodium falls quickly, brain cells swell; if it rises quickly, they shrink. Over hours to days they adapt by losing or gaining solute, and from then on a *rapid* return to normal may itself be harmful.

## Misconceptions and limits

- **"Most body water is in the blood."** Plasma holds about one part in twelve.
- **"Fluid that is drunk stays in the vessels."** Pure water spreads over all compartments, mostly into cells.
- **"Low plasma sodium means too little sodium in the body."** More often it means relatively too much water; total sodium may be low, normal or high.
- **"Dehydration is one condition."** Loss of water alone shrinks all compartments; loss of salt and water shrinks the ECF.
- **"All solutes count."** Urea crosses cell membranes and moves no water in the long run. Glucose counts little normally, but when insulin is lacking it stays outside the cells, and draws water from them.
- The model assumes two well-mixed compartments. Some extracellular water, in dense connective tissue and bone, mixes slowly. In illness fluid can also collect in places from which it returns slowly, the so-called *third space*.

## Place in the wiki

This page applies [osmosis and cell volume](../cell-physiology/osmosis-and-cell-volume.md) to the whole body. *Capillary exchange and Starling forces* treats the border between plasma and interstitium, *Regulation of water and sodium balance* the kidney's control of volume and osmolarity, *Oedema* the swelling of the interstitial space, and *Shock* what follows when too little fluid is left to fill the vessels.
