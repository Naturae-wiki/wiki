---
id: pathology/inflammation-and-repair/granulomatous-inflammation
title: "Granulomatous inflammation"
summary: "A pattern of chronic inflammation in which activated macrophages form compact granulomas around agents that are hard to eliminate, as in tuberculosis and sarcoidosis."
prerequisites: [pathology/inflammation-and-repair/chronic-inflammation]
tags: [pathology, inflammation, granuloma, macrophages, tuberculosis, sarcoidosis]
aliases: [infiammazione granulomatosa, granuloma, flogosi granulomatosa]
references:
  - title: "Granuloma"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Granuloma"
    license: "CC-BY-SA-4.0"
    note: "Definition, epithelioid cells, necrotising and non-necrotising forms, causes, exceptions to the link between necrosis and infection."
  - title: "Metabolic Programming of Macrophages: Implications in the Pathogenesis of Granulomatous Disease"
    author: "J. L. Wilson, H. K. Mayr, T. Weichhart"
    url: "https://doi.org/10.3389/fimmu.2019.02265"
    license: "CC-BY-4.0"
    note: "Persistent stimulus, aggregation of macrophages, foam cells and caseum, necrosis mainly in infection, fibrous capsule."
  - title: "Targeting Molecular Inflammatory Pathways in Granuloma as Host-Directed Therapies for Tuberculosis"
    author: "R. Guler, M. Ozturk, S. Sabeel, B. Motaung, S. P. Parihar, F. Thienemann, F. Brombacher"
    url: "https://doi.org/10.3389/fimmu.2021.733853"
    license: "CC-BY-4.0"
    note: "Cells and layers of the tuberculous granuloma, interferon-gamma and TNF, latent infection, reactivation, cavities, mouse compared with human."
  - title: "Multinucleated Giant Cells: Current Insights in Phenotype, Biological Activities, and Mechanism of Formation"
    author: "K. Ahmadzadeh, M. Vanoppen, C. D. Rose, P. Matthys, C. H. Wouters"
    url: "https://doi.org/10.3389/fcell.2022.873226"
    license: "CC-BY-4.0"
    note: "Langhans and foreign body giant cells: size, number and position of nuclei, cytokines that favour fusion."
  - title: "Fibrotic Pulmonary Sarcoidosis-From Pathogenesis to Management"
    author: "E. Łyżwa, J. Wakuliński, M. Szturmowicz, W. Tomkowski, M. Sobiecka"
    url: "https://doi.org/10.3390/jcm14072381"
    license: "CC-BY-4.0"
    note: "Unknown cause, granulomas without caseation, organs affected, share with spontaneous resolution, fibrosis."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
When a guest cannot be thrown out, one can at least lock the room. Macrophages do something of this kind. If they meet a microbe or a particle that they can neither digest nor carry away, they gather round it, press against one another and close it in. The compact nodule that results is a **granuloma**. It is a sensible solution with costs: the locked room takes the place of working tissue, and the guest may stay alive inside for decades. This page explains how the nodule is built, why its centre sometimes dies, and what a pathologist can and cannot conclude from seeing one.

## Definition

**Granulomatous inflammation** is a form of [chronic inflammation](chronic-inflammation.md) dominated by granulomas. A granuloma is an organised, compact collection of macrophages that have usually changed their shape and are called **epithelioid cells**. Under the microscope these have elongated nuclei, abundant pink cytoplasm and indistinct borders, so that they look a little like epithelium.

Three other components are common but not required:

- **multinucleated giant cells**, formed by the fusion of macrophages;
- a cuff of **lymphocytes**, with fibroblasts and collagen around it in older lesions;
- **necrosis** in the centre.

A loose infiltrate with many macrophages is not a granuloma. Nor is **granulation tissue**, the new tissue rich in vessels that fills a wound, in spite of the similar name.

## How it is built

1. **Something persists.** Macrophages take up an agent and fail to destroy it. *Mycobacterium tuberculosis* survives within them; silica, talc or a surgical thread cannot be digested.
2. **T cells are alerted.** When the agent carries antigens, macrophages present them to helper T cells. These release **interferon-γ**.
3. **Macrophages are activated.** Interferon-γ makes them better killers, and they release **TNF** and chemokines that recruit more monocytes and hold the group together.
4. **Shape changes.** Densely packed macrophages become epithelioid cells, and some fuse.
5. **A border forms.** Lymphocytes, then fibroblasts and collagen, surround the nodule.

**Foreign body granulomas** around inert material can form with little help from T cells. **Immune granulomas**, such as those of tuberculosis, depend on them.

Two types of giant cell are described. **Langhans** giant cells usually have fewer than 20 nuclei, set in a horseshoe or ring near the edge. **Foreign body** giant cells can be much larger, up to about $1\unit{mm}$, with many nuclei scattered through the cell. In cultures different cytokines favour them: interferon-γ with others for the first, IL-4 and IL-13 for the second.

![Two granulomas in section, simplified. Left, with caseous centre: crumbly debris in the middle, then epithelioid macrophages with a Langhans giant cell, a cuff of lymphocytes drawn as dots, and a border of collagen and fibroblasts. Right, without necrosis: the same layers, with epithelioid macrophages filling the middle. Below left, a Langhans giant cell with nuclei in a horseshoe, and a foreign body giant cell with scattered nuclei around a dark splinter. Below right, a graph of oxygen pressure against distance from the centre in a nodule without vessels, with 40 mmHg at the surface: for a radius of 100 micrometres it is still 27 mmHg at the centre; for 200 micrometres it reaches zero and leaves a core without oxygen.](../../../figures/pathology/inflammation-and-repair/granuloma-types.svg)

