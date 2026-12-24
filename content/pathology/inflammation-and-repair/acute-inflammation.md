---
id: pathology/inflammation-and-repair/acute-inflammation
title: "Acute inflammation"
summary: "The rapid, short-lived response to infection or tissue injury in which vascular changes and recruited neutrophils bring plasma proteins and leukocytes to remove the cause."
prerequisites: [immunology/innate-immunity/innate-immune-system, pathology/cell-injury/cell-injury-and-death]
tags: [pathology, inflammation, neutrophils, vascular-permeability, exudate, oedema]
aliases: [infiammazione acuta, flogosi acuta, angioflogosi]
references:
  - title: "Inflammation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Inflammation"
    license: "CC-BY-SA-4.0"
    note: "Causes, cardinal signs, acute and chronic compared, vasodilation, permeability, steps of leukocyte extravasation, mediators, resolution, outcomes."
  - title: "Regulation and Dysregulation of Endothelial Permeability during Systemic Inflammation"
    author: "K. E. M. Hellenthal, L. Brabenec, N.-M. Wagner"
    url: "https://doi.org/10.3390/cells11121935"
    license: "CC-BY-4.0"
    note: "Endothelium keeps albumin in the blood; histamine and other mediators loosen VE-cadherin junctions; contraction of the cells; protein-rich leakage."
  - title: "Anti-Inflammatory Neutrophil Functions in the Resolution of Inflammation and Tissue Repair"
    author: "W. Loh, S. Vermeren"
    url: "https://doi.org/10.3390/cells11244076"
    license: "CC-BY-4.0"
    note: "Neutrophils adhere, cross and follow chemoattractants; signals from dying cells in sterile injury; bystander damage; apoptosis, efferocytosis and the switch of macrophages."
  - title: "Netrin-1: A Modulator of Macrophage Driven Acute and Chronic Inflammation"
    author: "L. Ziegon, M. Schlegel"
    url: "https://doi.org/10.3390/ijms23010275"
    license: "CC-BY-4.0"
    note: "Acute inflammation section: neutrophils first, then monocytes; resolution as an active phase; failure to resolve leads to chronic inflammation."
  - title: "Vascular Endothelial Cells: Heterogeneity and Targeting Approaches"
    author: "J. K. Hennigs, C. Matuszcak, M. Trepel, J. Körbelin"
    url: "https://doi.org/10.3390/cells10102712"
    license: "CC-BY-4.0"
    note: "Postcapillary venules as the main site where leukocytes leave the blood; role of arterioles in vascular resistance."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most of the body's defences travel in the blood, while most injuries happen outside it. **Acute inflammation** solves this problem of transport. When a tissue is infected or damaged, the small vessels nearby widen, their walls become leaky, and white blood cells climb out. For a few hours or days the tissue receives what is normally kept behind the vessel wall: antibodies, complement, clotting proteins and an army of neutrophils. The picture to keep in mind is a street where the fire brigade opens the hydrants and breaks down a few doors: the disorder is part of the rescue. This page follows the events in order and explains why each familiar sign appears.

## Definition and causes

Acute inflammation is the immediate reaction of living, vascularised tissue to injury. It begins within minutes to hours, usually lasts a few days, and has two components:

- a **vascular** one, in which vessels dilate and let fluid and proteins through;
- a **cellular** one, in which leukocytes, above all neutrophils, leave the blood and gather at the site.

Infection is only one of the causes. Burns, wounds, foreign bodies, immune reactions, and any [necrosis](../cell-injury/cell-injury-and-death.md), such as that of a heart attack, do the same. Inflammation without microbes is called **sterile**. In both cases it starts because resident cells recognise something out of place: patterns of microbes, as described under [the innate immune system](../../immunology/innate-immunity/innate-immune-system.md), or molecules spilled by dying cells that belong inside them.

## The five signs

| Sign | Latin name | Main reason |
|---|---|---|
| Redness | *rubor* | more blood in dilated vessels |
| Heat | *calor* | more warm blood reaching the skin |
| Swelling | *tumor* | fluid and proteins in the tissue |
| Pain | *dolor* | mediators such as bradykinin act on nerve endings |
| Loss of function | *functio laesa* | result of pain and swelling |

The first four were listed by Celsus in Roman times; the fifth was added later. They need not all be present, and in an internal organ redness and heat go unseen.

## What happens, step by step

1. **Alarm.** Resident macrophages and mast cells detect the injury. Mast cells release stored **histamine** at once; new mediators, such as prostaglandins and cytokines, follow.
2. **Vasodilation.** Arterioles relax, the capillaries they feed fill up, and blood flow rises.
3. **Leakage.** Mediators act on the endothelium of the small vessels, venules above all. Its cells are held together by junctions of the protein VE-cadherin. Histamine and other signals loosen the junctions and make the cells contract, so that gaps open. Water and proteins pass out.
4. **Slowing.** As fluid leaves, the remaining blood becomes thicker and flows more slowly. White cells drift to the edge of the stream: **margination**.
5. **Emigration.** Activated endothelium displays sticky molecules. Selectins make neutrophils **roll**; integrins then hold them in **firm adhesion**; finally the cells squeeze between endothelial cells and cross the basement membrane.
6. **Chemotaxis and clearance.** Neutrophils follow rising concentrations of attractants, such as the complement fragment C5a, bacterial peptides and the chemokine IL-8. They engulf microbes and debris. Monocytes come after them and become macrophages.

