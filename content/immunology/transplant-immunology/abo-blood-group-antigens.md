---
id: immunology/transplant-immunology/abo-blood-group-antigens
title: "ABO and Rh blood group antigens"
summary: "Red cell surface antigens and the natural antibodies against them that make blood compatibility necessary in transfusion."
prerequisites: [immunology/adaptive-immunity/antibodies]
tags: [immunology, blood-groups, transfusion, abo, rh, haemolysis]
aliases: [gruppi sanguigni AB0, sistema AB0 e fattore Rh, antigeni dei gruppi sanguigni]
references:
  - title: "Initiation and Regulation of Complement during Hemolytic Transfusion Reactions"
    author: "S. R. Stowell, A. M. Winkler, C. L. Maier, C. M. Arthur, N. H. Smith, K. R. Girard-Pierce, R. D. Cummings, J. C. Zimring, J. E. Hendrickson"
    url: "https://doi.org/10.1155/2012/307093"
    license: "CC-BY-3.0"
    note: "ABO and D antigens per red cell, IgM and IgG binding of C1q, 20 to 30 nm limit, complement in ABO but not in D haemolysis, Landsteiner."
  - title: "ABO blood group system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/ABO_blood_group_system"
    license: "CC-BY-SA-4.0"
    note: "Gene on chromosome 9, inheritance, A subgroups, Bombay phenotype, IgM and IgG antibodies, history."
  - title: "Rh blood group system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rh_blood_group_system"
    license: "CC-BY-SA-4.0"
    note: "RHD and RHCE genes, D-negative types and their frequency, IgG anti-D, haemolytic disease and its prevention, history."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most antibodies appear after a meeting with the enemy. Blood groups hold a surprise: a person of group A who has never received blood, and has never been pregnant, already carries antibodies that attack red cells of group B. A first transfusion of the wrong blood can therefore be met at once, by weapons that were ready before it came. The Rh system behaves in the ordinary way: its antibodies come only after exposure.

## ABO: antigens made of sugar

Red cells are covered with chains of sugars attached to proteins and lipids. In nearly everyone some of these chains end in the same structure, the **H antigen**, in which an enzyme has added the sugar fucose. The gene *ABO*, on the long arm of chromosome 9, encodes a further enzyme, which may add one more sugar to H:

- the **A** version adds N-acetylgalactosamine, giving the **A antigen**;
- the **B** version adds galactose, giving the **B antigen**;
- the usual **O** versions encode an enzyme that does not work, so H stays as it is.

The antigen is thus not the direct product of the gene. The gene makes a tool, and the tool makes the antigen. In the commonest O version the loss of a single base shifts the reading frame and cuts the protein short.

Everyone has two copies of the gene. A and B are **codominant**, O is recessive to both, as in the examples of [Mendelian inheritance](../../pathology/genetic-and-developmental-disease/mendelian-disorders.md). Group A may be *AA* or *AO*. A parent of type *AO* and a parent of type *BO* can have children of all four groups, each with probability 1/4.

## The antibodies that are already there

The rule was found by Karl Landsteiner: the plasma contains antibodies against whichever of A and B the person's own red cells *lack*.

| Group | Antigens on red cells | Antibodies in plasma |
|---|---|---|
| O | H only | anti-A and anti-B |
| A | A | anti-B |
| B | B | anti-A |
| AB | A and B | neither |

The antibodies that would harm the person are absent because of tolerance: B cells that bind the body's own sugars are restrained.

Why are the others active without a transfusion? A newborn makes hardly any of these antibodies; they become detectable at around 4 to 6 months of age. The usual explanation is that bacteria of the gut and components of food carry similar sugars, and that antibodies made against these cross-react. Experiments on animals raised without germs suggest that this is not the whole story, and the origin is still debated. They are called **natural** because no exposure to foreign blood is needed.

Most are [IgM](../adaptive-immunity/antibodies.md), but IgG occurs as well, in larger amounts in people of group O.

![Top: sugar chains on the red cell membrane. The H antigen of group O ends in galactose with fucose attached; the A antigen has an additional N-acetylgalactosamine, the B antigen an additional galactose. Bottom left: grid of recipients and donor red cells. Group O cells can be given to O, A, B and AB; A cells to A and AB; B cells to B and AB; AB cells to AB only. Bottom right, at the same scale: A or B antigens lie about 12 nm apart, with many inside a dashed circle of 30 nm radius; D antigens lie about 84 nm apart, with no second one inside the circle.](../../../figures/immunology/transplant-immunology/abo-antigens-and-compatibility.svg)

## Who can receive what

For **red cells**, the question is whether the recipient's antibodies meet their antigen on the donor's cells. Cells of group O carry neither A nor B, so ABO antibodies of the usual kinds do not bind them. A person of group AB has neither antibody, and accepts cells of any ABO group.

For **plasma** the logic is reversed, because now antibodies are being given. Plasma of group AB contains neither anti-A nor anti-B; plasma of group O contains both.

The compatibility table concerns ABO alone. Before a transfusion, laboratories determine the ABO and D types, look for other antibodies, and check the recipient against the donor unit, by mixing plasma with cells or through a validated computer check.

## What happens in an ABO mismatch

