---
id: pathology/neoplasia/neoplasia-and-tumour-nomenclature
title: "Neoplasia and tumour nomenclature"
summary: "What makes a neoplasm an autonomous clonal growth, and how tumours are named by tissue of origin and behaviour, as in adenoma, carcinoma, sarcoma and lymphoma."
prerequisites: [pathology/cell-injury/cellular-adaptations-to-stress, anatomy/tissues/tissue-types]
tags: [pathology, neoplasia, tumour, carcinoma, sarcoma, clonality]
aliases: [neoplasia e nomenclatura dei tumori, neoplasie, classificazione dei tumori]
references:
  - title: "Neoplasm"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Neoplasm"
    license: "CC-BY-SA-4.0"
    note: "Definition, persistence after the trigger is removed, clonality, neoplasms that form no mass, lesions called tumours that are not neoplasms, meaning of the Latin tumor."
  - title: "Cancer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cancer"
    license: "CC-BY-SA-4.0"
    note: "Classification by cell of origin, suffixes -oma, -carcinoma, -sarcoma and -blastoma, exceptions melanoma and seminoma, names from the look of the cells."
  - title: "Vitamins and Uterine Fibroids: Current Data on Pathophysiology and Possible Clinical Relevance"
    author: "M. Ciebiera, M. Ali, M. Zgliczyńska, M. Skrzypczak, A. Al-Hendy"
    url: "https://doi.org/10.3390/ijms21155528"
    license: "CC-BY-4.0"
    note: "Uterine fibroids are benign, monoclonal tumours that arise from stem cells of the myometrium and respond to steroid hormones."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Every tissue has rules about when its cells may divide. The skin over a wound grows until the gap is closed, then stops. A **neoplasm** (from Greek, "new growth") is a population of cells that has changed so that it no longer obeys these rules, and that passes the change on to its descendants. It goes on growing when there is no longer a reason to. This page says what that definition includes and excludes, and then explains the system by which tumours are named. The system looks like a thicket of Greek, but most names answer two questions: which tissue does the growth resemble, and how does it behave?

## Definition

A neoplasm is an abnormal growth of tissue with three properties.

1. **It is autonomous.** Its growth is not coordinated with that of the surrounding tissue, and continues after the stimulus that may have started it is gone.
2. **It is clonal**, or began so: its cells descend from a single cell that acquired changes in its DNA giving it an advantage.
3. **The change is heritable from cell to cell.** Each division passes it on, and descendants can acquire further changes. A neoplasm is therefore a population that evolves.

Autonomy is a matter of degree. Many neoplasms still need a blood supply from the host, and some still respond to hormones, as uterine fibroids do to steroid hormones.

**Neoplasia** is the process. **Tumour** originally meant any swelling, and is one of the classical signs of inflammation; today it is used mostly as a synonym of neoplasm. **Cancer** means a *malignant* neoplasm. The three words are not interchangeable: benign tumours are not cancer, and most never become so, while a leukaemia is a cancer that forms no lump.

## What is not a neoplasm

- **Hyperplasia** is also an increase in cell number, but it is a response of many cells to a stimulus, and it stops when the stimulus stops (see [cellular adaptations](../cell-injury/cellular-adaptations-to-stress.md)).
- **Metaplasia** replaces one mature cell type by another and is reversible.
- **Dysplasia** is disordered growth and maturation, seen mostly in epithelia. It may precede cancer, but need not progress.
- A **cyst**, a **haematoma** or a **granuloma** can form a lump without any neoplastic cell.

## Testing for a clone

How can one tell that millions of cells had one ancestor? One method uses a natural marker. In the early female embryo every cell with two X chromosomes shuts one of them down, the maternal or the paternal, at random, and its descendants keep the same choice. Normal female tissue is therefore a mosaic of two kinds of cell. A growth that arose from one cell must be all of one kind.

![Three panels of cells drawn as circles, filled if the maternal X chromosome is active and open with a central dot if the paternal one is. Normal tissue is a mosaic, with 11 filled and 14 open cells. Hyperplasia has more cells, 43 filled and 29 open, and is still a mosaic. In the neoplasm, within a mosaic of normal cells, all 25 cells with a red outline are filled, because they descend from one cell. Simplified: in real tissue, cells of one kind lie together in patches.](../../../figures/pathology/neoplasia/clonal-and-polyclonal-growth.svg)

**Worked example.** Suppose that a growth in fact began from $n$ independent cells, each with a probability of $\tfrac12$ of having the maternal X active. The probability that all $n$ happen to be of the same type, so that the growth falsely looks clonal, is

$$
P(n) = \left(\tfrac12\right)^n + \left(\tfrac12\right)^n = 2^{\,1-n} .
$$

