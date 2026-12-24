---
id: cell-biology/cells-in-tissues/cell-adhesion-and-junctions
title: "Cell adhesion and junctions"
summary: "Cadherins, integrins and the junctions that seal, anchor and connect the cells of animal tissues."
prerequisites: [anatomy/tissues/epithelial-tissue, biophysics/biophysics/biological-membranes]
tags: [cell-biology, cell-adhesion, cadherins, integrins, cell-junctions, desmosomes]
aliases: [adesione cellulare, giunzioni cellulari, molecole di adesione]
references:
  - title: "Desmosomes: Essential contributors to an integrated intercellular junction network"
    author: "K. J. Green, A. Jaiganesh, J. A. Broussard"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6944264/"
    license: "CC-BY-4.0"
    note: "Modular structure of adherens junctions and desmosomes, order of assembly, tight and gap junction proteins, heart junctions, pemphigus antigens, evolution of the junctions."
  - title: "Biology 2e, Connections between Cells and Cellular Activities"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66455/index.cnxml"
    license: "CC-BY-4.0"
    note: "Tight junctions, desmosomes, gap junctions of six connexins per cell, plasmodesmata of plants, matrix receptors that signal to the nucleus."
  - title: "Cell junction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cell_junction"
    license: "CC-BY-SA-4.0"
    note: "Cadherins need calcium, focal adhesions and hemidesmosomes use integrins, link through beta- and alpha-catenin, septate junctions of invertebrates."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pull on the skin of your hand and it comes back in one piece. Its cells are not glued along their whole surface. They are held at special places, where proteins cross the membrane, grip a partner outside and are tied inside to the cytoskeleton. The picture to keep in mind is a chain: skeleton of one cell, link through its membrane, link through the next membrane, skeleton of the next cell. A pull passes along the chain and bypasses the weak part, which is the lipid bilayer.

The page on [epithelial tissue](../../anatomy/tissues/epithelial-tissue.md) showed where each junction sits. This one explains how junctions are built, and why many weak bonds together can hold a tissue.

## Why the membrane needs a link

A [lipid bilayer](../../biophysics/biophysics/biological-membranes.md) is a two-dimensional fluid that breaks when its area is stretched by a few per cent. A protein that simply floated in it could be dragged sideways, or pulled out. An adhesion that must carry load therefore has three modules:

1. a **receptor** that spans the membrane and binds outside;
2. an **adaptor** complex on the cytoplasmic side;
3. a **cytoskeletal filament**, which spreads the load through the cell.

Junctions are named mainly by what fills these three places. Those that **anchor** have all three. Those that **seal** or **connect** use other membrane proteins, whose main job is not to bear load.

## Cadherins: cell to cell

**Cadherins** are the main receptors between cells in solid animal tissues. The outer part of a classical cadherin is a row of five similar domains, with calcium ions bound at the joints between them. Calcium stiffens the row; without it the domains become floppy and adhesion is lost, which is why the name joins "calcium" and "adherence".

Binding is mostly **homophilic**: a cadherin prefers the same type on the other cell. Epithelial cells carry E-cadherin, and many neurons and heart muscle cells carry N-cadherin. When cells with different cadherins, or different amounts of one, are mixed, they tend to sort into separate groups. The preference is not absolute, since some pairs of different types also bind.

Inside, there are two versions of the chain:

- In an **adherens junction** the cadherin tail holds $\beta$-catenin, which holds $\alpha$-catenin, which binds **actin**. In simple epithelia this forms a belt around the cell, and since myosin can pull on the actin, a sheet can tighten and bend.
- In a **desmosome** the cadherins are desmogleins and desmocollins. Plakoglobin and plakophilins connect them to **desmoplakin**, which binds **intermediate filaments**: keratin in epithelia, desmin in heart muscle. These filaments stretch a long way before breaking, so desmosomes abound in skin and heart.

The two cooperate. Cells without classical cadherins fail to assemble desmosomes, so adherens junctions generally come first.

## Integrins: cell to matrix

**Integrins** hold a cell to the extracellular matrix. Each is a pair of different chains, $\alpha$ and $\beta$, and the pair decides which matrix proteins are bound. There are again two versions. In a **focal adhesion** adaptors such as talin join integrins to **actin**. In a **hemidesmosome** a particular integrin is joined to **keratin** and fastens an epithelial cell to its basement membrane.

Integrins signal in both directions. Events inside the cell can switch them from a weakly binding to a strongly binding shape; this lets a white blood cell travel in the blood and stop when it is needed. Binding outside, in turn, recruits enzymes inside that influence survival, division and movement. Many normal cells stop dividing, or die, when they lose their hold on the matrix.

![Left, the chain through three adhesions. In an adherens junction and in a desmosome, cadherins from two cells meet between the membranes and each is joined through an adaptor box to filaments, straight lines for actin and wavy lines for keratin. Below, integrins cross one membrane and hold the extracellular matrix. Right, computed fraction of closed bonds in a cluster against force per bond, for rebinding ratios 10 and 2. Each solid curve falls and ends at a dot, the largest force the cluster can bear; the dashed branch beyond it is unstable](../../../figures/cell-biology/cells-in-tissues/adhesion-chain-and-cluster.svg)

## Many weak bonds: a derivation

