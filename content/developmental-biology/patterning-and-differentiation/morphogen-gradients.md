---
id: developmental-biology/patterning-and-differentiation/morphogen-gradients
title: "Morphogen gradients"
summary: "Molecules that tell cells their position by their concentration: the exponential profile, its length scale and its precision."
prerequisites: [developmental-biology/patterning-and-differentiation/cell-differentiation, differential-equations/partial-differential-equations/heat-equation]
tags: [developmental-biology, morphogen, positional-information, reaction-diffusion, bicoid]
aliases: [gradienti di morfogeno, morfogeni, informazione posizionale]
references:
  - title: "Messages Do Diffuse Faster than Messengers: Reconciling Disparate Estimates of the Morphogen Bicoid Diffusion Coefficient"
    author: "Lorena Sigaut, John E. Pearson, Alejandro Colman-Lerner, Silvina Ponce Dawson"
    url: "https://doi.org/10.1371/journal.pcbi.1003629"
    license: "CC-BY-4.0"
    note: "Synthesis-diffusion-degradation model, exponential Bicoid profile, tenfold gap between FRAP and FCS diffusion coefficients and its explanation by binding."
  - title: "Mutual Repression Enhances the Steepness and Precision of Gene Expression Boundaries"
    author: "Thomas R. Sokolowski, Thorsten Erdmann, Pieter Rein ten Wolde"
    url: "https://doi.org/10.1371/journal.pcbi.1002654"
    license: "CC-BY-4.0"
    note: "Bicoid activates hunchback cooperatively; spatial averaging and mutual repression of gap genes sharpen boundaries and buffer changes in morphogen level."
  - title: "A Precise Bicoid Gradient Is Nonessential during Cycles 11-13 for Precise Patterning in the Drosophila Blastoderm"
    author: "Elena M. Lucchetta, Meghan E. Vincent, Rustem F. Ismagilov"
    url: "https://doi.org/10.1371/journal.pone.0003651"
    license: "CC-BY-4.0"
    note: "Bicoid gradient normally reproducible to within 10%; when disturbed by a temperature step, Even-skipped patterning stayed precise."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cells in a young embryo often have the same genes and similar histories, yet must do different things in different places. One way to tell them where they are is to release a substance at one end of the tissue. It spreads and is destroyed on the way, so its concentration falls with distance, and a cell that measures the concentration learns roughly how far it is from the source. A substance that works in this way is a **morphogen**.

## What counts as a morphogen

A morphogen satisfies two conditions. It forms a graded distribution across a field of cells, and it acts on those cells directly, producing at least two different responses at different concentrations. A signal that merely switches one fate on, or that triggers a relay of other signals, does not meet the second condition.

A classic example is **Bicoid**, a transcription factor of the fruit fly *Drosophila*. Its messenger RNA is concentrated at the anterior end of the egg. The protein made there spreads towards the posterior, and it activates target genes such as *hunchback* according to its concentration. The early fly embryo is a syncytium, many nuclei in one cytoplasm, so a transcription factor can move from nucleus to nucleus. In tissues divided into cells, morphogens are usually secreted proteins, such as Sonic hedgehog or members of the BMP and Wnt families, detected by receptors.

## The equation: spreading and loss

The simplest description is the synthesis-diffusion-degradation model. Let $C(x,t)$ be the concentration, in molecules per unit volume, at distance $x$ from the source. Diffusion alone gives the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md). Add removal at a rate proportional to concentration:

$$
\frac{\partial C}{\partial t} = D\,\frac{\partial^2 C}{\partial x^2} - kC .
$$

Here $D$ is the effective diffusion coefficient, in $\mathrm{\mu m^2/s}$, and $k$ is the removal rate, in $\mathrm{s^{-1}}$. The mean lifetime of a molecule is $\tau = 1/k$. The source supplies a flux $j$, in molecules per unit area and time, at $x=0$:

$$
-D\,\frac{\partial C}{\partial x}\bigg|_{x=0} = j .
$$

In the **steady state** the time derivative vanishes, and

$$
\frac{\dd^2 C}{\dd x^2} = \frac{k}{D}\,C = \frac{C}{\lambda^2},
\qquad \lambda = \sqrt{\frac{D}{k}} = \sqrt{D\tau}.
$$

The general solution is $C = A e^{-x/\lambda} + B e^{x/\lambda}$. In a tissue much longer than $\lambda$ the concentration must stay finite far away, so $B = 0$. The source condition gives $DA/\lambda = j$, hence

$$
C(x) = C_0\,e^{-x/\lambda}, \qquad C_0 = \frac{j\lambda}{D} = \frac{j}{\sqrt{Dk}} .
$$

The **decay length** $\lambda$ is the distance over which the concentration falls by a factor $e$. It is about how far a molecule diffuses before it is destroyed. It depends on $D$ and $k$ only: a stronger source raises the whole curve without stretching it.

Without degradation there is no such steady profile. With $k=0$ and a constant source in a long tissue, the substance simply keeps accumulating. Loss is what gives the gradient a shape and a length.

## Reading the gradient with thresholds

Suppose that a gene is on where $C$ exceeds a threshold $C_1$. The boundary of its domain lies where $C(x_1) = C_1$:

$$
x_1 = \lambda \ln\frac{C_0}{C_1}.
$$

Two genes with different thresholds divide the tissue into three regions: both on, one on, none on. In the case of a transcription factor, the threshold depends in part on the number and affinity of its binding sites near the gene. Cooperative binding makes the switch steeper.

