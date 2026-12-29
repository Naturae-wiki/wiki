---
id: developmental-biology/patterning-and-differentiation/embryonic-induction
title: "Embryonic induction"
summary: "Signals from one group of cells that decide the fate of another, from the Spemann organiser to eye development."
prerequisites: [developmental-biology/early-development/gastrulation, developmental-biology/patterning-and-differentiation/cell-differentiation]
tags: [developmental-biology, induction, spemann-organiser, neural-induction, bmp-signalling, eye-development]
aliases: [induzione embrionale, organizzatore di Spemann, induzione neurale]
references:
  - title: "Distinct Steps of Neural Induction Revealed by Asterix, Obelix and TrkC, Genes Induced by Different Signals from the Organizer"
    author: "Sonia Pinho, Pamela R. Simonsson, Katherine E. Trevers, Matthew J. Stower, William T. Sherlock, Mohsin Khan, Andrea Streit, Guojun Sheng, Claudio D. Stern"
    url: "https://doi.org/10.1371/journal.pone.0019157"
    license: "CC-BY-4.0"
    note: "Meaning of the 1924 experiment, equivalents of the organiser in birds, mammals and fish, BMP inhibition not sufficient in chick, role of FGF, 5 h and 12 h."
  - title: "ADMP controls the size of Spemann's organizer through a network of self-regulating expansion-restriction signals"
    author: "Avi Leibovich, Hadas Kot-Leibovich, Danny Ben-Zvi, Abraham Fainsod"
    url: "https://doi.org/10.1186/s12915-018-0483-x"
    license: "CC-BY-4.0"
    note: "In Xenopus the organiser secretes BMP antagonists such as chordin, which binds BMP4; low BMP signalling dorsally; chordin shuttles BMP4."
  - title: "Spemann-Mangold organizer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spemann-Mangold_organizer"
    license: "CC-BY-SA-4.0"
    note: "Donor and host newts, pigmentation, which tissues came from graft and host, publication in 1924, Nobel Prize of 1935."
  - title: "Lhx2 Is Required for Patterning and Expansion of a Distinct Progenitor Cell Population Committed to Eye Development"
    author: "Anna-Carin Hägglund, Lina Dahl, Leif Carlsson"
    url: "https://doi.org/10.1371/journal.pone.0023387"
    license: "CC-BY-4.0"
    note: "Optic vesicle induces the lens placode; BMP in lens induction; FGF from the ectoderm specifies neural retina; Lhx2 mutant mice."
  - title: "The Gene Regulatory Network of Lens Induction Is Wired through Meis-Dependent Shadow Enhancers of Pax6"
    author: "Barbora Antosova, Jana Smolikova, Lucie Klimova, Jitka Lachova, Michaela Bendova, Iryna Kozmikova, Ondrej Machon, Zbynek Kozmik"
    url: "https://doi.org/10.1371/journal.pgen.1006441"
    license: "CC-BY-4.0"
    note: "Lens origin in pre-placodal ectoderm; removing Pax6, or both its enhancers, from the lens ectoderm of mice prevents lens formation."
  - title: "Synthetic enzyme-substrate tethering obviates the Tolloid-ECM interaction during Drosophila BMP gradient formation"
    author: "Jennifer Winstanley, Annick Sawala, Clair Baldock, Hilary L. Ashe"
    url: "https://doi.org/10.7554/eLife.05508"
    license: "CC-BY-4.0"
    note: "Tolloid enzymes cut the BMP inhibitors, Sog in flies and chordin in vertebrates, and release BMP."
  - title: "Fibroblast Growth Factor Receptor 2 (FGFR2) Is Required for Corneal Epithelial Cell Proliferation and Differentiation during Embryonic Development"
    author: "Jinglin Zhang, Dinesh Upadhya, Lin Lu, Lixing W. Reneker"
    url: "https://doi.org/10.1371/journal.pone.0117089"
    license: "CC-BY-4.0"
    note: "The corneal epithelium forms from the surface ectoderm after the lens vesicle has detached."
  - title: "Biology 2e, Organogenesis and Vertebrate Axis Formation"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66679/index.cnxml"
    license: "CC-BY-4.0"
    note: "Growth factor signals make part of the ectoderm epidermis; without them the ectoderm would become neural."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An embryo has no blueprint that tells each cell its place. Much of its organisation arises through conversations between neighbours: one group of cells releases a signal, and another group, on receiving it, takes a path it would not have taken alone. This is **embryonic induction**. The group that sends the signal is the **inducer**, the one that changes is the **responding tissue**. Because each new tissue can become an inducer in its turn, a few initial differences can grow into a whole body.