A single adhesive bond opens by itself after a short time, and faster under load. How can a junction last? Consider a cluster of $N$ bonds sharing a force $F$ equally, of which $n$ are closed. In a simple description due to Bell, a bond carrying the force $F/n$ opens at the rate $k_0\,e^{F/(nf_\text{b})}$, where $k_0$ is the rate without load and $f_\text{b}$ is a force scale of a few piconewtons. An open bond closes again at the rate $k_\text{on}$, because its partner is held nearby. In a steady state openings and closings balance:

$$
n\,k_0\,e^{F/(nf_\text{b})} = (N-n)\,k_\text{on} .
$$

Let $x = n/N$ be the closed fraction, $\gamma = k_\text{on}/k_0$ the rebinding ratio and $f = F/(Nf_\text{b})$ the force per bond in units of $f_\text{b}$. Taking logarithms,

$$
f = x\,\ln\frac{\gamma(1-x)}{x} .
$$

This curve has a maximum, and no steady state exists for a larger force. Setting $\dd f/\dd x = 0$ gives

$$
\ln\frac{\gamma(1-x)}{x} = \frac{1}{1-x} .
$$

With $u = x/(1-x)$ we have $1/(1-x) = 1+u$, and the condition becomes $\gamma/u = e^{1+u}$. At this point $f = x/(1-x) = u$. The critical force is therefore

$$
F_\text{c} = N f_\text{b}\,u, \qquad u\,e^{u} = \frac{\gamma}{e} .
$$

**Worked example.** Take $N = 100$, $f_\text{b} = 4\unit{pN}$ and $\gamma = 10$, values chosen for illustration. Then $u\,e^u = 3.68$, whose solution is $u = 1.157$; indeed $1.157\,e^{1.157} = 3.68$. So $F_\text{c} = 100\times4\times1.157 \approx 460\unit{pN}$, and just below it a fraction $x = u/(1+u) = 0.54$ of the bonds is closed. In this average description the cluster survives although every bond in it keeps opening.

**Checks.** If bonds never re-form, $\gamma = 0$ and $F_\text{c} = 0$: any cluster comes apart in time, even without load. If $\gamma$ falls from 10 to 2, $u$ falls to $0.46$ and $F_\text{c}$ to $185\unit{pN}$. Since $F_\text{c}$ grows with $N$, *gathering* receptors into a plaque strengthens adhesion without changing any single bond, and cells do gather them. The end is also abrupt: when bonds open, the others carry more and open faster, so a cluster tears as a whole.

## Sealing and connecting

**Tight junctions** contain strands of claudins and occludin that bring neighbouring membranes into contact. They limit leakage between cells and help to keep apical and basal membrane proteins apart. The seal is selective: some claudins form small pores for certain ions. Many invertebrates have *septate junctions*, which do a comparable job with a different structure.

**Gap junctions** let cells share small contents. Six **connexins** in one membrane form a half-channel, and two half-channels meet to make a pore. Ions and small molecules such as cyclic AMP pass; most proteins do not. In the heart this lets the electrical signal spread from cell to cell. The channels can close, for example when calcium rises in a damaged cell.

| Junction | Membrane proteins | Linked inside to | Main role |
|---|---|---|---|
| Tight | claudins, occludin | actin, through ZO proteins | seal |
| Adherens | classical cadherins | actin | anchor, contract |
| Desmosome | desmogleins, desmocollins | intermediate filaments | resist pulling |
| Gap | connexins | no filament needed for its role | connect |
| Focal adhesion | integrins | actin | anchor to matrix, sense |
| Hemidesmosome | integrins | keratin | anchor to matrix |

Plant cells, separated by walls, are joined differently: *plasmodesmata* are channels through the wall lined by membrane.

## A concrete case: pemphigus

In the disease **pemphigus** the immune system makes antibodies against desmogleins, and skin cells come apart into blisters. The layer matters. Desmoglein 3 is most concentrated deep in the epidermis, desmoglein 1 near the surface; antibodies against the first cause deep blisters (pemphigus vulgaris), mainly in the mouth unless desmoglein 1 is attacked too; antibodies against the second alone cause superficial ones (pemphigus foliaceus). The tissue fails where the attacked link was carrying the load. Blocked binding is not the whole story: the antibodies also cause desmogleins to be removed from the membrane and start signals inside the cell.

## Common mistakes and limits

- **"Junctions are static rivets."** Their proteins are exchanged and cells in an epithelium change neighbours. Strength and turnover coexist, as the cluster shows.
- **"Tight junctions hold the tissue together."** They mainly seal. Most of the mechanical strength comes from the anchoring junctions.
- **"Desmosomes are joined to actin."** They hold intermediate filaments; adherens junctions hold actin.
- **"Force always weakens a bond."** Some adhesive bonds, including certain cadherin and integrin bonds, last *longer* under moderate load (**catch bonds**). The model above leaves this out, as well as unequal sharing of force.
- **The list is that of vertebrates.** Classical desmosomes are known from vertebrates, whereas cadherins linked to actin are much older and occur in animals such as *Hydra*.

## Connections

This page adds molecules and mechanics to [epithelial tissue](../../anatomy/tissues/epithelial-tissue.md) and rests on the fluid [biological membrane](../../biophysics/biophysics/biological-membranes.md). *Extracellular matrix* describes what integrins hold. *Cell crawling* shows adhesions being made at the front of a cell and released at the back. *Actin filaments* and *Intermediate filaments* cover the two polymers to which junctions are tied. Loss of E-cadherin is one of the changes discussed in [invasion and metastasis](../../pathology/neoplasia/invasion-and-metastasis.md).