## Worked example: a tissue fed from one end

Take illustrative values $D = 4\unit{\mu m^2/s}$ and $\tau = 40\unit{min} = 2400\unit{s}$. Then

$$
\lambda = \sqrt{4 \times 2400}\unit{\mu m} = 98\unit{\mu m}.
$$

A gene with threshold $0.40\,C_0$ has its boundary at $98 \ln 2.5 = 90\unit{\mu m}$; one with threshold $0.15\,C_0$ has it at $98\ln 6.67 = 186\unit{\mu m}$.

Now halve the source, as might happen if one of two gene copies is lost. Every boundary moves towards the source by the same distance,

$$
\Delta x = \lambda \ln 2 = 68\unit{\mu m}.
$$

This is a test of the model: changing the dose should shift boundaries by $\lambda$ times the logarithm of the dose ratio, wherever they are. A real boundary that moves less is receiving other information too.

![Left: the steady gradient for a normal source (solid) and a half source (dashed). Dots mark where each curve crosses the two thresholds; halving the source shifts both boundaries towards the source by the same 68 µm. Right: the profile at 10, 40 and 120 minutes after the source is switched on. It is close to the steady curve near the source first and far away later.](../../../figures/developmental-biology/patterning-and-differentiation/morphogen-gradient-thresholds.svg)

## How long the gradient takes to form

Solving the time-dependent equation, with no morphogen at $t=0$, shows that the mean time to approach the steady value at distance $x$ is

$$
t(x) = \frac{\tau}{2}\left(1 + \frac{x}{\lambda}\right).
$$

At the source this is $20\unit{min}$ in the example, and at $x = 300\unit{\mu m}$ it is $81\unit{min}$. The figure agrees: after 40 minutes the concentration at the source is 84 per cent of its final value, but at $300\unit{\mu m}$ only 15 per cent. A cell far away may have to choose its fate before the profile is steady.

The formula also explains a trade-off. For given $D$, a longer gradient needs a longer lifetime, since $\tau = \lambda^2/D$, and so more time to form. Doubling the length costs four times the lifetime.

## How precise can position be?

A small error $\delta C$ in the measured concentration becomes an error in position. Differentiating $C = C_0e^{-x/\lambda}$ gives $\lvert\dd C/\dd x\rvert = C/\lambda$, so

$$
\delta x = \frac{\delta C}{\lvert \dd C/\dd x\rvert} = \lambda\,\frac{\delta C}{C}.
$$

With $\lambda = 98\unit{\mu m}$, a 10 per cent error in $C$ gives $\delta x = 9.8\unit{\mu m}$, about one cell diameter in many tissues. The same relative error costs the same distance everywhere. However, the relative error itself usually grows far from the source, because few molecules are present.

Counting sets a basic limit. Molecules reach a detector of size $a$ at a rate of order $DaC$. In a time $T$ about $N = DaCT$ independent arrivals occur, and random counting gives

$$
\frac{\delta C}{C} \sim \frac{1}{\sqrt{DaCT}},
$$

up to a numerical factor of order one. Take $a = 3\unit{nm}$, the size of a binding site, and $C = 5$ molecules per $\mathrm{\mu m^3}$. Then $DaC = 4\times0.003\times5 = 0.06\unit{s^{-1}}$. An error of 10 per cent needs $N = 100$ arrivals, thus about $1700\unit{s}$, or 28 minutes. One site read for a few minutes is not enough. Embryos can do better by averaging over time, over several sites and over neighbouring nuclei. Mutual repression between target genes then sharpens the boundary and makes it less sensitive to changes in the morphogen level.

## Check: a tissue of finite length

If the far end at $x=L$ lets nothing through, the exact steady solution is

$$
C(x) = \frac{j\lambda}{D}\,\frac{\cosh[(L-x)/\lambda]}{\sinh(L/\lambda)} .
$$

For $L \gg \lambda$ it returns to the exponential, except near the wall, where the concentration is about twice the simple estimate. With $L = 500\unit{\mu m}$, the correction at mid-length is only 0.6 per cent. In the opposite limit, $L \ll \lambda$, the concentration is nearly uniform at $j/(kL)$ and carries little information about position.

## Common mistakes and limits

- **"A stronger source makes a longer gradient."** In the linear model it raises $C_0$ and moves the boundaries, but $\lambda$ is unchanged.
- **$D$ is not one number.** For Bicoid, two optical methods gave values about ten times apart. A molecule that binds and unbinds has more than one effective diffusion coefficient: the spreading of labelled molecules and the relaxation of concentration differ.
- **Exponential shape does not prove the mechanism.** A graded messenger RNA, transport by cells, or non-linear degradation can also produce decaying profiles.
- **Cells do not read one static number.** Many respond to the duration of the signal, and their targets regulate each other. When a temperature step strongly disturbed the Bicoid gradient during part of early development, a later pattern of stripes still formed precisely.
- **The profile does not scale by itself.** Here $\lambda$ does not depend on $L$, so a larger embryo would not have proportionally larger regions unless $D$ or $k$ changed with size. A stronger source alone shifts every boundary by the same distance, not in proportion.

## Connections

The page combines the diffusion of the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) with the switches of [cell differentiation](cell-differentiation.md): the gradient supplies a graded input, and the gene network turns it into stable, distinct fates. *Segmentation in Drosophila* follows the Bicoid signal through the successive layers of genes. *Turing patterns* shows how two diffusing substances can create a pattern without a localised source.
