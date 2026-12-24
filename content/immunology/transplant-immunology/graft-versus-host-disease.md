---
id: immunology/transplant-immunology/graft-versus-host-disease
title: "Graft-versus-host disease"
summary: "The reaction of immune cells in a graft, typically a haematopoietic stem cell transplant, against the tissues of the recipient."
prerequisites: [immunology/transplant-immunology/allorecognition]
tags: [immunology, transplantation, stem-cells, t-cells, minor-antigens]
aliases: [malattia del trapianto contro l'ospite, malattia da trapianto verso ospite, reazione del trapianto contro l'ospite]
references:
  - title: "Advance in Targeted Immunotherapy for Graft-Versus-Host Disease"
    author: "L. Zhang, J. Yu, W. Wei"
    url: "https://doi.org/10.3389/fimmu.2018.01087"
    license: "CC-BY-4.0"
    note: "Definition, ranges for the frequency of acute and chronic disease and why they are wide, cells and signals involved."
  - title: "Treatment of Pediatric Acute Graft-versus-Host Disease-Lessons from Primary Immunodeficiency?"
    author: "A. M. Flinn, A. R. Gennery"
    url: "https://doi.org/10.3389/fimmu.2017.00328"
    license: "CC-BY-4.0"
    note: "Three conditions of Billingham, minor antigens in sibling transplants, steps and clinical features, the 100-day limit, overlap, thymus."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In most transplants the danger is that the recipient attacks the graft. When the graft itself is made of immune cells, the arrow can turn round. The newcomers look at the body they have entered and find it foreign: skin, gut and liver of the host carry molecules they have never been taught to spare. **Graft-versus-host disease**, GVHD, is the illness that results.

It occurs mainly after the transplantation of **haematopoietic stem cells**, the cells that form blood. Such a graft is taken from bone marrow, from blood or from the umbilical cord, and it usually contains mature T cells of the donor along with the stem cells.

## Three conditions

The conditions are known by the name of Rupert Billingham.

1. The graft contains cells able to mount an immune response.
2. The recipient has tissue antigens that the donor lacks.
3. The recipient cannot reject the attacking cells.

The third explains why a kidney seldom causes GVHD, although some lymphocytes travel with it: the recipient's immune system normally removes them. A person prepared for a stem cell transplant has had their own immune system deliberately suppressed or destroyed, so that the graft can settle.

Note the direction in the second condition. What counts is what the *recipient* has and the *donor* has not. For rejection it is the other way round.

## Which antigens

The strongest targets are foreign HLA molecules, by the routes described under [allorecognition](allorecognition.md). Donors are therefore chosen to resemble the recipient closely in HLA. Yet GVHD can follow a transplant from a sister or brother with identical HLA. The remaining targets are **minor histocompatibility antigens**: peptides that differ between the two people because a gene differs, shown on HLA molecules that both share.

## How the acute form arises

![Top: three boxes joined by arrows. Damage: treatment before the transplant injures the gut, and bacterial products and alarm signals leak out. Activation: donor T cells meet host MHC and peptides on alerted presenting cells and multiply. Attack: T cells enter skin, gut and liver, kill cells and release interferon gamma and TNF; a dashed arrow leads back to the first box. Bottom: a square divided by the HA-1 genotypes of recipient and donor, with crosses where a donor R/R meets a recipient H/H or H/R; bars show 24.2 % of unrelated pairs and 13.4 % of sibling pairs, falling to 11.6 and 6.4 % when HLA-A*02:01 is needed as well.](../../../figures/immunology/transplant-immunology/gvhd-steps-and-minor-mismatch.svg)

**1. Damage.** Drugs or radiation given before the transplant injure the recipient's tissues, especially the lining of the gut. Injured cells release signals such as TNF and interleukin 1. Products of gut bacteria pass through the leaky wall.

**2. Activation.** These signals alert antigen-presenting cells of the host, which survive for a time. Donor T cells recognise the host's MHC molecules and peptides on them, and multiply. In mice, epithelial cells of the gut that carry class II can start the reaction as well. Naive T cells are the more dangerous group in mouse studies; many memory cells cause less disease.

**3. Attack.** The T cells travel to skin, gut and liver. They kill cells by perforin and granzymes or through the receptor Fas, and they release interferon gamma and TNF. In the gut they also damage stem cells and the cells that produce protective substances. The wall leaks more, bacteria change in composition, and the first step is fed again. The loop helps to explain why severe disease is hard to stop.

The thymus is a target too. If it is injured, new T cells from the donor's stem cells are formed more slowly, and those that bind host tissue may be removed less reliably.

## Acute and chronic