1. Anti-A or anti-B in the recipient's plasma binds the transfused cells.
2. A single IgM, once attached, can hold C1, the first component of complement.
3. The complement cascade runs to its end and builds pores. The cells burst inside the vessels: **intravascular haemolysis**.
4. Haemoglobin, complement fragments and cytokines spread through the blood. Shock, kidney failure and widespread clotting may follow, and the reaction can be fatal.

ABO antigens are present on the lining of blood vessels too, so the same antibodies can destroy a transplanted organ, as the page on *graft rejection* explains.

## Rh: the D antigen

The **Rh system** consists of proteins that cross the membrane, not of sugars. Two neighbouring genes on chromosome 1 matter most. *RHD* encodes the protein that carries the **D antigen**; *RHCE* encodes a similar one that carries C or c and E or e. "Rh positive" means that D is present. Many D-negative people lack the *RHD* gene altogether; others have a version that gives no detectable D.

About 6 % of people in the world are D-negative, with great differences: around 15 to 17 % in the United States and Britain, below 1 % in China and Japan.

**Anti-D is not natural.** A D-negative person makes it only after D-positive cells have entered the blood, through transfusion or pregnancy. It is then mostly IgG, after a normal response with T cell help and memory.

**Haemolytic disease of the fetus and newborn.** During pregnancy, and above all at birth, some fetal red cells can pass into the mother. If she is D-negative and the child D-positive, she may form anti-D. The first child is usually born before this matters. In a later pregnancy with a D-positive child, her IgG crosses the placenta and coats the fetal red cells, which are destroyed. Anti-A and anti-B cause trouble less often, and usually milder, because IgM does not cross; but mothers of group O can have enough IgG to affect a child of group A or B, even the first.

Prepared anti-D can prevent the mother's own response. A [systematic review of six trials](https://doi.org/10.1002/14651858.CD000021) found that anti-D given soon after the birth of a D-positive child made anti-D formation much rarer. For giving it during pregnancy as well, a [later review](https://doi.org/10.1002/14651858.CD000020.pub3) judged the trial evidence inconclusive, although this is common practice. How it works in detail is not settled.

## Worked example: crowding and complement

IgG against D coats red cells yet hardly activates complement. The cells are removed mainly by phagocytes that hold the stems of the antibodies: **extravascular haemolysis**. Why the difference from ABO?

One IgM can engage C1 alone. With IgG, two molecules must sit within about 20 to 30 nm of each other. Count the sites. A red cell carries roughly 700 000 to over a million A or B antigens, but only about 20 000 of D. Take $10^6$ and $2\times10^4$, and a surface of $140\unit{\mu m^2}$ (a round textbook value).

If the sites formed a square grid, each would own an area $S/n$, and the spacing would be

$$
d = \sqrt{\frac{S}{n}}, \qquad
d_{AB} = \sqrt{\frac{1.4\times10^{8}\unit{nm^2}}{10^6}} \approx 12\unit{nm}, \qquad
d_D = \sqrt{\frac{1.4\times10^{8}\unit{nm^2}}{2\times10^4}} \approx 84\unit{nm}.
$$

Real antigens are scattered. If they lie at random, the mean number of *other* sites within $r = 30\unit{nm}$ of a given one is $m = \pi r^2 n/S$: about 20 for A or B, and 0.40 for D. The chance that a D site has at least one neighbour in reach is $1 - e^{-0.40} \approx 33\%$. That is with every site occupied. If only one site in five holds an antibody, $m$ falls to 0.08 for D and the chance to 8 %, while A or B still has 4 occupied neighbours.

**Checks.** The ratio of the spacings should be the square root of the ratio of the numbers: $\sqrt{50} = 7.1$, and $84/12 = 7.0$. With $n \to 0$ the chance goes to zero, as it must.

**What this leaves out.** Density is one reason, not the only one. Some antigens that are no more numerous than D do lead to complement activation, so the position of the epitope and the subclass of IgG count too. Antigens may also cluster or move in the membrane.

## Misconceptions and limits

- *"O negative blood suits everyone."* It avoids A, B and D. Red cells carry many other antigens, and a person who has formed antibodies against one of them, such as Kell or Kidd, can still react.
- *"People of group O have no antigen."* They have H. The rare people with the **Bombay phenotype** lack H as well, and their anti-H reacts with group O cells.
- *"Rh-negative people carry anti-D."* They do so only if exposed, and not all who are exposed respond.
- *"Haemolysis means complement."* Phagocytes can clear coated cells without it.

## A note on history

Landsteiner described clumping between the sera and cells of different people in 1900, and three groups in 1901; AB was recognised soon after. He received the Nobel Prize in 1930. The Rh system was worked out around 1940, by Landsteiner and Alexander Wiener and by Philip Levine and Rufus Stetson. The name comes from the rhesus macaque, although the animal antigen later proved to be a different one.

## Place in the wiki

This page applies what [antibodies](../adaptive-immunity/antibodies.md) do, in particular the difference between IgM and IgG. ABO is the first barrier in transplantation; the second is HLA, treated under *allorecognition* and *histocompatibility matching*. Destruction of cells by antibodies is the type II reaction of *antibody-mediated and immune complex hypersensitivity*, and prepared anti-D is a case of *passive immunity*.
