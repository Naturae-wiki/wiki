---
id: pathology/haemodynamic-disorders/oedema
title: "Oedema"
summary: "Accumulation of fluid in the interstitium or body cavities when the balance of hydrostatic and oncotic pressures, vascular permeability or lymphatic drainage is disturbed."
prerequisites: [physiology/cell-physiology/membrane-transport]
tags: [pathology, oedema, starling-forces, oncotic-pressure, lymphatic-drainage, transudate, exudate]
aliases: [edema, idropisia]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pathophysiology, Evaluation, and Management of Edema in Childhood Nephrotic Syndrome"
    author: "D. Ellis"
    url: "https://doi.org/10.3389/fped.2015.00111"
    license: "CC-BY-4.0"
    note: "Starling equation, share of albumin in oncotic pressure, 15 mmHg margin and its three causes, underfill and overfill, limits of the low-albumin explanation, transudate."
  - title: "Clinical Perspectives and Management of Edema in Chronic Venous Disease—What about Ruscus?"
    author: "I. Bihari, J.-J. Guex, A. Jawien, G. Szolnoky"
    url: "https://doi.org/10.3390/medicines9080041"
    license: "CC-BY-4.0"
    note: "Classic and revised Starling principle and objections to it, interstitial pressure, pitting, venous and lymphatic oedema, local and general causes, drugs that cause swelling."
  - title: "Current Mechanistic Understandings of Lymphedema and Lipedema: Tales of Fluid, Fat, and Fibrosis"
    author: "B. H. Duhon, T. T. Phan, S. L. Taylor, R. L. Crescenzi, J. M. Rutkowski"
    url: "https://doi.org/10.3390/ijms23126621"
    license: "CC-BY-4.0"
    note: "Primary and secondary lymphoedema, protein build-up, inflammation, fibrosis and fat, loss of pitting in late stages, distinction from lipoedema."
  - title: "Renal Lymphatics: Anatomy, Physiology, and Clinical Implications"
    author: "P. S. Russell, J. Hong, J. A. Windsor, M. Itkin, A. R. J. Phillips"
    url: "https://doi.org/10.3389/fphys.2019.00251"
    license: "CC-BY-4.0"
    note: "Raised venous pressure both increases filtration and opposes the emptying of lymph into the neck veins; oedema inside the rigid capsule of the kidney."
  - title: "Magnetic Resonance Imaging of Ischemia Viability Thresholds and the Neurovascular Unit"
    author: "P. A. Barber"
    url: "https://doi.org/10.3390/s130606981"
    license: "CC-BY-3.0"
    note: "Cytotoxic and vasogenic oedema of the brain after loss of blood flow."
---
Small blood vessels leak, and they are meant to. Water and small molecules seep out through the capillary wall, bathe the cells, and are carried away again, mostly by the lymph vessels. Think of a bath with the tap slightly open and the plug out: the level stays put as long as the drain keeps up. **Oedema** is the bath filling. It is an excess of fluid in the **interstitium**, the space between the cells, and it appears when more fluid leaves the vessels than the lymph vessels remove.

It is a sign, not a disease. The useful question is always the same: is the tap too far open, or is the drain blocked?

Fluid may also collect in body cavities. It is then called a *pleural effusion* around the lung, a *pericardial effusion* around the heart, and *ascites* in the abdomen. Severe swelling of the whole body is **anasarca**.

## The forces across the capillary wall

The wall lets water and salts through easily and holds back most of the protein. Two kinds of pressure therefore act.

- **Hydrostatic pressure** pushes. The pressure in the capillary, $P_c$, drives fluid out; that in the tissue, $P_i$, opposes it.
- **Oncotic pressure** pulls. It is the [osmotic pressure](../../thermodynamics/open-and-chemical-systems/osmotic-pressure.md) due to proteins. That of the plasma, $\pi_c$, holds water in the vessel; that of the interstitial fluid, $\pi_i$, draws it out.

The volume of fluid filtered per unit time is

$$
J_v = L_pS\,\bigl[(P_c - P_i) - \sigma(\pi_c - \pi_i)\bigr].
$$