| | Acute | Chronic |
|---|---|---|
| Main sites | skin, gut, liver | almost any organ: skin, mouth, eyes, liver, lungs |
| Typical picture | itchy rash, often on palms and soles; diarrhoea; bile held back in the liver | dryness of mouth and eyes, hardening of the skin, narrowing of small airways |
| Leading process | inflammation and killing by T cells | disturbed tolerance, B cells and antibodies, scarring |

The border used to be a date, day 100 after the transplant. Today the date alone no longer decides. Disease with acute features can appear later, and features of both can occur together (*overlap syndrome*). The findings decide, not the calendar.

Chronic GVHD often resembles autoimmune disease. Macrophages and signals such as TGF-β drive connective tissue to form. How acute disease leads to chronic disease, and why the chronic form also appears without it, is only partly understood.

**How frequent?** A review gives 20 to 80 % for the acute and 6 to 80 % for the chronic form. Such wide ranges tell us that no single figure exists. The frequency depends on the match, the source of the cells, the age of donor and recipient, the preventive treatment and the definition used.

## Worked example: how often does one minor antigen differ?

The protein HA-1 exists in two versions that differ in one amino acid, histidine (H) or arginine (R). The peptide with H, held by HLA-A\*02:01, can be recognised by T cells of a person who has only R. A review lists the genotypes as H/H 13 %, H/R 45.8 % and R/R 41.2 %.

A mismatch in the direction of GVHD needs a donor R/R and a recipient with at least one H. For two **unrelated** people:

$$
0.412 \times (0.130 + 0.458) = 0.242 .
$$

For **siblings** the genotypes go together. The frequency of version R is $q = 0.412 + 0.458/2 = 0.641$. The chance that two siblings are both R/R is $q^2(1+q)^2/4 = 0.277$, so the chance that the donor is R/R and the recipient is not is $0.411 - 0.277 = 0.134$.

This peptide matters only if the pair has a fitting HLA molecule to show it, chiefly HLA-A\*02:01. (HLA-A\*02:06 and HLA-B\*40:01 can also present HA-1; the review counts them separately.) The same review estimates the final disparity as 11.6 % for unrelated and 6.4 % for sibling pairs. Dividing by our results gives $0.116/0.242 = 0.48$ and $0.064/0.134 = 0.48$. Both point to the same share of people with that HLA molecule, which shows that the two estimates fit together. That share is much lower in some populations, and there the disparity is lower too.

**Checks.** In random mating the genotypes should be $p^2$, $2pq$ and $q^2$. With $p = 0.359$ these are 12.9, 46.0 and 41.1 %, close to the list. And identical twins give zero, because they never differ in genotype.

**What this leaves out.** Many other minor antigens are known. Siblings with the same HLA differ in several of them, so a low number for one antigen is no safety for the whole. Nor does every mismatch cause disease.

## The same cells, a useful effect

If all T cells are removed from the graft, GVHD becomes rare. In patients with leukaemia, however, infections and relapses increased. Donor T cells also attack remaining leukaemic cells: the **graft-versus-leukaemia effect**. A person's own marrow or that of an identical twin lacks much of this benefit.

The two effects overlap because they rest on the same recognition. They need not coincide. An antigen found mostly on blood-forming cells, as HA-1 is, allows an attack on leukaemia with less harm to skin or gut. Separating the two is a main goal of research. In non-malignant disease, where no leukaemia has to be fought, the donor's reaction brings no such benefit.

## GVHD after a transfusion

Blood products can contain living T cells of the donor. The recipient normally destroys them. This fails if the recipient's immunity is severely impaired. It can also fail in a healthy person: if the donor has two copies of an HLA block that the recipient carries once, the recipient sees nothing foreign in the donor's cells, whereas these see the recipient's other block.

**Transfusion-associated GVHD** usually begins 5 to 10 days after the transfusion, with a range of about 2 to 30 days. In contrast to GVHD after a stem cell transplant, the bone marrow is itself host tissue and is destroyed. More than 90 % of cases are fatal. The condition is rare, and irradiating blood products for people at risk is an established prevention, since the T cells can then no longer multiply.

## Misconceptions and limits

- *"GVHD is a form of rejection."* The direction is opposite. In rejection the graft suffers; here the graft is the attacker.
- *"An HLA-identical donor excludes it."* Minor antigens remain.
- *"Stem cells cause it."* Mature T cells carried along start the acute form.
- **Limits.** Much of the mechanism comes from mice, which receive defined cells after irradiation, live in clean surroundings and differ from patients in age and treatment. A step shown in mice is a hypothesis for humans until tested.

## Place in the wiki

This page reverses the arrow of [allorecognition](allorecognition.md) and of *graft rejection*. The search for a suitable donor is described in *histocompatibility matching*. The killing itself is explained under *cytotoxic T lymphocytes*. Stem cell transplantation is also used to replace a missing immune system in some *primary immunodeficiencies*.
