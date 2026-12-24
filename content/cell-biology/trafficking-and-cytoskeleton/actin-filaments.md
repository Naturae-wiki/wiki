---
id: cell-biology/trafficking-and-cytoskeleton/actin-filaments
title: "Actin filaments"
summary: "The polar polymer of actin, its critical concentrations and treadmilling, and the networks that shape and move the cell surface."
prerequisites: [biophysics/biophysics/molecular-motors]
tags: [cell-biology, cytoskeleton, actin, polymerisation, treadmilling, critical-concentration]
aliases: [filamenti di actina, microfilamenti, actina F]
references:
  - title: "Toxoplasma gondii actin filaments are tuned for rapid disassembly and turnover"
    author: "K. L. Hvorecny, T. E. Sladewski, E. M. De La Cruz, J. M. Kollman, A. T. Heaslip"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10902351/"
    license: "CC-BY-4.0"
    note: "Toxoplasma actin rate constants at both ends and treadmilling at 16 micromolar, 2.74 nm per subunit, slow nucleotide exchange, higher critical concentration of ADP-actin."
  - title: "Biology 2e, The Cytoskeleton"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66454/index.cnxml"
    license: "CC-BY-4.0"
    note: "Diameter of about 7 nm, two intertwined strands, place in the cortex, resistance to tension, roles in movement, division and streaming."
  - title: "Actin"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Actin"
    license: "CC-BY-SA-4.0"
    note: "Slow nucleation, 70 degree Arp2/3 branches, formins, cofilin, profilin, CapZ and tropomodulin, lamellipodia and filopodia, cell concentration above 100 micromolar."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A white blood cell chasing a bacterium pushes out a thin sheet of membrane, and draws it back or replaces it within minutes. The material that pushes is **actin**, a protein that exists in two states: single globular molecules (**G-actin**) dissolved in the cytosol, and long filaments (**F-actin**) made by stacking them. The picture to keep in mind is a wall being built at one end while it is dismantled at the other, with the bricks carried back and used again. The cell shapes its surface by deciding where the building starts, where it stops and how fast the old wall comes down.

## A filament with two different ends

An actin filament, or **microfilament**, is about $7\unit{nm}$ thick, the thinnest of the three main cytoskeletal polymers of animal cells. It can be seen as two strands wound around each other. Each added subunit lengthens it by about $2.74\unit{nm}$, half the size of a subunit, because the two strands are staggered.

All the subunits point the same way, so the filament is **polar** and its ends expose different surfaces. They are named after the arrowhead pattern that myosin fragments make on it in the electron microscope: the **barbed** or plus end, which grows fast, and the **pointed** or minus end, which grows slowly. Polarity is also what gives a [molecular motor](../../biophysics/biophysics/molecular-motors.md) a direction: most myosins walk towards the barbed end.

Each monomer carries a nucleotide in a cleft. ATP-actin adds to the filament; soon afterwards the ATP is hydrolysed, and later the phosphate leaves. Older parts of a filament are therefore ADP-actin, which holds on less firmly. After leaving the filament, a subunit must swap its ADP for ATP before it is ready to add again.

## The critical concentration

Consider one end, in a solution with a concentration $C$ of free monomers. Subunits arrive at a rate $k_+C$, with $k_+$ in $\mathrm{\mu M^{-1}\,s^{-1}}$, and leave at a rate $k_-$, in $\mathrm{s^{-1}}$. The net number gained per second is

$$
J = k_+C - k_- .
$$

This vanishes at the **critical concentration**

$$
C_\text{c} = \frac{k_-}{k_+} .
$$

Above it the end grows, below it the end shrinks.

**Without ATP hydrolysis both ends would have the same $C_\text{c}$.** Taking a subunit from solution and placing it on the barbed end, or on the pointed end, gives the same final object: a filament one subunit longer. The free energy change must then be equal, and so must the equilibrium constant $k_+/k_-$. One end may be faster, but its two rates are larger in the same proportion.

