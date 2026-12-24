---
id: immunology/innate-immunity/complement-system
title: "The complement system"
summary: "A cascade of plasma proteins that coats microbes for phagocytosis, recruits immune cells and punches holes in microbial membranes."
prerequisites: [immunology/innate-immunity/innate-immune-system]
tags: [immunology, innate-immunity, complement, opsonisation, inflammation]
aliases: [sistema del complemento, complemento, cascata del complemento]
references:
  - title: "Complement System Part I – Molecular Mechanisms of Activation and Regulation"
    author: "N. S. Merle, S. E. Church, V. Fremeaux-Bacchi, L. T. Roumenina"
    url: "https://doi.org/10.3389/fimmu.2015.00262"
    license: "CC-BY-4.0"
    note: "Pathways, C3 tick-over, thioester lifetime and attachment efficiency, convertases and their half-life, amplification loop, membrane attack complex, regulators."
  - title: "Complement System Part II: Role in Immunity"
    author: "N. S. Merle, R. Noe, L. Halbwachs-Mecarelli, V. Fremeaux-Bacchi, L. T. Roumenina"
    url: "https://doi.org/10.3389/fimmu.2015.00257"
    license: "CC-BY-4.0"
    note: "Opsonisation, anaphylatoxins, which bacteria are lysed, infections in complement deficiency, clearance of dying cells and immune complexes, evasion, disease."
  - title: "An introduction to immunology and immunopathology"
    author: "J. S. Marshall, R. Warrington, W. Watson, H. L. Kim"
    url: "https://doi.org/10.1186/s13223-018-0278-1"
    license: "CC-BY-4.0"
    note: "Complement among the innate defences: opsonisation, recruitment of cells, clearance of dead cells and antibody complexes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
At the end of the nineteenth century it was found that fresh blood serum can kill bacteria, and that antibodies need help from another, heat-sensitive component of the serum to do it. That component "complements" the antibodies, hence the name. It is now known to be a system of more than 40 proteins, some dissolved in plasma and some on cell surfaces. The picture to keep in mind is a paint that is thrown at everything within reach and that, on any surface not specially protected, makes more of itself. Paint on a microbe tells phagocytes to eat it, splashes raise the alarm, and enough of it punctures the membrane. This page follows the main line of the cascade, its three effects, and the brakes that keep it off our own cells.

## The principle: a cascade of enzymes

The soluble complement proteins, made mostly in the liver, circulate in an inactive form. Many are the precursors of **proteases**, enzymes that cut other proteins. Once one is activated it cuts and activates many copies of the next, so a small trigger gives a large, fast response.

The names look worse than they are. Components carry a C and a number, given in order of discovery rather than of action. When a protein is cut, the smaller fragment is usually called *a* and the larger *b*: C3 gives C3a and C3b. The *b* fragment tends to stay on the surface; the *a* fragment drifts away as a signal.

Everything turns on **C3**, the most abundant component, at about 1 mg per mL of plasma (values vary between people and laboratories).

## Mechanism, step by step

1. **Trigger.** Three routes start the cascade. The **classical pathway** starts when C1 binds to antibodies attached to a surface. The **lectin pathway** starts when plasma proteins bind sugar patterns typical of microbes. The **alternative pathway** needs no recognition: a little C3 reacts with water all the time, a process called *tick-over*, and so continually tests every surface.
2. **C3 convertase.** All three routes assemble an enzyme complex, the **C3 convertase**, mostly on the surface concerned. It cuts C3 into C3a and C3b.
3. **Attachment.** Cutting exposes in C3b a reactive **thioester** bond, previously buried. Within a fraction of a millisecond it either forms a covalent bond with a hydroxyl or amino group on a nearby surface or is destroyed by water. C3b therefore lands only close to where it was made. About 10 % succeeds.
4. **Amplification.** Attached C3b binds factor B, which is cut by factor D. The result, C3bBb, is itself a C3 convertase and makes more C3b. This loop produces most of the C3b, even when another pathway supplied the first molecules.
5. **C5 convertase.** When further C3b joins a C3 convertase, the enzyme turns its preference to C5 and cuts it into C5a and C5b.
6. **Membrane attack complex.** C5b gathers C6, C7 and C8, which anchor in the membrane, and then up to 18 copies of C9, which form a ring: a pore about 10 nm wide. Water and ions flow through it, and the cell can burst.

![Flow chart of complement. Three triggers, classical (antibody on a surface), lectin (microbial sugars) and alternative (always ticking over), lead to the C3 convertase, which cuts C3. C3b sticks to the surface and, through a dashed amplification loop, builds more C3 convertase; it also helps to form the C5 convertase, which leads to C5b, C6, C7, C8 and up to 18 copies of C9: the membrane attack complex, a pore about 10 nm wide. C3a and C5a drift away as alarm signals. The three effects listed are opsonisation, inflammation and lysis.](../../../figures/immunology/innate-immunity/complement-cascade.svg)

