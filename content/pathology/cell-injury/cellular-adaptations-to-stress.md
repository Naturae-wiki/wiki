---
id: pathology/cell-injury/cellular-adaptations-to-stress
title: "Cellular adaptations to stress"
summary: "How cells respond to sustained stress by changing their size, number or type through hypertrophy, hyperplasia, atrophy and metaplasia, reaching a new steady state short of injury."
prerequisites: [physiology/homeostasis/homeostasis-and-feedback, anatomy/tissues/tissue-types]
tags: [pathology, cell-injury, hypertrophy, hyperplasia, atrophy, metaplasia]
aliases: [adattamenti cellulari, "ipertrofia, iperplasia, atrofia e metaplasia", risposte adattative cellulari]
references:
  - title: "Cellular adaptation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cellular_adaptation"
    license: "CC-BY-SA-4.0"
    note: "Definitions and physiological and pathological examples of atrophy, hypertrophy, hyperplasia and metaplasia; dysplasia is not a true adaptation."
  - title: "Ventricular hypertrophy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ventricular_hypertrophy"
    license: "CC-BY-SA-4.0"
    note: "Pressure and volume overload, concentric and eccentric growth with sarcomeres in parallel or in series, athlete's heart, wall thickness."
  - title: "Mechanisms of IGF-1-Mediated Regulation of Skeletal Muscle Hypertrophy and Atrophy"
    author: "T. Yoshida, P. Delafontaine"
    url: "https://doi.org/10.3390/cells9091970"
    license: "CC-BY-4.0"
    note: "Muscle mass as a balance of protein synthesis and degradation; IGF-1, Akt and mTOR; FoxO and ubiquitin ligases; myostatin."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A leg freed from a plaster cast after some weeks is visibly thinner than the other. The muscle is not dead and not ill: it has adjusted to having nothing to do, and with use it will grow again. Cells constantly match their structure to demand. When demand, supply or surroundings change and *stay* changed, they settle into a new form in which they can go on living. This is **cellular adaptation**. The picture to keep in mind is a workshop facing a lasting change in orders: it can enlarge its machines, take on more workers, shrink, or switch to another trade. This page defines the four corresponding adaptations, explains how a cell changes size, and shows where adaptation ends and injury begins.

## The four adaptations

| Adaptation | What changes | Example in health | Example in disease |
|---|---|---|---|
| **Hypertrophy** | cells become larger | skeletal muscle with training | heart muscle in long-standing high blood pressure |
| **Hyperplasia** | cells become more numerous | uterus in pregnancy (with hypertrophy) | endometrium under excess oestrogen |
| **Atrophy** | cells become smaller, and often fewer | thymus with age | muscle that is unused or has lost its nerve |
| **Metaplasia** | one mature cell type is replaced by another | cervix, where the lining changes after puberty | airway lining of people who smoke |

Adaptation is **physiological** when it answers a normal demand and **pathological** when the stimulus is abnormal. The cellular change can look alike in both; the cause and the consequences differ.

Which response is possible depends on the [tissue](../../anatomy/tissues/tissue-types.md). Cells that can divide, such as those of epithelia, liver and bone marrow, can respond with hyperplasia. Heart muscle cells and skeletal muscle fibres hardly divide in adults, so these tissues grow mainly by hypertrophy. Many organs use both.

![Top, blocks of cells drawn to scale. Normal: 8 cells of size 1.0. Hypertrophy: 8 cells of size 1.8, tissue 1.8 times normal. Hyperplasia: 15 cells of size 1.0, tissue 1.9 times normal. Atrophy: 8 cells of size 0.5, tissue 0.5 times normal. Bottom, metaplasia: under chronic smoke a ciliated columnar airway lining with mucus cells is replaced by a stratified squamous lining, tougher but without cilia or mucus; a dashed arrow shows that it may revert when the irritant stops.](../../../figures/pathology/cell-injury/cell-adaptations.svg)

## How a cell changes size

A cell's proteins are always being made and broken down. Let $m$ be the amount of protein in a cell, $s$ the rate of synthesis and $k$ the fraction degraded per unit time. Then

$$
\frac{\dd m}{\dd t} = s - k\,m .
$$

Setting the rate to zero gives the steady state $m^* = s/k$. The cell grows if synthesis rises or degradation falls, and shrinks in the opposite case. Hypertrophy and atrophy are thus two directions of one balance.

In skeletal muscle the main controls are known in outline:

1. **Growth signals.** Mechanical load and hormones such as insulin-like growth factor 1 (IGF-1) activate the kinase **Akt**, which switches on **mTOR**, and synthesis of protein increases.
2. **Breakdown signals.** Akt also keeps **FoxO** transcription factors out of the nucleus. When growth signals fall, FoxO enters it and switches on genes for *ubiquitin ligases*, enzymes that tag proteins for destruction in the proteasome.
3. **A brake.** **Myostatin**, released by muscle itself, restrains growth.

Atrophy is therefore an active programme and not just wear. Its common causes are disuse, loss of the nerve supply, reduced blood supply, lack of nutrients, loss of hormonal stimulation and pressure.

This resembles [homeostasis](../../physiology/homeostasis/homeostasis-and-feedback.md), with a difference. Homeostasis returns a variable to its usual range; adaptation *moves the structure* to a new steady state, often in order to keep a function constant.

