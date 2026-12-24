---
id: immunology/innate-immunity/innate-immune-system
title: "The innate immune system"
summary: "The fast, germline-encoded first line of defence that recognises broad classes of microbes and alerts the adaptive immune system."
prerequisites: [microbiology/host-pathogen-interactions/colonisation-infection-and-disease]
tags: [immunology, innate-immunity, inflammation, host-defence]
aliases: [immunità innata, sistema immunitario innato, immunità naturale]
references:
  - title: "An introduction to immunology and immunopathology"
    author: "J. S. Marshall, R. Warrington, W. Watson, H. L. Kim"
    url: "https://doi.org/10.1186/s13223-018-0278-1"
    license: "CC-BY-4.0"
    note: "Sections on innate and adaptive immunity: barriers table, PRRs and PAMPs, cells, cytokines (TNF, IL-1, IL-6), complement, response within minutes to hours, no memory."
  - title: "Innate immune system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Innate_immune_system"
    license: "CC-BY-SA-4.0"
    note: "Functions, defences by body site, inflammation and its mediators, presence in plants and invertebrates, ways microbes evade innate defences."
  - title: "Fundamentals and Methods for T- and B-Cell Epitope Prediction"
    author: "J. L. Sanchez-Trincado, M. Gomez-Perosanz, P. A. Reche"
    url: "https://doi.org/10.1155/2017/2680160"
    license: "CC-BY-4.0"
    note: "Introduction: lymphocyte receptors made by genetic recombination; antigen alone is not enough, second signals come from innate activation."
  - title: "Is Innate Memory a Double-Edge Sword in Alzheimer's Disease? A Reappraisal of New Concepts and Old Data"
    author: "F. Salani, V. Sterbini, E. Sacchinelli, M. Garramone, P. Bossù"
    url: "https://doi.org/10.3389/fimmu.2019.01768"
    license: "CC-BY-4.0"
    note: "Introduction: innate memory (trained immunity) as lasting, non-specific change through epigenetic and metabolic reprogramming."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A bacterium that slips through a cut finds warmth, water and food, and can start dividing at once. The body cannot wait for a tailor-made answer. The **innate immune system** is the set of defences that are ready beforehand: surfaces that keep microbes out, cells that eat them, proteins in the blood that tag and puncture them, and alarm signals that call for help. The picture to keep in mind is a building with walls, a smoke detector on every floor and a fire crew that never sleeps. It does not know which fire will break out, but it knows what smoke looks like. This page describes how that system recognises trouble, what it does in the first hours, and how it hands over to the slower, more specific *adaptive* immune system.

## What makes a defence innate

[Colonisation, infection and disease](../../microbiology/host-pathogen-interactions/colonisation-infection-and-disease.md) are separated by what the host allows a microbe to do. The defences that decide the outcome fall into two groups, distinguished by where their receptors come from.

An **innate** defence uses receptors that are **germline-encoded**: the genes are inherited ready to use, and every cell of a given type carries the same set. Evolution has chosen what they bind, namely structures that many microbes share and that the body does not normally make or keep in that place. Such structures are called **pathogen-associated molecular patterns** (PAMPs), and the receptors that detect them **pattern recognition receptors**. Two standard examples are lipopolysaccharide, from the outer membrane of Gram-negative bacteria, and double-stranded RNA, produced during many viral infections.

An **adaptive** defence uses receptors made anew in each lymphocyte by recombining gene segments. Each lymphocyte has its own receptor, millions of variants exist, and almost any molecule will fit one of them. The price is time, because the few cells that fit must first multiply.

| | Innate | Adaptive |
|---|---|---|
| Receptors | inherited, same on every cell of a type | recombined, different on each lymphocyte |
| What is recognised | patterns shared by many microbes, signs of damage | one particular molecular shape |
| Speed at first encounter | minutes to hours | days |
| Second encounter | broadly the same | faster and stronger: memory |
| Found in | animals, plants and other organisms | vertebrates |

## The parts of the system

- **Barriers.** Skin and mucous membranes, with their mucus, cilia, acid, enzymes and resident microbes, stop most microbes before any infection begins.
- **Phagocytes.** Neutrophils and macrophages engulf microbes and destroy them inside the cell. Macrophages already live in the tissues; neutrophils arrive from the blood.
- **Other cells.** Mast cells sit near vessels and at mucosal surfaces and release histamine and other signals. Natural killer cells destroy virus-infected cells. Eosinophils act against parasites too large to be engulfed. Dendritic cells carry samples of the microbe to lymphocytes.
- **Proteins in body fluids.** The complement system, a cascade of plasma proteins, coats microbes, attracts cells and can open holes in some bacterial membranes. Lysozyme cuts bacterial cell walls.
- **Signals.** Cytokines are small proteins by which cells instruct each other. Tumour necrosis factor (TNF), interleukin 1 (IL-1) and interleukin 6 (IL-6) drive the early response to bacteria; interferons put cells into an antiviral state.

## What happens after a breach, step by step