## Three effects

- **Opsonisation.** To *opsonise* is to coat a target so that phagocytes take it up more readily. Neutrophils and macrophages carry receptors for C3b and for its breakdown product iC3b. A smooth bacterium that would slip away becomes easy to hold. For most microbes this is the most important effect.
- **Inflammation.** C3a and C5a are called **anaphylatoxins**. They make mast cells and basophils release histamine, which widens vessels and makes them leakier; C5a also attracts neutrophils and activates them. Plasma enzymes blunt both fragments rapidly, which keeps the alarm local.
- **Lysis.** The membrane attack complex kills some Gram-negative bacteria directly. Gram-positive bacteria resist it, because their thick cell wall keeps it from the membrane.

Complement also has quieter tasks. It marks dying cells for removal without inflammation, and helps to carry **immune complexes**, clumps of antigen and antibody, on red cells to the liver and spleen.

## Why our own cells survive

C3b attaches to nearly any surface, and self and microbe differ in what happens next. Human cells carry proteins that take the convertase apart (such as DAF, CD55), help to cut C3b into an inactive form (such as MCP, CD46), or block the assembly of C9 (CD59). From plasma, **factor H** binds to molecules typical of human cell surfaces, such as sialic acids, and helps **factor I** to inactivate C3b there. Most microbes lack these protections. The logic is unusual: complement does not so much recognise the enemy as attack whatever fails to show that it belongs.

Some pathogens exploit this by binding factor H to their own surface.

## Worked example: a loop with a threshold

The difference between fading and exploding can be put in one number. Let one convertase, during its life, cut $n$ molecules of C3; let a fraction $a$ of the C3b attach; and let a fraction $f$ of the attached C3b go on to form a new convertase before being inactivated. Each convertase is then followed by

$$
R = n\,a\,f
$$

new ones. Take $a = 0.1$, as above, and assume for illustration $n = 100$, so that $R = 10 f$.

- **Unprotected surface**, $f = 0.5$: $R = 5$. One convertase leads to 5, then 25, 125 and, after four rounds, $5^4 = 625$.
- **Protected surface**, $f = 0.05$: $R = 0.5$. The expected numbers are $1, 0.5, 0.25, \dots$, and the whole series adds up to $1/(1-0.5) = 2$. The spark goes out.

The threshold is $R = 1$, here $f = 0.1$. **Regulators need not stop every C3b; they need only keep $R$ below one.** A tenfold change in $f$ separates a harmless flicker from an avalanche.

How fast is a round? The alternative convertase C3bBb falls apart with a half-life of about 90 seconds, so its mean life is $90\unit{s}/\ln 2 \approx 130\unit{s}$. The protein **properdin** stabilises it 5 to 10 times, which raises $n$ and hence $R$. Rounds therefore follow one another within minutes, in keeping with an innate defence.

**Checks.** With no attachment ($a = 0$) or complete inactivation ($f = 0$), $R = 0$ and only the first convertase acts. Growth cannot go on for ever: C3 near the surface and free attachment sites run out, so the model describes only the beginning.

## When complement is lacking or excessive

Rare inherited deficiencies show what each part does. People who lack C5 to C9 or properdin are prone to repeated infections with *Neisseria*, including meningitis: against these Gram-negative bacteria lysis is hard to replace. Lack of early classical components is associated with systemic lupus erythematosus, probably in part because dying cells and immune complexes are cleared badly.

Too little restraint also does harm. Faulty regulation of the alternative pathway contributes to atypical haemolytic uraemic syndrome, in which small vessels, above all in the kidney, are damaged, and to C3 glomerulopathy. A common variant of factor H is associated with a higher risk of age-related macular degeneration. An association in a population does not mean that a person who carries the variant will develop the disease.

## Common misconceptions and limits

- **"Complement needs antibodies."** Only the classical pathway typically does. The lectin and alternative pathways work at the first encounter with a microbe.
- **"Its main job is to punch holes."** Coating and signalling matter for many more microbes than lysis.
- **"The three pathways are three systems."** They are three entrances to one building, meeting at C3.
- **"Anaphylatoxins cause anaphylaxis."** The name recalls early experiments. Allergic anaphylaxis is triggered mainly by a different route, through IgE on mast cells.
- **"The cascade is a straight line."** The amplification loop makes it a circuit with feedback, which is why regulators are indispensable.

## Place in the wiki

This page expands one component of [the innate immune system](innate-immune-system.md). *Complement activation pathways* gives the proteins of each route and their regulators in detail. *Phagocytosis* continues from opsonisation, and *Acute inflammation* from the anaphylatoxins. *Antibodies* explains which classes trigger the classical pathway, and *Antibody-mediated and immune complex hypersensitivity* shows complement injuring the host's own tissue.