## Hyperplasia and metaplasia

**Hyperplasia** requires cell division, driven by hormones or growth factors. *Compensatory* hyperplasia restores lost tissue: after part of the liver is removed, the remaining cells multiply. It remains under control, and stops when the stimulus stops. That is what separates it from a tumour. Some forms, such as certain hyperplasias of the endometrium, do nevertheless raise the risk of cancer.

**Metaplasia** is usually not the transformation of finished cells. Stem or progenitor cells in the tissue are redirected and produce a different kind of descendant, although the exact cell of origin is debated for several tissues. Two examples run in opposite directions:

- In the airways of people who smoke, ciliated columnar epithelium can give way to **stratified squamous** epithelium. This is tougher, but the cilia and mucus that clear the airway are lost.
- In the lower oesophagus exposed to reflux from the stomach, squamous epithelium can be replaced by **columnar** epithelium of intestinal type, as in *Barrett's oesophagus*.

The new tissue withstands the stress better and does the old job worse. If the stimulus persists, the changed epithelium can also be the ground on which *dysplasia*, disordered growth, and then cancer develop. This happens in a minority of people with metaplasia.

## Worked example 1: why a loaded heart thickens

Treat the left ventricle as a thin-walled sphere of inner radius $r$, wall thickness $h$ and inner pressure $P$. Cut it in half in thought. Pressure pushes the halves apart with force $\pi r^2 P$; the wall holds them together with stress $\sigma$ over the cut ring of area about $2\pi r h$. At equilibrium

$$
\pi r^2 P = 2\pi r h\,\sigma
\quad\Longrightarrow\quad
\sigma = \frac{P r}{2h}.
$$

With round numbers $r = 2.5\unit{cm}$, $h = 1.0\unit{cm}$ and $P = 120\unit{mmHg}$, $\sigma = 150\unit{mmHg}$, or 20 kPa. If the pressure rises to 180 mmHg, the stress becomes 225 mmHg. To bring it back to 150 the wall must thicken to

$$
h = \frac{P r}{2\sigma} = \frac{180 \times 2.5}{2\times150}\unit{cm} = 1.5\unit{cm}.
$$

Pressure up by half, thickness up by half. The new muscle units lie side by side, and the wall thickens without the chamber widening: **concentric** hypertrophy. When the heart must instead handle a larger volume, units are added end to end and the chamber widens: **eccentric** hypertrophy.

The adaptation has a price. A thick wall fills less easily, and in long-standing pressure overload the blood supply may not keep pace and fibrous tissue accumulates. In time the heart may fail. The heart of an endurance athlete also grows, but moderately, with its blood supply, and largely reversibly.

**Checks.** The formula has the units of pressure, since $r/h$ is a pure number. It assumes $h \ll r$, which a real ventricle does not satisfy, so the *trend* is reliable and the values are rough.

## Worked example 2: how fast a muscle shrinks

Suppose that disuse lowers synthesis by 20 % and raises $k$ by 25 %, from 0.020 to 0.025 per day (illustrative values). Relative to the old steady state,

$$
\frac{m^*_\text{new}}{m^*_\text{old}} = \frac{0.80}{1.25} = 0.64 .
$$

The fibre does not collapse; it approaches 64 % of its former protein. The approach is exponential, with half-time $\ln 2/0.025 \approx 28$ days. After 14 days

$$
m = 0.64 + 0.36\,e^{-0.025\times14} = 0.89
$$

of the starting value. Two modest changes, neither dramatic alone, remove a third of the cell. The model also gives recovery: restore $s$ and $k$, and $m$ returns to 1.

## Where adaptation ends

Adaptation has limits. If the stress is too great, too sudden or too long, or if the cell lacks oxygen or nutrients, it passes into **cell injury**, at first reversible and then not. The same organ can show both: a thickened heart that outgrows its blood supply contains cells that have adapted and cells that are dying.

Many adaptations reverse when the stimulus is removed, but not always and not always completely. Lost cells may not be replaced, and fibrous tissue tends to remain.

## Common misconceptions and limits

- **"Hypertrophy and hyperplasia are the same."** Both enlarge an organ. Only counting or measuring cells under the microscope tells them apart, and they often coexist.
- **"Adaptation is always good."** It preserves survival under stress, often at a cost in function.
- **"Atrophy means dead cells."** Shrunken cells are alive. Cells may, however, also be lost, by *apoptosis*.
- **"An organ that is small has atrophied."** One that never reached normal size is *hypoplastic*; atrophy is a decrease from a size once reached.
- **"Dysplasia is a fifth adaptation."** It is disordered growth and maturation, not an orderly response to demand.
- **"Metaplasia is cancer."** It is an orderly tissue of a normal type in an unusual place. The risk it carries depends on the site and on what caused it.

## Place in the wiki

This page opens the pathology of the cell. *Cell injury and cell death* continues beyond the limit of adaptation, and *Apoptosis* explains how cells are removed. *Tissue regeneration and repair* takes up compensatory growth, *Pathophysiology of heart failure* the overloaded ventricle, and *Multistep carcinogenesis* the path from persistent stress to neoplasia.