This is the **Starling equation**. $L_p$ is the hydraulic conductivity of the wall, $S$ its area. The **reflection coefficient** $\sigma$ says how well the wall stops protein: 1 if completely, 0 if not at all. *Dimensions:* the bracket is a pressure, so if $J_v$ is in $\mathrm{mL/min}$ the product $L_pS$ is in $\mathrm{mL/(min\,mmHg)}$.

Let $J_L$ be the flow of lymph. The interstitial volume $V_i$ changes at the rate

$$
\frac{\dd V_i}{\dd t} = J_v - J_L .
$$

In health $J_v = J_L$ and the volume is steady. Oedema needs $J_v > J_L$ for some time. All its causes must act through one of the letters above.

## Four ways to swell, and one to keep swelling

**1. Raised capillary pressure ($P_c$).** The capillary lies just upstream of the veins, so a pressure that builds up in the veins is passed back to it. In one leg the cause may be a deep vein blocked by a clot ([thrombosis](thrombosis.md)) or valves that no longer close. When the left ventricle fails, pressure rises in the vessels of the lung, and fluid enters the lung. When venous pressure is raised in the whole body, as in heart failure, both legs swell.

**2. Low plasma protein ($\pi_c$).** Albumin provides about 24 of the 26 mmHg of normal plasma oncotic pressure. It falls if protein is lost in the urine, as in the nephrotic syndrome, or if a diseased liver makes too little.

**3. A leaky wall ($\sigma$, $\pi_i$, $L_p$).** In inflammation, allergy and burns, gaps open between endothelial cells. Protein escapes, so the pull that held water inside is lost and part of it now works outside.

**4. Blocked drainage ($J_L$).** Lymph vessels may be malformed from birth, or be damaged by surgery, radiotherapy or infection. This is **lymphoedema**. Protein that only lymph can remove stays behind. In time it brings inflammation, scar tissue and fat, and the limb becomes firm.

**5. Retention of sodium and water.** Generalised oedema cannot come from the blood alone. An average adult has about $3.5\unit{L}$ of plasma, and swelling of several litres would empty the vessels. The kidney must keep salt and water to refill them. In some patients this is a response to a circulation that is poorly filled (*underfill*). In others the kidney retains salt from the start, the vessels are overfull and $P_c$ rises (*overfill*).

![Left, a capillary with fluid leaving it into the tissue and a lymph vessel draining the tissue. Numbers mark raised pressure in the capillary, low plasma protein, a leaky wall and a blocked lymph vessel. Right, bars of net outward pressure in mmHg: rest 1.95; raised venous pressure 11.95, or 5.1 after the tissue has adapted; low albumin 16.2, or 8.4 after adaptation; leaky wall 16.0; blocked lymph 1.95, the same as at rest](../../../figures/pathology/haemodynamic-disorders/oedema.svg)

## Worked example: how much must albumin fall?

The values are round numbers for illustration, in mmHg. Real ones differ between organs and even along one capillary; for $\pi_i$ under human skin, for example, one review gives 12 to 15. At rest take $P_c = 19$, $P_i = -1$, $\pi_c = 25$, $\pi_i = 6$ and $\sigma = 0.95$:

$$
\bigl[19-(-1)\bigr] - 0.95\,(25-6) = 20 - 18.05 = 1.95 .
$$

A small difference between two large terms drives the normal seepage.

Each $10\unit{g/L}$ of albumin is worth about $6\unit{mmHg}$. Suppose it falls from $40$ to $15\unit{g/L}$. Then $\pi_c$ drops by $2.5\times6 = 15$, to $10$. If nothing else changed,

$$
20 - 0.95\,(10-6) = 16.2 ,
$$

eight times the resting value. But the tissue reacts. The extra water dilutes the interstitial protein, say to $\pi_i = 2$, and raises the tissue pressure, say to $P_i = +3$:

$$
(19-3) - 0.95\,(10-2) = 16 - 7.6 = 8.4 .
$$

That is $4.3$ times rest. If lymph flow can rise as much, nothing is visible. If it cannot, the limb swells. The figure repeats the sum for a venous pressure raised by $10\unit{mmHg}$ (with $P_i$ and $\pi_i$ both $+3$ after adaptation) and for a leaky wall ($\sigma = 0.4$, $\pi_i = 15$).

