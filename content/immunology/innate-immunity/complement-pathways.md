---
id: immunology/innate-immunity/complement-pathways
title: "Complement activation pathways"
summary: "The classical, lectin and alternative pathways that start the complement cascade, and the regulators that protect host cells."
prerequisites: [immunology/innate-immunity/complement-system, immunology/adaptive-immunity/antibodies]
tags: [immunology, complement, classical-pathway, alternative-pathway, regulation]
aliases: [vie di attivazione del complemento, via classica, via alternativa]
references:
  - title: "Complement System Part I – Molecular Mechanisms of Activation and Regulation"
    author: "N. S. Merle, S. E. Church, V. Fremeaux-Bacchi, L. T. Roumenina"
    url: "https://doi.org/10.3389/fimmu.2015.00262"
    license: "CC-BY-4.0"
    note: "Proteins, convertases, C1 yields (35 C4, 4 C2), 60 nm range, 90 s half-life, properdin, all regulators, C1 inhibitor deficiency."
  - title: "Complement System Part II: Role in Immunity"
    author: "N. S. Merle, R. Noe, L. Halbwachs-Mecarelli, V. Fremeaux-Bacchi, L. T. Roumenina"
    url: "https://doi.org/10.3389/fimmu.2015.00257"
    license: "CC-BY-4.0"
    note: "Convergence at C3, anaphylatoxins, CR1 on red cells, C1q deficiency and lupus, CD55 and CD59 in paroxysmal nocturnal haemoglobinuria."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
[The complement system](complement-system.md) has three doors and one hall. This page is about the doors: how each is opened, which proteins stand behind it, and who closes it again. The three pathways differ in what they recognise. All of them end by building an enzyme that cuts C3, and from there the route is common.

There is a practical reason to know the proteins by name. Rare inherited defects, autoantibodies and several drugs act on single components. Their effects make sense only if one knows whether the component belongs to one door or to the hall.

## The common plan

Each pathway goes through the same three acts.

1. **Recognition.** A molecule binds to a surface, at several points at once.
2. **Activation of a protease.** Binding changes the shape of the complex and switches on an enzyme.
3. **Assembly of a C3 convertase.** Two fragments join on the surface and form the enzyme that cuts C3 into C3a and C3b.

| | Classical | Lectin | Alternative |
|---|---|---|---|
| Recognises | IgM or grouped IgG; also C-reactive protein, dying cells, some microbes directly | patterns of sugars and acetyl groups | nothing specific; needs a surface without protection |
| Recognition molecule | C1q | mannose-binding lectin (MBL) and other collectins, ficolins | none; properdin can help |
| Proteases | C1r, C1s | MASP-1, MASP-2 | factor D |
| C3 convertase | C4b2a | C4b2a | C3bBb |
| C5 convertase | C4b2aC3b | C4b2aC3b | C3bBbC3b |

## The classical pathway

**C1q** looks like a bunch of six tulips. Each flower can hold the stem of an [antibody](../adaptive-immunity/antibodies.md), but weakly, so that several must bind together. One IgM is enough once it has bound its antigen, because binding bends it and exposes the sites. IgG molecules have to stand close to one another. Rings of six on the surface fit C1q best.

Attached to the stalks of C1q are two copies each of the proteases **C1r** and **C1s**.

1. Binding strains the stalks, and C1r activates itself.
2. C1r cuts and activates C1s.
3. C1s cuts **C4**. The large fragment C4b has a reactive thioester bond, like C3b, and attaches to the surface nearby.
4. C4b binds **C2**, and C1s cuts that too. The fragment C2a, which carries the enzyme, stays.
5. **C4b2a** is the C3 convertase.

Older and newer texts disagree on the letters for C2. Some now call the large fragment C2b, by analogy with the other components, and then write C4b2b for the same enzyme.

## The lectin pathway

**MBL** and the **ficolins** resemble C1q in shape but bind sugars or acetyl groups that are frequent on microbes and rare on our own surfaces. They carry the proteases **MASP-1** and **MASP-2**. Most MBL molecules carry only one kind, so that two neighbouring complexes are needed: MASP-1 of one activates MASP-2 of the other. MASP-2 then cuts C4, both enzymes can cut C2, and the result is the same C4b2a. This pathway does not wait for antibodies.

## The alternative pathway

This pathway never stops. The thioester in C3 is slowly attacked by water, which gives **C3(H₂O)**, a molecule that behaves like C3b. It binds **factor B**; **factor D** cuts B; and C3(H₂O)Bb, a convertase in solution, makes a little C3b. A fresh C3b keeps its power to attach for some tens of microseconds and therefore lands within about 60 nm of its birthplace. On an unprotected surface it binds factor B in turn, factor D cuts, and **C3bBb** is formed. **Properdin** holds this enzyme together.

