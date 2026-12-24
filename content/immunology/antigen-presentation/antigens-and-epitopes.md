---
id: immunology/antigen-presentation/antigens-and-epitopes
title: "Antigens and epitopes"
summary: "What makes a molecule an antigen, the parts of it (epitopes) that receptors bind, and the difference between antigenicity and immunogenicity."
prerequisites: [immunology/innate-immunity/innate-immune-system]
tags: [immunology, antigen, epitope, adaptive-immunity, hapten]
aliases: [antigeni ed epitopi, determinante antigenico, immunogenicità]
references:
  - title: "Fundamentals and Methods for T- and B-Cell Epitope Prediction"
    author: "J. L. Sanchez-Trincado, M. Gomez-Perosanz, P. A. Reche"
    url: "https://doi.org/10.1155/2017/2680160"
    license: "CC-BY-4.0"
    note: "Linear and conformational B cell epitopes (about 90 % conformational), peptide lengths for MHC class I and II, MHC binding as the most selective step."
  - title: "Antigen"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Antigen"
    license: "CC-BY-SA-4.0"
    note: "Definitions of antigen, immunogen, hapten, epitope, paratope, tolerogen and T-independent antigen; autoantigens and neoantigens; origin of the word."
  - title: "Opioid-Based Haptens: Development of Immunotherapy"
    author: "S. Hosztafi, A. R. Galambos, I. Köteles, D. Á. Karádi, S. Fürst, M. Al-Khrasani"
    url: "https://doi.org/10.3390/ijms25147781"
    license: "CC-BY-4.0"
    note: "Morphine and related small molecules as haptens; carrier proteins, accessible lysines of bovine serum albumin, effect of attachment point on specificity."
  - title: "An introduction to immunology and immunopathology"
    author: "J. S. Marshall, R. Warrington, W. Watson, H. L. Kim"
    url: "https://doi.org/10.1186/s13223-018-0278-1"
    license: "CC-BY-4.0"
    note: "Exogenous and endogenous antigen, MHC class I with CD8 T cells and class II with CD4 T cells, B cells binding antigen without presentation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An antibody does not recognise a virus the way we recognise a face. It touches one small patch on the surface, a few nanometres across, and is indifferent to the rest. The whole molecule that carries the patch is an **antigen**; the patch itself is an **epitope**. The picture to keep in mind is a large, irregular object covered with many possible handles, where each lymphocyte has a grip that fits one of them. This page explains what counts as an antigen, how B cells and T cells see different handles on the same object, and why being recognisable is not the same as provoking a response.

## Definitions

- An **antigen** is a molecule, or part of one, that can be bound specifically by an antibody or by the receptor of a B or T cell. Proteins and polysaccharides are the commonest; lipids and nucleic acids can be antigens too.
- An **epitope**, or antigenic determinant, is the part actually contacted by the receptor. The matching part of the antibody is the **paratope**.
- An **immunogen** is an antigen that, in given circumstances, provokes an adaptive immune response.
- A **hapten** is a small molecule that antibodies can bind but that provokes no response by itself, only when attached to a larger **carrier**.

Two properties follow. **Antigenicity** is the ability to be bound. **Immunogenicity** is the ability to provoke a response. Every immunogen is an antigen, but not every antigen is an immunogen.

"Antigen" does not mean "foreign" either. The body's own molecules can be bound by receptors, and are then called **autoantigens**. That they normally provoke no harmful response is the achievement of *tolerance*, not a property of the molecules.

## What a B cell sees: surfaces

The receptor of a B cell, and the antibody it later secretes, bind antigen directly, in its natural state and without help from another cell. Only what is exposed on the surface can be reached. There are two kinds of epitope:

- a **linear** (continuous) epitope is a stretch of neighbouring residues along the chain;
- a **conformational** (discontinuous) epitope is made of residues that lie far apart along the chain but are brought together by folding.

About 90 % of B cell epitopes are estimated to be conformational. The distinction has a practical consequence. Heat or detergent unfolds a protein; the chain is intact, but the patch assembled by folding is gone. An antibody against a linear epitope may still bind, while one against a conformational epitope does not. A laboratory test on denatured protein can therefore miss antibodies that bind perfectly well in the body.

![Left, a folded protein drawn as a chain of beads: one antibody binds three red squares that folding has brought together (conformational epitope), another binds three neighbouring blue circles (linear epitope); one arm of each antibody makes the contact. Right, the same chain unfolded: the red squares are far apart and their antibody no longer binds, while the antibody to the blue circles still does. Below, what a T cell sees: a short peptide lying in the groove of an MHC molecule on a cell surface.](../../../figures/immunology/antigen-presentation/linear-and-conformational-epitopes.svg)

## What a T cell sees: fragments on display

The typical T cell receptor does not bind free antigen. It binds a short **peptide** held in the groove of an **MHC molecule** on the surface of another cell. The path from protein to T cell epitope has several steps, each of which can fail:

1. **Cutting.** The protein is broken into peptides inside a cell.
2. **Loading.** Some peptides bind an MHC molecule. Class I molecules, whose groove is closed at the ends, mostly take 8 to 11 residues, most often 9. Class II molecules, open at the ends, take longer ones, about 9 to 22, of which a core of 9 sits in the groove.
3. **Display.** The complex reaches the cell surface.
4. **Recognition.** A T cell whose receptor fits the peptide together with the MHC molecule binds it.

As a rule, peptides from proteins made inside the cell, such as those of a virus, appear on class I and are seen by CD8 T cells; peptides from material taken up from outside appear on class II and are seen by CD4 T cells. Loading is the most selective step. MHC genes differ greatly between people, so the same protein yields different T cell epitopes in different people.

Because the protein is cut first, T cell epitopes are linear and may come from its hidden interior.

## What makes an antigen immunogenic

Binding is only the start. Several conditions decide whether a response follows.

- **Difference from self.** Lymphocytes that react strongly to the body's own molecules are largely removed or restrained.
- **Size and chemistry.** Large, complex molecules offer many epitopes, and proteins also supply peptides for T cells. A small molecule or a simple repeating polymer may not.
- **T cell help.** Most antibody responses to proteins need help from CD4 T cells that recognise peptides from the same antigen. Some polysaccharides with many repeated epitopes can stimulate B cells without it; they are called **T-independent** antigens.
- **A danger signal.** A lymphocyte needs *second signals* besides its antigen, and these come from [the innate immune system](../innate-immunity/innate-immune-system.md) when it detects microbes or damage. A purified protein may provoke little unless an **adjuvant**, a substance that enhances the response, is added.

Immunogenicity is thus a relation between a molecule, a host and a context, not a fixed property of the molecule.

## Worked example 1: the hapten effect

Morphine has a molar mass of about 285 g/mol; an antibody has one of about 150 000 g/mol. Morphine alone is not immunogenic. It is too small to supply a peptide for T cells or to link several B cell receptors together. Attached to a protein, it provokes antibodies that then bind free morphine as well.

Bovine serum albumin, a common carrier, has a mass of about 66 kDa and some 30 to 35 lysine side chains accessible for coupling. If 30 carry one morphine each, the added mass, ignoring the linkers, is

$$
30 \times 285\unit{Da} = 8\,550\unit{Da} \approx 8.6\unit{kDa},
$$

about 13 % of the carrier's mass. The hapten remains a minor part by weight, but it is now displayed thirty times on one particle.

The mechanism has two halves. A B cell whose receptor fits morphine binds the conjugate and takes it in whole. It cuts up the *carrier* and shows the carrier's peptides on MHC class II. A CD4 T cell specific for a carrier peptide then helps that B cell. **B cell and T cell recognise different epitopes, but these must be physically linked**, or the help would go to the wrong cell. The same logic underlies vaccines in which a bacterial polysaccharide is joined to a protein.

## Worked example 2: how many T cell epitopes can a protein hold?

A chain of $L$ residues contains $L - n + 1$ overlapping peptides of length $n$, since the first residue of the peptide can be any from 1 to $L - n + 1$. For $L = 300$ and $n = 9$ this is 292 peptides. Suppose, for illustration, that a given class I molecule binds 2 % of them: about 6 candidates remain, and not all will be produced and recognised.

Compare this with what could exist. Twenty amino acids in nine positions allow $20^9 = 5.1\times10^{11}$ sequences. A 9-residue peptide from a virus is therefore unlikely to occur in any one unrelated protein by chance, which is why such a short fragment can serve as a label.

**Checks.** With $n = L$ the formula gives one peptide, the chain itself; with $n = 1$ it gives $L$. Six candidates per MHC type also show why carrying several different MHC molecules is useful: a protein may offer nothing to one of them.

## Common misconceptions and limits

- **"One antigen, one antibody."** A protein carries many epitopes and usually provokes a mixture of antibodies, called *polyclonal*.
- **"One epitope belongs to one antigen."** Different antigens may share similar epitopes, and an antibody then binds both. This is **cross-reactivity**.
- **"The name says it generates antibodies."** That is the origin of the word, but T cell antigens may provoke no antibody, and haptens provoke none alone.
- **"Epitopes are fixed features of a protein."** An epitope is defined by a receptor that binds it. The surface has no labels; predictions from sequence or structure are useful but imperfect, especially for conformational epitopes.
- **"T cells see only peptides."** This holds for most T cells, but some minority populations recognise lipids or small metabolites on other presenting molecules.

## Place in the wiki

*MHC molecules* and *Antigen processing and presentation* explain the four steps from protein to displayed peptide. *Antibodies* describes the paratope, and *Clonal selection* how the cells that fit are chosen. *Types of vaccines* and *Hypersensitivity* use the hapten and carrier idea, and *Antigenic drift and antigenic shift* shows how a virus escapes by altering its epitopes.
