---
id: pharmacology/autonomic-and-cardiovascular-drugs/diuretic-drug-classes
title: "Diuretics"
summary: "How loop, thiazide, potassium-sparing and osmotic diuretics block sodium reabsorption in different segments of the nephron to increase salt and water excretion."
prerequisites: [pathology/haemodynamic-disorders/oedema, pharmacology/pharmacodynamics/drug-target-families]
tags: [pharmacology, diuretics, nephron, sodium, potassium, kidney]
aliases: [diuretici, diuretici dell'ansa, diuretici tiazidici]
references:
  - title: "Diuretic Treatment in Heart Failure: A Practical Guide for Clinicians"
    author: "L. Wu, M. Rodriguez, K. El Hachem, C. Krittanawong"
    url: "https://doi.org/10.3390/jcm13154470"
    license: "CC-BY-4.0"
    note: "Targets of loop diuretics, thiazides, aldosterone antagonists and SGLT2 inhibitors; segment shares of sodium; secretion, threshold and ceiling; adverse effects."
  - title: "Optimizing Nephron Performance: The Old, the New, and the New-Old Diuretic Therapies"
    author: "F. D. Fuchs, G. S. Procianoy, L. G. Bottino, S. C. Fuchs, P. K. Whelton"
    url: "https://doi.org/10.3390/biomedicines13061413"
    license: "CC-BY-4.0"
    note: "Classes, sites and transporters; acetazolamide and SGLT2 inhibitors; adverse effects of each class."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The kidneys filter more than a kilogram of salt a day and take back almost all of it. A diuretic interferes with the taking back. A small failure in such a large recovery is enough to change the volume of the whole body.

A **diuretic** is a drug that increases the output of urine. Most do it by blocking the reabsorption of sodium, and water follows. [Oedema](../../pathology/haemodynamic-disorders/oedema.md) explains why sodium matters: each litre of fluid outside the cells is held there by about $140\unit{mmol}$ of it. This page explains mechanisms. It gives no advice on treatment for any person.

## One tube, several pumps

The filtered fluid runs through a chain of segments, and each one takes sodium back with its own transport proteins. [Drug target families](../pharmacodynamics/drug-target-families.md) introduced transporters and channels as targets. The diuretic classes are a list of such proteins, ordered along the tube.

![Scheme of one nephron from filter to urine. Carbonic anhydrase and SGLT2 inhibitors act at the proximal tubule, osmotic diuretics at the proximal tubule and the thin descending limb, loop diuretics at the thick ascending limb, which takes back 25 to 30 per cent of filtered sodium, thiazides at the distal convoluted tubule, 5 to 10 per cent, and potassium-sparing diuretics at the collecting duct](../../../figures/pharmacology/autonomic-and-cardiovascular-drugs/diuretic-sites.svg)

Two features decide how strong a class is. The first is the share of sodium its segment handles. The second is what lies downstream, because later segments recover part of what an earlier one lets through.

## The classes

**Loop diuretics** (*furosemide*, *bumetanide*, *torasemide*) block the sodium–potassium–chloride cotransporter NKCC2 in the thick ascending limb. This segment takes back about 25 to 30 per cent of filtered sodium, and the segments after it have a limited capacity. It also builds the salty medulla that the kidney needs to concentrate urine, so blocking it impairs concentration as well. This is the strongest class.

The drugs reach their target from the *urine* side. They are bound to albumin in blood, so little is filtered. Transporters of the proximal tubule secrete them into the fluid. When kidney function is poor, less drug arrives and the response weakens.

**Thiazides** (*hydrochlorothiazide*) and thiazide-like drugs (*chlortalidone*, *indapamide*) block the sodium–chloride cotransporter NCC in the distal convoluted tubule. The segment handles about 5 to 10 per cent of filtered sodium, or 3 to 5 per cent in other estimates. The effect is weaker.

**Potassium-sparing diuretics** act where sodium recovery is coupled to potassium loss. In the late distal tubule and collecting duct sodium enters through the epithelial sodium channel, ENaC. The entry leaves the lumen electrically negative, and this draws potassium out into the urine. *Amiloride* and *triamterene* block the channel directly. *Spironolactone*, *eplerenone* and *finerenone* block the receptor for aldosterone, the hormone that increases the number and activity of these channels. The diuresis is weak, and potassium is retained.

**Osmotic diuretics** (*mannitol*) have no protein target. Mannitol is filtered, is hardly reabsorbed, and holds water in the tubule by osmosis. It first draws water out of cells into the blood, so the circulating volume rises before it falls.

**Two proximal classes.** *Acetazolamide* inhibits carbonic anhydrase, so bicarbonate stays in the tubule with sodium. The effect is modest, since later segments recover much of the salt, and the loss of bicarbonate makes the blood more acid. *Dapagliflozin* and *empagliflozin* inhibit the glucose–sodium cotransporter SGLT2. They were developed for diabetes, and they increase the excretion of sodium and glucose.

## Why the side effects can be predicted

Blocking an upstream segment sends more sodium to the collecting duct. More enters through ENaC, and more potassium leaves in exchange. The loss of volume also raises aldosterone, which pushes the same way. Loop diuretics and thiazides therefore *lower* plasma potassium, and drugs acting on ENaC or its hormone *raise* it.

| Class | Main unwanted effects |
|---|---|
| Loop | low potassium and magnesium, volume depletion, hearing loss at high exposure |
| Thiazide | low potassium, low sodium, raised urate and glucose, raised calcium |
| Potassium-sparing | high potassium; breast enlargement with spironolactone |
| Carbonic anhydrase inhibitors | metabolic acidosis, tingling |
| SGLT2 inhibitors | genital fungal infection, volume depletion, rarely ketoacidosis |

Loop diuretics and thiazides differ on calcium. In the thick ascending limb, calcium and magnesium are drawn back between the cells by a positive voltage that NKCC2 helps to create. Loop diuretics remove that voltage, and calcium is lost in the urine. Thiazides lower urinary calcium. Both classes raise urate, and gout can follow.

## A worked case: following the sodium

Take a filtration rate of $125\unit{mL/min}$, which is $7.5\unit{L}$ per hour, and a plasma sodium of $140\unit{mmol/L}$. Values vary between people.

**Step 1: the filtered load.**

$$
7.5\unit{L/h} \times 140\unit{mmol/L} = 1050\unit{mmol/h}.
$$

**Step 2: a loop diuretic.** Suppose the drug blocks half of a segment that handles 25 per cent. The amount that escapes is $0.5\times0.25\times1050 = 131\unit{mmol}$ in one hour.

**Step 3: downstream recovery.** Suppose later segments recover 40 per cent of this. Then $0.6\times131 = 79\unit{mmol}$ of extra sodium reaches the urine in that hour.

**Step 4: the volume.** If the plasma concentration is to stay at $140\unit{mmol/L}$, the fluid outside the cells shrinks by $79/140 = 0.56\unit{L}$.

**Step 5: a thiazide, with the same assumptions.** For a segment that handles 5 per cent, $0.5\times0.05\times1050 = 26\unit{mmol}$ escapes, about $16\unit{mmol}$ is excreted, and the volume falls by $0.11\unit{L}$. That is one fifth of the loop effect, the ratio of 5 to 25.

**Checks.** With no drug, normal excretion on a diet of $150\unit{mmol}$ a day is about $6\unit{mmol}$ per hour, or 0.6 per cent of the load. The loop example adds 79 to this. If downstream recovery were complete, the extra excretion would be zero, whatever happened upstream.

The blocked half and the 40 per cent are invented. They show the bookkeeping, not the response of a person.

## Why the effect does not go on for ever

If the losses of step 4 continued every hour, a person would soon be in danger. In practice the response to continued use shrinks within days, a change called **braking**. Lost volume activates the sympathetic nerves and the renin–angiotensin–aldosterone system, and both increase sodium recovery. Over a longer time the cells of the distal tubule enlarge, because they are offered more sodium, and take more back.

A new balance follows: intake and output are equal again, at a smaller body volume. Suppose $300\unit{mmol}$ was lost before balance returned. The fluid outside the cells is then $300/140 = 2.1\unit{L}$ smaller, and it stays so as long as the drug and the diet stay the same. The steady state has a normal daily sodium output. What has changed is the volume.

## Misconceptions and limits

- **"Diuretics remove water, not salt."** Most act on salt first. Drugs that block the action of vasopressin, such as *tolvaptan*, do increase water loss with little sodium.
- **"More drug always gives more effect."** Loop diuretics have a threshold and a ceiling. Once NKCC2 is nearly fully blocked, a higher concentration adds little, though the effect may last longer.
- **"Oedema means that a diuretic will help."** The drug reduces body sodium. It does not remove the cause, and swelling from blocked lymph vessels or local inflammation has another mechanism.
- **"All potassium-sparing diuretics block aldosterone."** Amiloride and triamterene act on the channel, whether or not aldosterone is present.
- **Weak diuretic does not mean minor drug.** The effects of aldosterone antagonists and SGLT2 inhibitors in heart failure are not explained by urine volume alone.

## Place in the wiki

[Oedema](../../pathology/haemodynamic-disorders/oedema.md) gives the reason why sodium balance sets the volume outside the cells. *Nephron structure* describes the segments. *Renin-angiotensin system inhibitors* treats the hormone system that opposes diuretics, and *Drug interactions* covers combinations that disturb potassium.