## With and without necrosis

| | Necrotising, often **caseous** | Non-necrotising |
|---|---|---|
| Centre | crumbly dead material | living macrophages |
| Typical causes | tuberculosis, some fungal infections | sarcoidosis, Crohn's disease, beryllium, many foreign bodies |
| Exceptions | rheumatoid nodules and granulomatosis with polyangiitis are not infections | tuberculosis can lack necrosis |

Necrosis in the centre suggests infection, and has to be followed by a search for microbes. The exceptions in the last row show that it does not prove infection, and that its absence does not exclude it.

In tuberculosis the centre is made largely of dead macrophages that had filled with lipid. It dies for several reasons at once: toxic effects of the bacteria, damage by the immune response itself, and lack of oxygen. The last can be estimated.

## Worked example: when does the centre run out of oxygen?

Treat the granuloma as a sphere of radius $R$ without vessels inside. Oxygen enters from the surface, where its concentration is $C_0$, diffuses with coefficient $D$, and is consumed at a constant rate $Q$ per unit volume. In a steady state, the oxygen that crosses a sphere of radius $r$ must equal what is consumed within it:

$$
4\pi r^2 D\,\frac{\dd C}{\dd r} = \frac{4}{3}\pi r^3 Q
\quad\Longrightarrow\quad
\frac{\dd C}{\dd r} = \frac{Q r}{3D} .
$$

Integrating from $r$ to the surface gives

$$
C(r) = C_0 - \frac{Q}{6D}\,(R^2 - r^2) .
$$

The centre reaches zero when $R$ equals

$$
R_c = \sqrt{\frac{6 D C_0}{Q}} .
$$

Take $C_0 = 0.052\unit{mol/m^3}$, which corresponds to an oxygen pressure of about $40\unit{mmHg}$, $D = 2\times10^{-9}\unit{m^2/s}$ and $Q = 0.02\unit{mol/(m^3\,s)}$. Then

$$
R_c = \sqrt{\frac{6 \times 2\times10^{-9} \times 0.052}{0.02}}\unit{m} = 1.77\times10^{-4}\unit{m} \approx 0.18\unit{mm} .
$$

- With $R = 0.1\unit{mm}$ the fall from surface to centre is $13\unit{mmHg}$, and $27\unit{mmHg}$ remain.
- With $R = 0.2\unit{mm}$ the fall would have to be four times as great, $51\unit{mmHg}$. Only 40 are available, so a core without oxygen appears; its radius comes out at about $0.06\unit{mm}$.

**Checks.** If the cells consume nothing, $Q \to 0$ and $R_c$ grows without limit. If the pressure at the surface is halved, $R_c$ falls by a factor $\sqrt2$, not 2. **Limits.** The value of $Q$ is an assumption of plausible size, not a measurement in a granuloma. $R_c$ depends on its square root, so an error by a factor of 4 changes $R_c$ by a factor of 2. Real nodules may keep some vessels at the edge, and cells use less oxygen when it is scarce. The model shows that size alone can starve a compact nodule, but the lack of necrosis in sarcoidosis shows that size is not everything.

## Two diseases compared

**Tuberculosis.** In most infected people the granulomas hold the bacteria in check without symptoms, a state called latent infection. The balance can be lost years later, especially when immunity is weakened, for example by HIV infection. People treated with drugs that block TNF are also at risk of reactivation, which agrees with the part TNF plays in holding the granuloma together. When a caseous centre softens and opens into an airway, it leaves a cavity and releases bacteria that can infect others.

The wall also serves the enemy. In experimental infections, mycobacteria use the arrival of fresh macrophages to spread from cell to cell. A granuloma is best seen as a truce whose terms can change.

**Sarcoidosis.** Granulomas without caseation appear in several organs, most often in the lungs and the lymph nodes of the chest. The cause is unknown. In a recent review, spontaneous resolution is put at 60 to 80 % of people, while in the others the disease is chronic or progressive and can lead to fibrosis. Figures vary with the population and with how people came to be diagnosed. Because other diseases give the same picture, the diagnosis requires that they be looked for and excluded.

## Misconceptions and limits

**"Granuloma means tuberculosis."** The list of causes is long: other mycobacteria, including that of leprosy, fungi, the eggs of *Schistosoma*, foreign bodies, immune diseases and diseases of unknown cause.

**"Langhans giant cells identify tuberculosis."** They occur in granulomas of many causes. They also have nothing to do with **Langerhans** cells, the dendritic cells of the skin.

**"A granuloma is a small tumour."** The ending *-oma* means only a swelling here; the cells are inflammatory.

**"Animal models show the same lesion."** The mice most often used in tuberculosis research form looser granulomas, generally without a necrotic centre. Some special strains do develop necrosis, so the model has to be named with the result.

**"Calcified means sterile."** Old lesions often calcify, but calcification alone does not prove that every microbe is dead.

## Place in the wiki

This page treats the most distinctive form of [chronic inflammation](chronic-inflammation.md). *Patterns of necrosis* sets caseation beside the other forms, *leukocyte recruitment and phagocytosis* explains how macrophages arrive and why ingestion can fail, and *fibrosis* describes the scar that may remain. The general relation between a persisting microbe and its host is the subject of [colonisation, infection and disease](../../microbiology/host-pathogen-interactions/colonisation-infection-and-disease.md).