![Above, a narrow vessel at rest, with endothelial cells side by side. Below, the same vessel in acute inflammation: it is wider, gaps have opened between the cells of the lower wall, and plasma proteins, drawn as diamonds, leak into the tissue. Neutrophils are numbered along their path: 1 margination, 2 rolling, 3 firm adhesion, 4 crossing the wall, 5 chemotaxis towards bacteria. A resident macrophage in the tissue sends signals to the vessel wall. Not to scale.](../../../figures/pathology/inflammation-and-repair/inflamed-vessel.svg)

The leaked fluid is useful. It dilutes toxins, brings antibodies and complement, and carries fibrinogen, which clots into a mesh of fibrin. Lymph vessels drain the excess to the lymph nodes, along with material that can start an adaptive response.

## Worked example: why the tissue swells

**More flow.** If pressure and viscosity stay the same, the flow through a narrow tube is proportional to the fourth power of its radius $r$. An arteriole that widens by 20 % then carries

$$
\frac{Q}{Q_0} = \left(\frac{r}{r_0}\right)^4 = 1.20^4 = 2.07
$$

times as much blood. A small dilation is enough for visible redness.

**More filtration.** Fluid is pushed out of a small vessel by the hydrostatic pressure difference $\Delta P$ and held back by the oncotic pressure of plasma proteins. The volume flow is

$$
J = L\,\bigl[\Delta P - \sigma(\pi_p - \pi_i)\bigr] ,
$$

where $\pi_p$ and $\pi_i$ are the oncotic pressures of plasma and tissue fluid, $L$ measures how easily water crosses the wall, and $\sigma$ is the reflection coefficient: 1 if the wall stops all protein, 0 if protein passes as freely as water. The values below, in $\mathrm{mmHg}$, are round numbers chosen for illustration.

| | $\Delta P$ | $\sigma$ | $\pi_p$ | $\pi_i$ | net pressure outwards |
|---|---|---|---|---|---|
| Rest | 20 | 0.95 | 25 | 6 | $20 - 0.95 \times 19 = 1.95$ |
| Dilation only | 30 | 0.95 | 25 | 6 | $30 - 18.05 = 11.95$ |
| Dilation and leak | 30 | 0.40 | 25 | 15 | $30 - 0.40 \times 10 = 26$ |

With both changes the net pressure is $26/1.95 \approx 13$ times that at rest. If $L$ also triples because of the gaps, filtration rises about 40 times, more than lymph vessels are likely to drain. The surplus is the swelling.

**Checks.** With $\sigma = 0$ the proteins hold nothing back and the net pressure equals $\Delta P$, its upper limit. With an intact wall and unchanged pressure, filtration stays at its small resting value. The table also shows two kinds of fluid. Raised pressure alone drives out a **transudate**, poor in protein. A damaged barrier gives an **exudate**, rich in protein and often in cells. An exudate full of dead neutrophils, debris and microbes is **pus**.

## How it ends

Acute inflammation contains its own brakes. Mediators are short-lived, and neutrophils live only briefly. The rest is active: cells switch from making prostaglandins and leukotrienes to making lipids that stop recruitment, such as lipoxins and resolvins. Neutrophils die by *apoptosis* with their membrane intact, macrophages eat them, and this meal itself turns the macrophages from alarm to repair, with release of IL-10 and TGF-β.

Four outcomes are usually distinguished: complete **resolution**, if the damage is limited and the cells can regenerate; **scarring**; an **abscess**, a walled-off collection of pus; and passage to *chronic inflammation*, if the cause persists.

## Misconceptions and limits

**"Inflammation means infection."** A sprained ankle or a sunburn is inflamed without any microbe. The suffix *-itis* names inflammation, not its cause.

**"Inflammation is a malfunction."** Without it microbes spread and wounds do not heal. Yet the enzymes and oxidants of neutrophils do not distinguish friend from foe, so bystander damage to healthy tissue is part of the price.

**"Swelling is caused by the extra blood."** Extra blood accounts for the redness. Most of the swelling is fluid outside the vessels.

**"It ends when the neutrophils run out."** Resolution is a programme with its own signals, and it can fail.

**Limits of the calculation.** Pressures, $\sigma$ and $L$ vary along the vessel and between organs, and tissue pressure rises as fluid collects, which slows further filtration. The sequence of steps is also idealised: in reality they overlap.

## Place in the wiki

This page puts the innate response of the previous pages inside a tissue. *Leukocyte recruitment and phagocytosis* expands steps 4 to 6, *chemical mediators of inflammation* the signals, and *patterns and outcomes of acute inflammation* the ending. *Systemic effects of inflammation* explains fever and the changes in the blood, and *oedema* the balance of pressures in other settings.