These three reactions, dilution of protein, higher tissue pressure and faster lymph flow, are the **safety margin**. Observations suggest that the net pressure must change by some $15\unit{mmHg}$ before oedema can be detected. In our numbers this corresponds to a fall of albumin by $15/(0.95\times6) = 2.6\unit{g/dL}$, or $26\unit{g/L}$. That leaves about $14\unit{g/L}$, roughly in line with the experience that low albumin *alone* causes oedema only when it is very low, below about $20\unit{g/L}$. Many people born with almost no albumin have little or no swelling.

*Limiting cases.* With $\sigma = 0$ plasma protein is useless and the full hydrostatic difference drives fluid out. With $J_L = 0$ the tissue swells even at the normal filtration rate, slowly but without a natural end until $P_i$ has risen enough to stop it.

## Why the ankles?

A standing person is a column of fluid. At the ankle, a height $h = 1.2\unit{m}$ below the heart, the weight of the blood adds ([pressure in a fluid](../../fluid-dynamics/fluid-statics/pressure.md))

$$
\rho g h = 1060\unit{kg/m^3}\times9.81\unit{m/s^2}\times1.2\unit{m} = 1.25\times10^4\unit{Pa} \approx 94\unit{mmHg}.
$$

Walking muscles squeeze the veins and lower this load. Standing or sitting still does not. So oedema of venous or cardiac origin gathers in the lowest parts, grows during the day and lessens when the legs are raised. In a person lying in bed it moves to the lower back. Loose tissue such as the eyelids, where little pressure opposes the fluid, also swells easily.

## Reading the fluid

| | Transudate | Exudate |
|---|---|---|
| Vessel wall | intact | leaky |
| Driving change | pressure or low protein | inflammation |
| Protein | low | high |
| Cells | few | often many |

**Pitting.** Press a finger on the skin and a dent remains, because thin, protein-poor fluid is pushed aside and returns slowly. In long-standing lymphoedema, tissue hardened by scarring may no longer pit.

**Where matters more than how much.** A swollen ankle is a nuisance; a smaller volume in the wrong place can kill. In the **lung**, fluid thickens the path of oxygen and then fills the air spaces. In the **brain**, the skull leaves no room. There, too, two kinds are distinguished. In *vasogenic* oedema the blood–brain barrier leaks into the interstitium. In *cytotoxic* oedema the cells themselves swell because their sodium pumps lack energy. The latter breaks our definition: the water is inside the cells.

## Common mistakes and limits

- **"Oedema means too much water has been drunk."** Pure water spreads through all compartments. What holds litres outside the cells is sodium, about $140\unit{mmol}$, or $8\unit{g}$ of salt, for each litre.
- **"The venous end of the capillary takes it all back."** Older diagrams show filtration at one end and matching reabsorption at the other. In experiments on small vessels of frogs and rats, such reabsorption was only transient, so in the steady state lymph must return the filtrate. The *revised* principle places the protein barrier at the glycocalyx, a thin layer lining the endothelium, so that the relevant $\pi_i$ is the one just beneath it. Some observations in humans do not fit this version either, and the debate is open.
- **"One cause per patient."** Mechanisms combine. In heart failure, high venous pressure increases filtration and also resists the emptying of lymph into the veins of the neck, while the kidney retains salt.
- **"Swelling on one side and on both sides are the same thing."** One-sided swelling suggests a local cause, swelling on both sides or all over a general one: heart, liver or kidney. This is a rule of thumb with exceptions.
- **Drugs can do it.** Some calcium channel blockers widen arterioles and raise $P_c$; non-steroidal anti-inflammatory drugs make the kidney retain sodium.
- **Not every large limb is oedema.** In *lipoedema* the main change is in fat, and the feet are typically spared.
- **The equation is a snapshot.** Its terms cannot be measured together in a patient. It orders the causes; it does not predict the size of an ankle.

## Place in the wiki

The page stands on [membrane transport](../../physiology/cell-physiology/membrane-transport.md), which explains why cells, unlike capillaries, separate salts from water. *Body fluid compartments* gives the volumes, *Capillary exchange and Starling forces* the normal traffic, and *Acute inflammation* the leaky wall in detail. Its neighbours *Embolism*, *Infarction* and *Shock* treat other failures of the circulation.
