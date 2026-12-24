---
id: physiology/cell-physiology/receptors-and-second-messengers
title: "Receptors and second messengers"
summary: "How cells detect chemical signals through membrane and intracellular receptors and relay them inside the cell with messengers such as cAMP and calcium."
prerequisites: [physiology/cell-physiology/membrane-transport]
tags: [physiology, receptors, signal-transduction, second-messengers, cyclic-amp, calcium, g-proteins]
aliases: [recettori e secondi messaggeri, secondi messaggeri, trasduzione del segnale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Second messenger system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Second_messenger_system"
    license: "CC-BY-SA-4.0"
    note: "Kinds of messenger, Gs, Gi and Gq pathways, splitting of PIP2 into IP3 and DAG, nitric oxide and cGMP, adrenaline and liver glycogen, Sutherland's Nobel Prize of 1971."
  - title: "Cardiac cAMP-PKA Signaling Compartmentalization in Myocardial Infarction"
    author: "A.-S. Colombe, G. Pidoux"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8073060/"
    license: "CC-BY-4.0"
    note: "Introduction: adenylyl cyclases and phosphodiesterases, structure of protein kinase A, other targets of cAMP, GTP hydrolysis, receptor desensitisation, compartments."
  - title: "Modulators of calcium signalling at fertilization"
    author: "P. Stein, V. Savy, A. M. Williams, C. J. Williams"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7574550/"
    license: "CC-BY-4.0"
    note: "Resting calcium in the cytoplasm, IP3 and ryanodine receptors, calcium-induced calcium release, pumps and exchanger that remove calcium."
  - title: "The Molecular Basis of Calcium and Phosphorus Inherited Metabolic Disorders"
    author: "A. Papadopoulou, E. Bountouvi, F.-E. Karachaliou"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8153134/"
    license: "CC-BY-4.0"
    note: "Calcium in blood: total 2.2 to 2.7 mmol/L, about half of it bound, free ions 1.12 to 1.23 mmol/L."
  - title: "The Biologist's Guide to the Glucocorticoid Receptor's Structure"
    author: "N. Deploey, L. Van Moortel, I. Rogatsky, F. Peelman, K. De Bosscher"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10297449/"
    license: "CC-BY-4.0"
    note: "Glucocorticoid receptor: held in the cytoplasm, moves to the nucleus when the hormone binds, changes gene activity; faster non-genomic effects."
---
Most hormones and transmitters never enter the cells they command. They are too large or too water-soluble to cross the lipid membrane, so they touch the outside and leave. The message has to be carried in by something else. That is the job of **receptors**, proteins that recognise a particular signal molecule, and of **second messengers**, small molecules or ions whose concentration inside the cell rises or falls when a receptor is occupied.

The picture to keep in mind is a doorbell. The visitor (the first messenger) presses a button and stays outside. A bell rings inside, and the household responds in its own way. The same ring may bring one person to the door and send another to the kitchen: *what the signal means is decided by the cell that hears it*.

## Four kinds of receptor

A molecule that binds to a receptor is called a **ligand**. Receptors are sorted by what they do once the ligand has bound.

- **Ligand-gated ion channels.** The receptor is itself a channel. Binding opens it, ions flow, and the voltage changes within milliseconds. The acetylcholine receptor of the muscle fibre is an example.
- **G-protein-coupled receptors.** A single protein chain crosses the membrane seven times. Binding outside changes its shape inside, where it activates a **G protein**, which in turn controls an enzyme or a channel. Many hormones, transmitters, odours and light are detected in this way.
- **Enzyme-linked receptors.** The part inside the cell is an enzyme or is joined to one. In the most common type, the **receptor tyrosine kinases**, binding makes the receptor attach phosphate groups to tyrosines of itself and of other proteins. The insulin receptor belongs here.
- **Intracellular receptors.** Oil-soluble ligands, such as steroid hormones, diffuse through the membrane and meet their receptor inside. The glucocorticoid receptor waits in the cytoplasm; when cortisol binds, it moves into the nucleus, attaches to DNA and changes which genes are read. New proteins must then be made, so the main effects take from tens of minutes to hours, although some quicker effects that bypass the genes are known.

![Left, four receptor classes in a membrane. An ion channel lets ions flow and changes the voltage in milliseconds. A G-protein-coupled receptor, drawn as a chain crossing the membrane seven times, acts through a G protein and an enzyme to make a messenger such as cAMP, which activates a protein kinase within seconds. A paired enzyme-linked receptor adds phosphate to proteins, over minutes to hours. An intracellular receptor meets a signal that has crossed the membrane and changes gene activity, often over hours. Right, computed messenger level while a signal is on for 10 seconds: with fast breakdown it rises and falls quickly, with slow breakdown it is still rising when the signal stops and lingers afterwards](../../../figures/physiology/cell-physiology/receptors-and-messengers.svg)

## The cyclic AMP pathway, step by step

Take adrenaline acting on a heart muscle cell through a β₁ receptor.

1. Adrenaline binds to the receptor outside, and the receptor changes shape.
2. The receptor acts on a G protein called **Gs**. The G protein's α subunit releases GDP, takes up GTP and separates from the other two subunits.
3. The α subunit with GTP activates **adenylyl cyclase**, a membrane enzyme that turns ATP into **cyclic AMP** (cAMP).
4. cAMP spreads and binds to **protein kinase A**. This enzyme consists of two regulatory and two catalytic subunits. Each regulatory subunit has two sites for cAMP; when they are filled, the catalytic subunits are set free to work.
5. The kinase attaches phosphate groups to proteins, among them calcium channels, and so changes what they do.

**Switching off** is built into every step. The α subunit splits its own GTP and stops. **Phosphodiesterases** break cAMP down. Other enzymes, the phosphatases, remove the phosphate groups. If the ligand stays for long, the receptor itself is phosphorylated and uncoupled, a process called **desensitisation**.

Not every G protein stimulates. **Gi** inhibits adenylyl cyclase: acetylcholine acts through it in the heart, opposing adrenaline. In the liver, the same rise of cAMP as in the heart has a different result, the breakdown of glycogen to glucose, because liver cells contain other target proteins.

## The calcium pathway

A third G protein, **Gq**, activates **phospholipase C**. This enzyme cuts a membrane lipid, PIP₂, into two messengers: **diacylglycerol** (DAG), which stays in the membrane and helps to activate protein kinase C, and **inositol trisphosphate** (IP₃), which diffuses to the endoplasmic reticulum and opens calcium channels there.

Calcium suits this role because the cell keeps it extraordinarily scarce. Free calcium is about $1.2\unit{mmol/L}$ outside (blood holds about twice as much in all, but half of it is bound) and about $100\unit{nmol/L}$ in the resting cytoplasm, a ratio of $12\,000$. Its equilibrium potential at $37\unit{^\circ C}$ is

$$
E_\text{Ca} = \frac{RT}{2F}\ln\frac{1.2\times10^{-3}}{1\times10^{-7}} = +126\unit{mV},
$$

so in a cell at $-70\unit{mV}$ both concentration and voltage drive it inwards. Open a channel, and the level leaps. Released calcium may open further channels in the store, which spreads the signal (calcium-induced calcium release). It acts mostly by binding to proteins, such as calmodulin. Then pumps return it to the store or expel it, and an exchanger trades it for sodium.

**How many ions make the signal?** In a spherical cell of radius $10\unit{\mu m}$ the volume is $4.2\times10^{-12}\unit{L}$. Raising *free* calcium from $0.1$ to $1\unit{\mu mol/L}$ needs

$$
(0.9\times10^{-6}\unit{mol/L})(4.2\times10^{-12}\unit{L})(6.02\times10^{23}\unit{mol^{-1}}) \approx 2.3\times10^{6}
$$

ions. A tenfold rise in sodium would take the cell from $12$ to $120\unit{mmol/L}$ and need over $100\,000$ times as many. The true number for calcium is larger than this estimate, because most of the ions that enter are caught by binding proteins at once.

There are other messengers. **Nitric oxide**, a gas, passes from cell to cell and activates an enzyme that makes **cyclic GMP**, which relaxes the smooth muscle of blood vessels.

## Worked example 1: amplification

Follow some invented round numbers. One occupied receptor activates $10$ G proteins while the ligand is bound. Each keeps one cyclase working long enough to make $100$ molecules of cAMP. Four cAMP free two catalytic subunits, and each of those phosphorylates $100$ proteins. One ligand has then led to

$$
10 \times 100 \times \tfrac{2}{4} \times 100 = 50\,000
$$

changed proteins. Notice that the binding step *divides* by two: amplification comes from enzymes that act repeatedly, not from every link of the chain. This is why hormones can work at very low concentrations.

## Worked example 2: breakdown sets the speed

Let a messenger be made at a rate $s$ while the signal is on, and removed at a rate $km$ proportional to its amount $m$:

$$
\frac{\dd m}{\dd t} = s - km .
$$

The steady level is $m_\infty = s/k$. The distance from it, $y = m_\infty - m$, obeys $\dd y/\dd t = -ky$. Starting from $m = 0$, $y = m_\infty e^{-kt}$ and

$$
m(t) = \frac{s}{k}\left(1 - e^{-kt}\right).
$$

*Checks.* At very short times $m \approx st$, production alone. As $t\to\infty$, $m \to s/k$, where production and removal balance. The unit of $s/k$ is an amount per second divided by $1/\text{second}$, an amount.

The time to reach $90\,\%$ of the steady level is $\ln 10/k = 2.3/k$. It does not contain $s$. Making more messenger raises the level but not the speed; only *faster breakdown* gives a faster response, both on and off. With $k = 1\unit{s^{-1}}$ the level is $90\,\%$ complete in $2.3\unit{s}$; with $k = 0.1\unit{s^{-1}}$ it takes $23\unit{s}$. In the figure the signal ends after $10\unit{s}$, when the slow messenger has reached only $63\,\%$. A cell that wants quick signals must keep making and destroying the messenger, and pays for speed in energy.

Blocking a phosphodiesterase lowers $k$. The formula predicts a higher and longer-lasting signal, and this is how phosphodiesterase inhibitors work.

## Common mistakes and limits

- **"The receptor carries the hormone into the cell."** Usually not. The signal passes, the molecule stays out. Only intracellular receptors meet their ligand inside.
- **"One ligand, one effect."** Adrenaline speeds the heart and releases glucose from the liver. Different cells have different receptors and targets.
- **"Second messenger means the second step."** The term means a small, diffusible signal inside the cell. G proteins and kinases are parts of the pathway, not second messengers.
- **"The cell is a well-stirred bag."** The equation above assumes it. In reality phosphodiesterases and anchoring proteins confine cAMP to small regions, so two receptors that both raise cAMP can have different effects in one cell.
- **Pathways are not separate wires.** They influence one another, and one receptor may couple to more than one G protein.

## Place in the wiki

This page builds on the channels, pumps and gradients of [Membrane transport](membrane-transport.md). *Hormone signalling* applies it to the endocrine glands and *Neurotransmitters and their receptors* to the synapse. *Drug–receptor interactions* treats the binding step quantitatively, *Families of drug targets* sorts medicines by the receptor classes above, and *Tolerance and receptor desensitisation* follows what happens when a signal lasts too long.
