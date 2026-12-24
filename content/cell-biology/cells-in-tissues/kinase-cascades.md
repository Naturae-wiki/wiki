---
id: cell-biology/cells-in-tissues/kinase-cascades
title: "Kinase cascades"
summary: "How chains of protein kinases carry and amplify a signal, how phosphatases switch it off, and why a cascade can behave like a switch."
prerequisites: [physiology/cell-physiology/receptors-and-second-messengers]
tags: [cell-biology, signal-transduction, protein-kinases, phosphatases, mapk, ultrasensitivity]
aliases: [cascate di chinasi, cascate di fosforilazione, via delle MAP chinasi]
references:
  - title: "Biology 2e, Propagation of the Signal"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66379/index.cnxml"
    license: "CC-BY-4.0"
    note: "Kinases and phosphatases, phosphorylation of serine, threonine and tyrosine, EGF receptor pathway, Raf activating MEK, effect of a MEK that cannot be dephosphorylated."
  - title: "Ultrasensitivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ultrasensitivity"
    license: "CC-BY-SA-4.0"
    note: "Definition, zero-order mechanism (Goldbeter and Koshland 1981), Hill coefficient of about 4 to 5 for the MAPK cascade (Huang and Ferrell 1996), switch in Xenopus oocytes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A receptor at the cell surface may be occupied by a handful of molecules for a few minutes, yet the cell answers by changing thousands of proteins, sometimes with a decision as drastic as dividing. Between the two there is often a **kinase cascade**: a chain of enzymes in which each one switches on the next by attaching phosphate to it.

The picture to keep in mind is a row of lamps, each with a spring that turns it off. A lamp stays lit only while the one before it keeps pressing its switch. The pressing is done by **kinases**, the springs are **phosphatases**, and most of the behaviour of the chain comes from the contest between them.

## One link: kinase against phosphatase

A **protein kinase** transfers the terminal phosphate of ATP to a hydroxyl group on a protein; in animal cells mostly to the amino acids serine and threonine, and less often to tyrosine. A **protein phosphatase** removes it by hydrolysis:

$$
\mathrm{protein} + \mathrm{ATP} \rightarrow \mathrm{protein\text{-}P} + \mathrm{ADP}, \qquad
\mathrm{protein\text{-}P} + \mathrm{H_2O} \rightarrow \mathrm{protein} + \mathrm{P_i}.
$$

The second reaction is not the first run backwards. Each turn of the cycle costs one ATP, and this is what allows both reactions to proceed in their own direction at the same time.

The added phosphate carries about two negative charges at the pH of the cell. It can pull a loop of the protein into a new position, or create a docking site for another protein. The effect may be to activate *or* to inhibit. In a cascade the target is itself a kinase, and in the typical case phosphate on its **activation loop** opens or aligns the catalytic site.

## The cascade from Ras to ERK

The best-known family is that of the **mitogen-activated protein kinases** (MAPKs), found throughout the eukaryotes. Its core has three tiers. The version that many growth factors use in animal cells runs as follows.

1. A growth factor such as EGF binds to its receptor, a receptor tyrosine kinase. Two receptors pair and phosphorylate each other's tails.
2. Adaptor proteins dock on the phosphotyrosines and bring an exchange factor to the membrane, which loads the small G protein **Ras** with GTP.
3. Ras-GTP recruits the kinase **Raf** to the membrane, where it is activated. This step is more than one phosphorylation: it involves pairing of Raf molecules and both the gain and the loss of phosphates.
4. Raf phosphorylates **MEK** on two serines.
5. MEK, an unusual kinase with dual specificity, phosphorylates **ERK** on a threonine and a tyrosine. ERK reaches high activity when both are filled.
6. ERK phosphorylates many proteins in the cytoplasm and, after entering the nucleus, transcription factors. Genes that promote growth and division are switched on.

Switching off happens at every level. Ras hydrolyses its GTP, helped by activating proteins; phosphatases strip MEK and ERK; ERK itself inhibits steps upstream and induces the genes of some of the phosphatases that inactivate it, a negative feedback that shortens the signal.

![Left, the Raf, MEK and ERK cascade: black arrows switch each kinase on, red arrows switch it off, blue arrows show one active kinase acting on the next tier. Right, computed steady-state activity against signal on a logarithmic scale, each curve scaled to its own maximum and to its own half-maximal signal. The dotted one-step curve is the shallowest, the dashed two-step curve a little steeper, the solid three-tier cascade steeper still, and the dash-dotted zero-order cycle almost a step. The numbers give the ratio of the signals needed for 90 and 10 per cent of the maximum: 81, 25, 7.0 and 2.0](../../../figures/cell-biology/cells-in-tissues/kinase-cascade-switch.svg)

## Amplification has a price in time

Let $x$ be the number of active molecules of one tier and $u$ the number of active kinases above it. While most of the substrate is still unphosphorylated, each active kinase modifies $k$ molecules per second, and the phosphatase removes phosphate from each molecule at a rate $k_\text{p}$. Treating activation as a single step,

$$
\frac{\dd x}{\dd t} = k u - k_\text{p} x , \qquad x_\infty = \frac{k}{k_\text{p}}\,u .
$$

This is the equation of a second messenger from the page on receptors. The **gain** of the tier is $g = k/k_\text{p}$, a pure number, and its response time is of order $1/k_\text{p}$. In a chain the gains multiply, while the delays add.