## What counts as induction

Induction is a signal from one group of cells that changes the *fate* of another group. Three experimental results are needed to show it. Take an inducer $I$ and a tissue $R$ that normally becomes structure $S$:

1. $R$ next to $I$ forms $S$.
2. $R$ without $I$ does not form $S$, so $I$ is *necessary*.
3. $I$ moved next to a tissue that would not have formed $S$ makes it do so, so $I$ is *sufficient* there.

The third test often fails in an instructive way: only some tissues respond, and only for a limited time. The ability to respond is called **competence**. It depends on what the cell already contains: receptors, the proteins that relay the signal inside the cell, and accessible target genes. Induction therefore needs two partners. The inducer supplies a signal, and the competent tissue supplies most of the meaning.

Biologists also distinguish an **instructive** signal, which selects among several fates, from a **permissive** one, which only allows a tissue to carry out what it is already specified to do. The tests of [specification and determination](cell-differentiation.md) tell how far a tissue has gone before and after the signal.

## The experiment of Spemann and Mangold

During [gastrulation](../early-development/gastrulation.md) in amphibians, cells roll inwards at the blastopore. Its upper edge, the **dorsal lip**, is where future dorsal mesoderm enters. In work published in 1924, Hilde Mangold and Hans Spemann cut out this lip from one newt gastrula and placed it on the ventral side of another, where the host would have made belly epidermis.

The donor and the host belonged to species with different pigmentation, so that each cell's origin could be recognised later. The host developed a second body axis, with a notochord and a neural plate. The key result was *who made what*:

- the second notochord came almost entirely from the graft;
- the second neural plate came almost entirely from the **host**, from cells that would have become epidermis;
- other mesodermal tissue came from both.

If the graft had only developed according to its own fate, it would have made a piece of notochord and nothing more. Instead it recruited its neighbours into an ordered whole. Spemann called the region the **organiser**. He received the Nobel Prize in 1935; Mangold had died before then.

Regions with equivalent properties exist in other vertebrates: *Hensen's node* at the tip of the primitive streak in birds and mammals, and the *embryonic shield* in teleost fishes.

## What the organiser says

For decades the search was for a substance that says "become neural". In the frog *Xenopus* the answer turned out to be close to the opposite. Ectodermal cells make **bone morphogenetic proteins** (BMPs), signals that direct them towards epidermis. The organiser secretes proteins such as **chordin** and **noggin**, which bind BMPs outside the cells and keep them from their receptors. Where BMP is blocked, the ectoderm becomes neural. If BMP signalling is lost, too much ectoderm becomes neural.

## A model of the antagonist

Let $B$ be the total BMP concentration, $A$ the total antagonist and $b$ the free BMP that can still signal. Each complex contains one molecule of each, so its concentration is $B-b$, and the free antagonist is $A-(B-b)$. With dissociation constant $K$, equilibrium requires

$$
b\,\left[A-(B-b)\right] = K\,(B-b)
\quad\Rightarrow\quad
A = (B-b)\left(1+\frac{K}{b}\right).
$$

Suppose that a cell becomes neural when $b$ is below a threshold $b_\text{t}$. The second form gives directly the amount of antagonist needed. If the antagonist falls with the angle $\theta$ from the organiser as $A = A_0 e^{-\theta/\lambda}$, the edge of the neural plate lies at

$$
\theta_\text{edge} = \lambda \ln\frac{A_0}{A_\text{t}},
\qquad A_\text{t} = (B-b_\text{t})\left(1+\frac{K}{b_\text{t}}\right).
$$

**Worked example.** Take $B = 1$, $K = 0.1$, $b_\text{t} = 0.3$ and $A_0 = 4$, all in $\mathrm{nmol/L}$, with $\lambda = 25^\circ$. These are illustrative values, not measurements. Then