**Hydrolysis breaks this rule.** Subunits arrive as ATP-actin and often leave as ADP-actin, so adding and leaving are no longer the reverse of each other. The two ends can then have different critical concentrations, and it is found that $C_\text{c}$ is lower at the barbed end.

## Treadmilling: the steady state derived

Let superscripts $+$ and $-$ mark the barbed and pointed ends. The filament keeps a constant average length when the two rates cancel, $J^+ + J^- = 0$:

$$
(k_+^+ + k_+^-)\,C_\text{ss} = k_-^+ + k_-^-
\quad\Longrightarrow\quad
C_\text{ss} = \frac{k_-^+ + k_-^-}{k_+^+ + k_+^-} .
$$

This is an average of the two critical concentrations weighted by the $k_+$ values, so it lies between them. At $C_\text{ss}$ the barbed end gains exactly what the pointed end loses: the filament **treadmills**. Each subunit stays where it is, while the filament as a whole advances past it. ATP hydrolysis pays for this. A treadmill at equilibrium would be perpetual motion, and the previous section shows why it cannot happen: with equal critical concentrations both rates vanish together.

![Left, computed net rate of subunit addition against free actin concentration. The barbed end (solid line) is steep and crosses zero at 0.12 micromolar; the pointed end (dashed line) rises slowly and crosses zero at about 0.6. At 0.17 micromolar, marked by a dotted line, two arrows of equal length show gain at one end and loss at the other. Right, a filament of ten subunits at three times: open circles are added at the plus end while filled ones leave at the minus end, so the filament shifts to the right although the black marked subunit does not move](../../../figures/cell-biology/trafficking-and-cytoskeleton/actin-treadmilling.svg)

## Worked example: muscle actin in a test tube

For ATP-actin from rabbit muscle, Pollard measured in 1986, by electron microscopy, $k_+^+ = 11.6\unit{\mu M^{-1}\,s^{-1}}$ and $k_-^+ = 1.4\unit{s^{-1}}$ at the barbed end, $k_+^- = 1.3\unit{\mu M^{-1}\,s^{-1}}$ and $k_-^- = 0.8\unit{s^{-1}}$ at the pointed end.

1. **Critical concentrations.** $C_\text{c}^+ = 1.4/11.6 = 0.12\unit{\mu M}$ and $C_\text{c}^- = 0.8/1.3 = 0.6\unit{\mu M}$.
2. **Steady state.** $C_\text{ss} = (1.4+0.8)/(11.6+1.3) = 0.171\unit{\mu M}$, close to the barbed-end value because that end dominates.
3. **Flux.** $J^+ = 11.6\times0.1705 - 1.4 \approx 0.58$ subunits per second.
4. **Turnover.** A filament $1\unit{\mu m}$ long has $1000/2.74 = 365$ subunits. Replacing them all takes $365/0.58 \approx 630\unit{s}$, between 10 and 11 minutes.

**Check against a cell.** Suppose an edge advances at $5\unit{\mu m}$ per minute, or $83\unit{nm/s}$. Filaments pushing straight ahead need $83/2.74 = 30$ subunits per second, and hence $C = (30 + 1.4)/11.6 \approx 2.7\unit{\mu M}$ of free ATP-actin, about sixteen times more than $C_\text{ss}$. Pure actin cannot do this in a steady state. Cells must keep more monomer available and recycle it faster, and proteins do both.

**Check against another actin.** In the parasite *Toxoplasma gondii* the measured constants are $2.3\unit{\mu M^{-1}\,s^{-1}}$ and $15.1\unit{s^{-1}}$ at the barbed end, $0.2\unit{\mu M^{-1}\,s^{-1}}$ and $10.6\unit{s^{-1}}$ at the pointed end. The same formula gives $C_\text{ss} \approx 10\unit{\mu M}$ with a flux near $9$ subunits per second. At $16\unit{\mu M}$ it predicts a barbed end gaining $22$ and a pointed end losing $7$ per second. Growth at one end with shrinkage at the other is indeed what the microscope shows at that concentration.