Since C3b from *any* pathway can start C3bBb, the alternative pathway is also the **amplification loop** of the other two. During recognition of a microbe it can account for more than 80 % of the terminal complement activity.

![Flow chart. Classical pathway: C1q, C1r and C1s on antibody. Lectin pathway: MBL or ficolin with MASP-1 and MASP-2. Both cut C4 and C2 and form the convertase C4b2a. Alternative pathway: C3 with water and factor B, cut by factor D, form a fluid convertase, then C3bBb, stabilised by properdin. All cut C3 into C3a and C3b; a dashed loop leads from C3b back to C3bBb. C5 convertases follow, then the membrane attack complex. Regulators in red: C1 inhibitor on both first steps; DAF, CR1 and C4BP on C4b2a; DAF, CR1 and factor H on C3bBb; factor I with cofactors cuts C4b and C3b; CD59 blocks C9.](../../../figures/immunology/innate-immunity/complement-activation-pathways.svg)

## Regulators: three ways to say no

**Stop the start.** **C1 inhibitor** binds the active sites of C1r, C1s and the MASPs and pulls C1 apart.

**Take the convertase apart.** **DAF** (CD55) and **CR1** on cells, **C4BP** in plasma for C4b2a, and **factor H** for C3bBb make the enzyme fall to pieces.

**Destroy the foundation.** **Factor I** cuts C3b and C4b for good, but only when a helper, a *cofactor*, holds them. **MCP** (CD46) and CR1 help with both; factor H helps with C3b, C4BP with C4b. The product **iC3b** can no longer bind factor B, so the loop is broken. Phagocytes still recognise it, and a surface may lose its loop but keep its mark.

After C5 has been cut, **CD59** prevents C9 from completing the pore in human cells.

Factor H decides where all this happens. It binds sialic acids and similar negative chains, which are plentiful on human cells and missing from many microbes.

## Worked example: from one C1 to many C3b

**The yield of one C1.** It has been estimated that an active C1 cuts about 35 molecules of C4 in its lifetime, but only 4 of C2, because C2 is 20 to 30 times scarcer. A convertase needs one of each, so one C1 makes at most 4 convertases, and $35 - 4 = 31$ C4b, or 89 %, remain without a partner. They are not wasted, since C4b is itself a weak mark for phagocytes. The scarce partner, C2, sets the limit.

**The lifetime of a convertase.** C3bBb decays with a half-life of about 90 s. After 5 minutes the surviving share is

$$
2^{-300/90} = 0.10 .
$$

Properdin stabilises it 5 to 10 times. The half-life becomes 450 to 900 s, and the shares become $2^{-0.67} = 0.63$ and $2^{-0.33} = 0.79$. The mean lifetime is the half-life divided by $\ln 2$: 130 s alone, 650 to 1300 s with properdin. If an enzyme cut one C3 per second, an invented rate, it would cut about 130 or 650 to 1300 molecules.

**Limiting cases.** If the half-life goes to zero, as DAF and factor H attempt, no C3 is cut however many convertases are formed. If C2 is absent, the classical and lectin pathways of this scheme stop at C4b, while the alternative pathway goes on.

## Reading defects through the scheme

- **C1 inhibitor.** Its deficiency causes **hereditary angioedema**, recurrent swelling of skin and mucosa. The culprit is mainly bradykinin, because the same inhibitor restrains the enzymes that release it. The inhibitor belongs to two systems, and the symptoms come from the other one.
- **C1q, C1r, C1s, C4.** Lack is rare and strongly associated with lupus. Over 90 % of people with two defective copies of a C1q gene develop lupus-like disease.
- **CD55 and CD59.** In *paroxysmal nocturnal haemoglobinuria* a clone of blood cells lacks both, and red cells are lysed by the person's own complement.
- **Factor H, factor I, MCP.** Faults leave the alternative pathway under-restrained and contribute to atypical haemolytic uraemic syndrome.

The scheme also suggests what consumption should look like. The classical and lectin pathways use up C4 as well as C3; the alternative pathway does not cut C4. Low values can also come from reduced production, so the pattern is a hint and not a diagnosis.

## Misconceptions and limits

- *"Classical means first or most important."* It was discovered first. In evolution and in an infection without antibodies it may well come last.
- *"The classical pathway always needs antibodies."* C1q also binds C-reactive protein, dying cells and some bacteria.
- *"The alternative pathway recognises microbes."* It tests every surface; the regulators make the distinction.
- *"All antibodies activate it."* IgM, IgG1 and IgG3 do so well, IgG4 hardly at all, and the class IgE does not.
- **Limits.** The fluxes above come from purified proteins. How C1 is arranged on a real surface, and the structure of the C5 convertases, were still being worked out when the review used here was written.

## Place in the wiki

This page fills in the entrance of [the complement system](complement-system.md). *Antibody-mediated and immune complex hypersensitivity* shows the classical pathway turned against the body's own tissue. *Hypersensitivity* places that damage among the four types.