For $n = 1$ this gives 1, as it must: one founder always yields one type. For $n = 5$ it is 0.063, for $n = 10$ it is 0.0020. A uniform pattern is thus strong evidence of one founder, or very few. There is a trap, however: a patch of normal tissue may also be uniform, because neighbouring cells tend to share an ancestor. In the human colon, breast and thyroid such patches are large, so the test alone can mislead. In lymphoid growths the marker is the rearranged receptor gene, which differs in each lymphocyte.

**How many divisions?** If every daughter survived and divided, one cell would give $2^{30} \approx 1.1 \times 10^9$ cells after 30 doublings. With cells of 10 µm on a side, each occupying $10^{-9}\unit{cm^3}$, that is about $1\unit{cm^3}$. Ten more doublings would give about a litre. Most of the doublings of a tumour lie behind it before it can be felt. Real tumours take more divisions than this, because many of their cells die or stop dividing.

## Behaviour: benign, malignant, and in between

A **benign** neoplasm stays where it arose. It may press on its surroundings, but does not invade them or spread to distant sites. A **malignant** neoplasm invades neighbouring tissue and can form distant colonies, **metastases**. Between them lie the **in situ** neoplasms, whose cells look malignant but have not crossed the basement membrane, and those of **uncertain behaviour**. These differences are treated in *benign and malignant tumours*.

## The naming rules

The root names the tissue that the tumour resembles, as one of the [basic tissue types](../../anatomy/tissues/tissue-types.md) or a part of it. The suffix says how it behaves.

- **Benign:** root + **-oma**.
- **Malignant, epithelial:** **carcinoma**. If it forms glands it is an **adenocarcinoma**; if it resembles stratified squamous epithelium, a squamous cell carcinoma.
- **Malignant, connective tissue or muscle:** **sarcoma**, with a root for the type.

| Resembles | Benign | Malignant |
|---|---|---|
| glandular epithelium | adenoma | adenocarcinoma |
| squamous epithelium | squamous papilloma | squamous cell carcinoma |
| fat | lipoma | liposarcoma |
| smooth muscle | leiomyoma (fibroid) | leiomyosarcoma |
| cartilage | chondroma | chondrosarcoma |
| bone | osteoma | osteosarcoma |
| blood vessels | haemangioma | angiosarcoma |
| lymphoid cells | none in common use | lymphoma; leukaemia if mainly in blood and marrow |
| melanocytes | melanocytic naevus | melanoma |

Two words of another kind are often added. **Polyp** describes a shape, a growth that projects from a mucous surface, whatever its nature. **Teratoma** is a tumour of germ cells that contains tissues of several kinds, such as skin and cartilage.

**Building a name.** A malignant tumour of the pancreas that forms glands is an adenocarcinoma of the pancreas. If it spreads to the liver, the growth there is metastatic pancreatic adenocarcinoma, not liver cancer: a tumour is named after the tissue it came from, wherever it is found. The place matters less than the type. One organ can give rise to many tumours: the uterus to leiomyoma of its muscle, sarcoma of the same muscle, and carcinoma of its lining.

## Names that break the rules

- **Melanoma**, **lymphoma**, **seminoma** and **mesothelioma** sound benign and are malignant.
- **Hepatocellular carcinoma** follows the rule, but its older name **hepatoma** does not.
- **-blastoma** marks tumours whose cells resemble those of an embryonic tissue, many of them in children, as in hepatoblastoma. Most are malignant.
- **Leukaemia** ("white blood") carries no root of tissue or suffix of behaviour.
- **Granuloma** and **haematoma** are not neoplasms at all.
- Some names record a person or an appearance: Hodgkin lymphoma, small cell carcinoma, giant cell tumour.

## Misconceptions and limits

**"The name says which cell it started from."** It says which mature tissue the tumour *resembles*. Usually the two agree, but a sarcoma of muscle type can arise where there is no muscle. When the cells resemble nothing, the tumour is called **undifferentiated** or **anaplastic**, and the type may have to be sought in its proteins and genes.

**"Benign means harmless."** A benign tumour in the skull can press on the brain, and one of an endocrine gland can release too much hormone.

**"Clonal means identical."** The descendants of one cell go on mutating, so an advanced tumour contains many different subclones.

**Names change.** Modern classifications increasingly add a genetic change to the name, because tumours that look alike may behave differently. The tissue name remains the first coordinate, not the whole description.

## Place in the wiki

This page supplies the vocabulary of the section. *Benign and malignant tumours* compares the two behaviours, *hallmarks of cancer* lists the abilities that cells acquire, *multistep carcinogenesis* explains how, and *tumour grading and staging* describes how far a tumour has gone.