$$
A_\text{t} = 0.7\left(1+\frac{0.1}{0.3}\right) = 0.933\unit{nmol/L},
\qquad
\theta_\text{edge} = 25^\circ\,\ln\frac{4}{0.933} = 36^\circ .
$$

![Above: sections of a gastrula with one organiser on the dorsal side, and with a second one grafted on the ventral side; thick arcs mark the neural plate, 36 degrees to each side of an organiser, and thin arcs the epidermis. Below: free BMP against position. With one organiser it falls below the threshold of 0.3 only around the dorsal side; with two, dashed curve, it falls below it on both sides.](../../../figures/developmental-biology/patterning-and-differentiation/organiser-graft-free-bmp.svg)

**Check.** Without an organiser ($A = 0$), $b = B = 1$ everywhere and all the ectoderm is epidermis. Without BMP ($B = 0$), $b = 0$ and all of it is neural, in line with the experiments. A second organiser on the opposite side creates a second region of low BMP, hence a second neural plate made of host cells. Doubling $A_0$ moves the edge only from $36^\circ$ to $54^\circ$, because the dependence is logarithmic.

## Blocking BMP is not the whole story

In the chick, tissue far from the neural plate does not become neural when it is given BMP antagonists alone. It must first be exposed to a grafted node for about 5 hours. Only after that can antagonists maintain the early response, and a node removed before about 12 hours leaves no lasting neural plate. Fibroblast growth factors (FGFs) account for part of the early signal, and other components were still unidentified in that study. FGF signalling also contributes in *Xenopus*. How much weight BMP inhibition and FGF each have in different vertebrates is debated. Neural induction is best seen as a sequence of signals that begins before the final decision.

## The eye: tissues that induce each other

The vertebrate eye shows how inductions follow one another. The steps below are known mainly from amphibians, chick and mouse:

1. The wall of the forebrain bulges outwards on each side as an **optic vesicle**, until it touches the surface ectoderm.
2. The ectoderm in contact with the vesicle thickens into the **lens placode**. BMP signalling takes part in this step.
3. The placode sinks in and becomes the lens, while the vesicle folds into a two-layered **optic cup**.
4. FGF from the lens-forming ectoderm acts back on the vesicle: the nearest cells become neural retina, and those further away, pigmented epithelium.
5. The surface ectoderm that closes over the lens becomes the epithelium of the cornea.

Steps 2 and 4 together are a **reciprocal induction**: each tissue changes the other. It has a useful consequence, because lens and retina form in register, one in front of the other, wherever the vesicle happens to touch.

Competence matters here too. The lens arises from a band of head ectoderm around the front of the neural plate, already prepared by earlier signals, and not from any ectoderm that a vesicle might touch. Genetics separates the two partners. In mice, eliminating the transcription factor Pax6 from the future lens ectoderm prevents a lens from forming although an optic vesicle is present: the responder is at fault. In mice without the gene *Lhx2*, development stops at the optic vesicle, before a lens placode is induced: here the inducer is at fault.

## Common mistakes and limits

- **"The graft grew into a second embryo."** Most of the induced nervous system came from the host. That is why the experiment shows induction.
- **"The organiser sends an order to become neural."** In frogs its best-known products *remove* a signal for epidermis.
- **"One signal, one organ."** The same few families (BMP, FGF, Wnt, Hedgehog, Notch and others) are used again and again. The result depends on the competence of the receiving cells.
- **"Any tissue can be induced."** Competence is limited in place and time.
- The model assumes equilibrium and uniform BMP. In real embryos BMP is produced unevenly, chordin also carries it from place to place, and enzymes cut chordin and release it.

## Connections

Induction puts to work the ideas of fate and commitment from [cell differentiation](cell-differentiation.md), and it depends on the movements of [gastrulation](../early-development/gastrulation.md), which bring inducers and responders together. *Neurulation* describes what the induced neural plate does next. When one signal specifies several fates according to its concentration, it is called a morphogen: see [morphogen gradients](morphogen-gradients.md). *Limb development* gives another example of tissues that keep signalling to each other.