1. **Detection.** Bacteria enter through a cut. Macrophages and mast cells in the tissue meet them within minutes, and their pattern recognition receptors bind bacterial molecules. Complement proteins, already present in tissue fluid, begin to deposit on the bacterial surface.
2. **Alarm.** The resident cells release histamine, prostaglandins, cytokines and **chemokines**, the cytokines that attract cells.
3. **Inflammation.** Small vessels widen and become leaky. More blood arrives, and plasma carrying complement escapes into the tissue. This is what a person sees and feels as redness, heat, swelling and pain.
4. **Recruitment.** Neutrophils stick to the altered vessel wall, squeeze through it and follow the chemical gradient to the bacteria.
5. **Killing.** Neutrophils and macrophages engulf the bacteria, more easily where complement has coated them. Many neutrophils die in the process, and pus is largely their remains.
6. **Hand-over.** Dendritic cells that have taken up bacterial material travel to a lymph node and show fragments of it to T cells. The same innate activation supplies the *second signals* without which a lymphocyte that recognises its antigen is not switched on. Innate immunity therefore does more than buy time: it tells the adaptive system that a foreign molecule comes from something dangerous.

If the cause is removed, the response ends and the tissue is repaired. If it is not, the adaptive response takes over the main burden after some days, using antibodies and T cells that in turn direct phagocytes and complement.

## Worked example: a race against doubling

A small model shows why speed matters. Let $N$ be the number of microbes in a tissue, $g$ their growth rate and $k$ the rate at which defences kill them, both per hour. If each microbe divides and is killed independently of the others,

$$
\frac{\dd N}{\dd t} = (g - k)\,N
\quad\Longrightarrow\quad
N(t) = N_0\, e^{(g-k)t}.
$$

Take $N_0 = 100$ microbes that double every 4 hours, so $g = \ln 2/4 = 0.173\unit{h^{-1}}$. The numbers are chosen for illustration, not measured.

- **No defence** ($k = 0$). Reaching $10^9$ needs $\log_2 10^7 = 23.3$ doublings, or 93 hours: just under 4 days, before an adaptive response has got going.
- **Innate killing slower than growth** ($k = 0.144\unit{h^{-1}}$). The net rate is $0.029\unit{h^{-1}}$, one doubling a day. After 7 days there are $100 \times 2^7 = 12\,800$ microbes, nearly a hundred thousand times fewer than $10^9$. If the adaptive response then raises $k$ to $0.30\unit{h^{-1}}$, the net rate becomes $-0.127\unit{h^{-1}}$ and the number falls to one in $\ln(12\,800)/0.127 \approx 75$ hours, about 3 days.
- **Innate killing faster than growth** ($k = 0.20\unit{h^{-1}}$). The net rate is $-0.027\unit{h^{-1}}$, and 100 microbes fall to one in about 7 days without any help.

![Number of microbes on a logarithmic scale against days after entry, for an illustrative microbe that doubles every 4 hours starting from 100. With no defence (dashed) it passes a billion in under 4 days. With innate killing that only slows growth (solid) it reaches 12,800 at day 7, then falls to one by day 10 when the adaptive response joins in the shaded period. With innate killing that beats growth (dotted) it declines from the start. Below, the order of the layers: barriers, always in place; innate response, minutes to hours; adaptive response, days, then memory.](../../../figures/immunology/innate-immunity/infection-race.svg)

**Checks.** With $k = g$ the number stays constant, which is the dividing line between control and escape. The product $(g-k)t$ has units $\mathrm{h^{-1}}\times\mathrm{h}$ and is a pure number, as an exponent must be. The model fails at both ends: real growth slows when nutrients run out, killing saturates when microbes outnumber phagocytes, and when only a few microbes remain chance decides whether the last one dies.

## Common misconceptions and limits

- **"Innate means crude."** Its receptors bind their targets with high specificity. What they distinguish are classes of microbe and signs of damage, not individual strains.
- **"Innate immunity is a stage that ends when adaptive immunity starts."** The two work together. Antibodies can block a microbe by themselves, but it is killed mostly by the phagocytes and complement they call in.
- **"It has no memory at all."** It has none of the antigen-specific memory of lymphocytes. Innate cells can, however, stay altered for some time after a stimulus, a non-specific effect studied under the name *trained immunity*.
- **"A stronger response is always better."** Enzymes and oxidants released by phagocytes also injure healthy tissue, and an excessive, body-wide response to infection can itself be life-threatening.
- **"Microbes are helpless against it."** Many successful pathogens have ways around it: capsules that hinder phagocytosis, biofilms, proteins that block interferon signals, or life inside the very macrophages meant to kill them, as in tuberculosis.

## Place in the wiki

This page opens the immunology area. *Barrier defences*, *Pattern recognition receptors*, *Phagocytosis*, *Cytokines*, *Interferons* and *The complement system* each take up one component, and *Cells of the immune system* introduces the cast. *Antigens and epitopes* begins the adaptive side. In pathology, *Acute inflammation* follows steps 2 to 5 in the tissue, and *Systemic effects of inflammation* describes what happens when the same signals reach the whole body.
