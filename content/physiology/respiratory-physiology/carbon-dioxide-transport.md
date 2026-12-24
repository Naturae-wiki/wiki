---
id: physiology/respiratory-physiology/carbon-dioxide-transport
title: "Carbon dioxide transport in blood"
summary: "How carbon dioxide is carried as dissolved gas, bicarbonate and carbamino compounds, and how oxygenation affects that carriage."
prerequisites: [physiology/respiratory-physiology/oxygen-transport-by-haemoglobin]
tags: [physiology, carbon-dioxide, bicarbonate, haldane-effect, chloride-shift, carbonic-anhydrase, red-blood-cell]
aliases: [trasporto dell'anidride carbonica nel sangue, effetto Haldane, scambio dei cloruri]
references:
  - title: "Cell physiology and molecular mechanism of anion transport by erythrocyte band 3/AE1"
    author: "M. L. Jennings"
    url: "https://doi.org/10.1152/ajpcell.00275.2021"
    license: "CC-BY-4.0"
    note: "Bicarbonate formed in the red cell, one-for-one exchange with chloride, half-time below 0.1 s, buffering by haemoglobin, reversal in the lung, early history."
  - title: "Venous Minus Arterial Carbon Dioxide Gradients in the Monitoring of Tissue Perfusion and Oxygenation: A Narrative Review"
    author: "A. Dubin, M. O. Pozo"
    url: "https://doi.org/10.3390/medicina59071262"
    license: "CC-BY-4.0"
    note: "Three forms of carriage and their shares, venous-arterial pressure difference 2-6 mmHg, Haldane effect, shape of the curve, Fick principle for carbon dioxide."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A resting adult makes about $200\unit{mL}$ of carbon dioxide a minute, and blood has to bring it to the lungs. At first sight this looks easier than carrying oxygen, because carbon dioxide dissolves about twenty times better in water. Yet simple solution is far from enough. Most of the gas travels in disguise, as **bicarbonate**, a salt dissolved in the plasma.

Making bicarbonate also makes acid. The clever part of the system is what happens to this acid: the haemoglobin that has just given up its oxygen soaks it up. Each gas helps the other on its way, and the red cell is where they meet.

## Three forms

- **Dissolved gas.** Its concentration is proportional to the pressure (Henry's law): about $0.03\unit{mmol/L}$ for each mmHg. At $40\unit{mmHg}$ this is $1.2\unit{mmol/L}$. It is a small share, but it is the form that diffuses through membranes and determines the pressure.
- **Bicarbonate**, $\mathrm{HCO_3^-}$. Plasma contains about $24\unit{mmol/L}$. Whole blood contains less, about $19\unit{mmol/L}$, because red cells hold less of it and are partly filled with protein.
- **Carbamino compounds.** Carbon dioxide binds directly to free amino groups of proteins, above all of haemoglobin: $\mathrm{R{-}NH_2 + CO_2 \rightleftharpoons R{-}NHCOO^- + H^+}$. It does *not* sit on the haem iron, where oxygen binds. The amount is about $1\unit{mmol/L}$.

Together arterial blood holds some $21\unit{mmol/L}$, or about $470\unit{mL}$ of gas per litre, more than twice its [oxygen content](oxygen-transport-by-haemoglobin.md). With these numbers about 6% is dissolved, 90% is bicarbonate and 5% carbamate. A review quotes 10, 80 and 10%. Such shares vary with what is counted and in which part of the blood.

## What happens in a tissue capillary

1. Carbon dioxide diffuses from the cells, where its pressure is higher, into plasma and red cells.
2. In water it reacts slowly. Red cells contain **carbonic anhydrase**, an enzyme that makes the reaction fast enough for the short stay in the capillary:

$$
\mathrm{CO_2 + H_2O \rightleftharpoons HCO_3^- + H^+}.
$$

3. The hydrogen ions are bound by haemoglobin. This removes a product, so the reaction continues to the right.
4. Bicarbonate accumulates in the cell and leaves through an exchanger in the membrane, *band 3* or *AE1*, which trades it one for one against chloride. This entry of chloride is the **chloride shift**. Half of the exchange is complete in less than $0.1\unit{s}$.
5. The hydrogen ions, together with carbon dioxide itself, favour the release of oxygen. This is the Bohr effect.

In the lung every step runs backwards. Oxygen binds, haemoglobin lets go of hydrogen ions, bicarbonate returns to the cell in exchange for chloride, carbon dioxide is formed and diffuses into the alveoli.

So although most bicarbonate travels in the *plasma*, nearly all of it is made and unmade in the *red cell*. Early experiments pointed to this: exposing whole blood to carbon dioxide raises the bicarbonate of its plasma far more than treating plasma alone.

![Left: a red blood cell in a tissue capillary. Carbon dioxide from the tissue enters the cell; carbonic anhydrase turns it, with water, into hydrogen ions and bicarbonate. The hydrogen ions bind to haemoglobin, which gives up oxygen; a little carbon dioxide binds to haemoglobin directly. Bicarbonate leaves through an exchanger while chloride enters. A small part stays dissolved. Right: bicarbonate plus dissolved gas against carbon dioxide pressure from 30 to 60 mmHg. The dashed curve for venous blood, 74 per cent saturated, lies above the solid one for arterial blood, 97 per cent saturated. Point a at 40 mmHg and point v at 43.7 mmHg are joined by a steep line; on the arterial curve the content of v is reached only at point x, 47.8 mmHg.](../../../figures/physiology/respiratory-physiology/carbon-dioxide-transport.svg)

*Curves joined through values of a published model (A. Bellelli, *Physiological Reports*, 2026) of blood with 150 g/L of haemoglobin; carbamate is left out.*

## The Haldane effect

At a given carbon dioxide pressure, **deoxygenated blood carries more carbon dioxide than oxygenated blood**. This is the **Haldane effect**. It has two causes.

- Haemoglobin without oxygen is a weaker acid. It binds more hydrogen ions, so more bicarbonate can form.
- Haemoglobin without oxygen also binds more carbon dioxide as carbamate.

It is the mirror image of the Bohr effect. If hydrogen ions drive oxygen off, then removing oxygen must draw hydrogen ions in: both describe the same coupling between two binding sites, seen from either side. Near normal pH, haemoglobin takes up roughly half a hydrogen ion for each oxygen molecule it releases, at constant pH.

In the living body it means that the curves for the two states of blood are not used separately. The blood starts on the lower curve, ends on the upper one and takes the steep line between them.

## The curve compared with that of oxygen

Plotted against pressure, the carbon dioxide content rises throughout. It bends, but in contrast to oxygen it reaches no plateau, because bicarbonate is not limited by a number of binding sites. Two consequences follow.

- Breathing twice as much hardly raises the oxygen content of normal arterial blood, but it lowers the carbon dioxide content clearly. Well-ventilated parts of the lung can therefore compensate for poorly ventilated ones as regards carbon dioxide, and much less as regards oxygen.
- Around the working point the curve is steep. Large amounts are moved with a small change in pressure.

## Worked example: the venous pressure

**What must be carried.** By the Fick principle the output equals blood flow times the difference in content. With $200\unit{mL/min}$ and a flow of $5\unit{L/min}$,

$$
C_v - C_a = \frac{200}{5} = 40\unit{mL/L} = \frac{40}{22.4} \approx 1.8\unit{mmol/L}.
$$

The same litre gave up $50\unit{mL}$ of oxygen, and $40/50 = 0.8$ is the respiratory quotient used for [alveolar gas](alveolar-gas-exchange.md).

**What pressure this needs.** In the model behind the figure, blood at $40\unit{mmHg}$ holds $20.0\unit{mmol/L}$ of bicarbonate and dissolved gas if fully oxygenated, and $23.9$ if fully deoxygenated. Arterial blood (97% saturated) comes to $20.1$, so venous blood must hold $21.9\unit{mmol/L}$.

- *On the arterial curve*, without a Haldane effect, this content needs $47.8\unit{mmHg}$, a rise of about $8$.
- *On the venous curve* (74% saturated) it needs $43.7\unit{mmHg}$, a rise of about $4$.

The Haldane effect halves the rise. About half of the load, $21.0 - 20.1 = 0.9$ of $1.8\unit{mmol/L}$, would be taken up with no change of pressure at all.

**Check.** Measured differences between mixed venous and arterial blood at rest are usually about 2 to $6\unit{mmHg}$, so the size is right. The usual textbook value for venous blood is a little higher, about $45$. The model is simplified, and here it leaves out carbamate.

**Why the buffer matters.** About $1.7\unit{mmol/L}$ of the load becomes bicarbonate, and as many hydrogen ions appear. If they stayed free in water, the pH would be $-\log_{10}(0.0017) \approx 2.8$. In fact the pH of venous blood is only about [0.03 lower](https://doi.org/10.1111/resp.12225) than that of arterial blood.

## The link with acidity

Dissolved gas and bicarbonate fix the pH of plasma through the Henderson–Hasselbalch equation:

$$
\mathrm{pH} = 6.1 + \log_{10}\frac{[\mathrm{HCO_3^-}]}{0.03\,P_{\mathrm{CO_2}}} = 6.1 + \log_{10}\frac{24}{1.2} = 7.40 .
$$

The logarithm contains a *ratio*. If breathing falls and the pressure doubles while bicarbonate stays the same, the pH drops by $\log_{10}2 = 0.30$; in blood the fall is smaller, because buffers form more bicarbonate. How lungs and kidneys together keep the ratio steady is the subject of *Acid–base balance*.

## Common misconceptions and limits

- **"Carbon dioxide is carried mostly on haemoglobin."** Direct binding is a small part. Haemoglobin matters mainly as a buffer.
- **"It competes with oxygen for the haem."** The sites are different. The influence passes through the shape of the protein.
- **"Bicarbonate in plasma is made in plasma."** Most of it was made in red cells.
- **"Venous blood is full of carbon dioxide, arterial blood nearly free of it."** Venous blood holds less than a tenth more. The large remainder is part of the body's buffer system.
- Giving oxygen to some people with severe chronic lung disease can raise their carbon dioxide pressure. The Haldane effect is one of [several contributions](https://doi.org/10.4081/monaldi.2022.2399), along with changes in blood flow within the lung and in breathing.
- Shares, curves and pressures shift with haemoglobin concentration, pH and temperature. In exercise the venous pressure rises much further than at rest.

## Place in the wiki

The page completes the pair begun with [oxygen transport](oxygen-transport-by-haemoglobin.md). *Ventilation–perfusion matching* uses the difference between the two curves. The pressure of carbon dioxide is also the main signal that sets the depth and rate of breathing, as *Control of breathing* explains.