**Worked example (invented round numbers).** Let $k = 1\unit{s^{-1}}$ and $k_\text{p} = 0.1\unit{s^{-1}}$, so $g = 10$. With $50$ active Raf molecules held constant, MEK settles at $50 \times 10 = 500$ active molecules and ERK at $500 \times 10 = 5000$. For two tiers with equal $k_\text{p}$, starting from zero, the solution for ERK is

$$
x_2(t) = g^2 u\left[1 - e^{-k_\text{p}t}\,(1 + k_\text{p}t)\right],
$$

which reaches half its final value when $k_\text{p}t = 1.68$, after $17\unit{s}$. Now make the phosphatases five times faster, $k_\text{p} = 0.5\unit{s^{-1}}$. The half-time falls to $3.4\unit{s}$, but the gain per tier is only $2$ and ERK settles at $200$. A strong phosphatase buys speed and pays for it in amplification. *Check:* at $t=0$ the bracket is $1 - 1 = 0$, and for long times it tends to $1$, as required.

Amplification also has a ceiling. No tier can activate more molecules than it contains, and as the substrate runs out, the linear law fails.

## Why the response can be steep

Now keep saturation in the account. With total amount $1$ and signal $s = ku/k_\text{p}$, one step gives $s(1-x) = x$, hence

$$
x = \frac{s}{1+s}.
$$

This is a shallow curve. It reaches $0.1$ at $s = 1/9$ and $0.9$ at $s = 9$: the signal must rise $81$-fold to go from nearly off to nearly on. A response is called **ultrasensitive** when this ratio is smaller than $81$. It is often reported as an effective Hill coefficient, $n_\text{H} = \ln 81 / \ln(\mathrm{EC_{90}}/\mathrm{EC_{10}})$, where $\mathrm{EC}_{90}$ and $\mathrm{EC}_{10}$ are those two signals; the simple curve has $n_\text{H}=1$. Three common mechanisms steepen it.

**Two phosphates, added in separate encounters.** If the kinase lets go after the first phosphate, and both steps have the same rates, the balances are $x_1 = s x_0$ and $x_2 = s x_1$, with $x_0 + x_1 + x_2 = 1$. So

$$
x_2 = \frac{s^2}{1 + s + s^2}.
$$

At low signal this grows as $s^2$. The ratio falls to $25$, and $n_\text{H} = 1.36$.

**Tiers in series.** Feed one step into two such double steps, with a gain of $20$ at each connection. The output rises from $10$ to $90\,\%$ of its maximum for a $7.0$-fold change of signal, $n_\text{H} = 2.3$. At very low signal the powers multiply, one from the first tier and two from each double step, so the output grows as $s^4$; saturation of the upper tiers keeps the effective value well below $4$. The cascade also responds at far weaker signals: half-maximal output comes at $s = 0.017$, about $60$ times lower than for its first kinase.

**Saturated enzymes.** If both kinase and phosphatase are working near their maximum speed, a small excess of one drives nearly all the substrate to its side, because the other cannot speed up in response. This *zero-order ultrasensitivity* was described by Goldbeter and Koshland in 1981. Let $J$ be the Michaelis constant of each enzyme divided by the total substrate, and $s$ the ratio of maximum speeds. Equating the two rates,

$$
s\,\frac{1-x}{J+1-x} = \frac{x}{J+x}
\quad\Rightarrow\quad
\frac{\mathrm{EC_{90}}}{\mathrm{EC_{10}}} = 81\left(\frac{J+0.1}{J+0.9}\right)^2 .
$$

*Checks.* For $J \gg 1$ the enzymes are far from saturated and the ratio returns to $81$. For $J \to 0$ it tends to $1$, a perfect step. With $J = 0.05$ it is $2.0$.

What do real cascades do? In 1996 Huang and Ferrell reported effective Hill coefficients of about $4$ to $5$ for the MAPK cascade. That is a ratio of about $2.4$ to $3.0$, steeper than our three tiers alone; partial saturation of the enzymes can supply the difference.

## Steep is not the same as bistable

An ultrasensitive response is reversible: lower the signal and the output retraces the same curve. A true switch has memory. If the last kinase also stimulates the first, a *positive* feedback, and the response is steep enough, there can be a range of signals in which "off" and "on" are both stable. The cell then stays on after the signal has dropped below the level that triggered it. The maturation of frog oocytes (*Xenopus laevis*) is the classic case: single cells are found either immature or mature, hardly ever between.

## Common mistakes and limits

- **"Kinases activate, phosphatases inactivate."** Many proteins are inhibited by phosphate, and then the roles are reversed.
- **"Amplification makes a switch."** Gain and steepness are separate: a linear chain has gain and no threshold.
- **"More tiers always mean more signal."** Active molecules may even decrease in number from one tier to the next if the lower kinase is scarce or its phosphatase strong.
- **"Phosphatases are passive."** A mutant MEK that phosphatases could not touch would keep signalling after the growth factor had gone.
- **The model is a well-stirred solution.** In cells, scaffold proteins hold the tiers together. This protects the signal from crossing into neighbouring pathways, but it can reduce both gain and steepness.

## Connections

The first steps, from ligand to messenger, are in [Receptors and second messengers](../../physiology/cell-physiology/receptors-and-second-messengers.md); [Hormone signalling](../../physiology/endocrine-physiology/hormone-signalling.md) shows such chains at work in the body. [Oncogenes and tumour suppressor genes](../../pathology/neoplasia/oncogenes-and-tumour-suppressor-genes.md) explains what follows when a member of the chain is locked in the active state. The next use in this area is *Control of the cell cycle*, where kinases, phosphatases and feedback form the switches that commit a cell to divide.