## How growth pushes

A growing filament can do work. At monomer concentration $C$, adding one subunit releases a free energy $k_\text{B}T\ln(C/C_\text{c})$. If the tip advances $\delta = 2.74\unit{nm}$ against a force $F$, growth stops at the latest when $F\delta$ equals this energy:

$$
F_\text{max} = \frac{k_\text{B}T}{\delta}\ln\frac{C}{C_\text{c}} .
$$

With $k_\text{B}T = 4.28\unit{pN\,nm}$ at $37\unit{^\circ C}$, $C = 2.7\unit{\mu M}$ and $C_\text{c} = 0.12\unit{\mu M}$, this is about $5\unit{pN}$, comparable with the stall force of a motor protein. It is an upper limit; a single thin filament may buckle first. Moving a membrane therefore takes many short filaments side by side.

## The proteins that run the treadmill

- **Starting.** Two or three monomers alone fall apart more often than they grow, so spontaneous **nucleation** is slow. Cells control where filaments form by controlling nucleators. The **Arp2/3 complex** starts a new filament on the side of an old one, at about $70^\circ$; **formins** start unbranched filaments and stay on the barbed end as it grows.
- **Supplying.** Total actin in a cell can exceed $100\unit{\mu M}$, several hundred times $C_\text{c}^+$. Most of the unpolymerised part is bound to other proteins. **Profilin** helps ADP-actin to exchange its nucleotide, which is slow in muscle actin alone, and its complex with ATP-actin can still add to barbed ends.
- **Stopping.** **Capping protein** (CapZ in muscle) blocks barbed ends; tropomodulin caps pointed ends.
- **Dismantling.** **Cofilin** binds the older ADP-actin and breaks the filament, which makes more ends and returns subunits to the pool.

## Networks and what they do

The same filament gives different structures, depending on what nucleates and links it.

| Structure | Arrangement | Role |
|---|---|---|
| Lamellipodium | branched, Arp2/3-made mesh with most barbed ends towards the membrane | pushes a broad, flat front |
| Filopodium | parallel bundle, barbed ends at the tip | thin finger that explores |
| Microvillus | short, stable parallel bundle | enlarges an absorbing surface |
| Cell cortex | thin mesh with myosin II under the membrane | resists tension, sets shape |
| Stress fibres, contractile ring | bundles of mixed polarity with myosin II | pull on attachments, divide an animal cell |

Pushing and pulling are thus different mechanisms: a front is pushed by *polymerisation*, whereas a contractile bundle shortens because *myosin* slides filaments of opposite polarity past each other.

## Common mistakes and limits

- **"The plus end grows and the minus end shrinks."** This holds between the two critical concentrations. Above both, both ends grow; below both, both shrink.
- **"Subunits travel along a treadmilling filament."** They stay put relative to one another; the ends move.
- **"ATP is needed to polymerise actin."** ADP-actin polymerises too, with a critical concentration ten to twenty times higher, nearly the same at both ends. Hydrolysis is what lets the two ends differ.
- **"Plus and minus refer to electric charge."** They name the fast and the slow end.
- **The model has limits.** It uses constant rates, although a real end fluctuates between nucleotide states; the constants change with salt, temperature and the source of the actin; and capped, branched or bound filaments in a cell are far from this test tube.

## Connections

This page builds on [molecular motors](../../biophysics/biophysics/molecular-motors.md), for which actin is one of the tracks. Highly ordered, capped filaments appear in the [structure of skeletal muscle](../../anatomy/musculoskeletal-system/skeletal-muscle-structure.md). *Microtubules* are the other dynamic polymer of the cytoskeleton, with a different use of nucleotide hydrolysis, and *Intermediate filaments* the non-polar, mechanically tough one. *Cell crawling* combines the pushing networks described here with adhesion and contraction.
