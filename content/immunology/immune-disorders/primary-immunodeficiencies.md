---
id: immunology/immune-disorders/primary-immunodeficiencies
title: "Primary immunodeficiencies"
summary: "Inherited defects in immune cells or molecules, grouped by the arm of immunity affected, and the patterns of infection they lead to."
prerequisites: [immunology/adaptive-immunity/antibodies, immunology/adaptive-immunity/cytotoxic-t-lymphocytes]
tags: [immunology, immunodeficiency, genetics, infection, newborn-screening]
aliases: [immunodeficienze primitive, immunodeficienze congenite, errori congeniti dell'immunità]
references:
  - title: "Hematopoietic Stem Cell Transplantation in Primary Immunodeficiency Diseases: Current Status and Future Perspectives"
    author: "R. Castagnoli, O. M. Delmonte, E. Calzoni, L. D. Notarangelo"
    url: "https://doi.org/10.3389/fped.2019.00295"
    license: "CC-BY-4.0"
    note: "Classification table, cell types missing in forms of SCID, CD40 ligand deficiency, SCID as an emergency, stem cell transplantation."
  - title: "The Lung in Primary Immunodeficiencies: New Concepts in Infection and Inflammation"
    author: "U. Baumann, J. M. Routes, P. Soler-Palacín, S. Jolles"
    url: "https://doi.org/10.3389/fimmu.2018.01837"
    license: "CC-BY-4.0"
    note: "Airway infections and bacteria in antibody deficiency, bronchiectasis, selective IgA deficiency often without illness."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Much of what we know about the use of each part of the immune system comes from people who were born without it. When one gene fails, the microbes that then cause disease show what the missing part was holding back. The pattern can be strikingly narrow. One person has repeated pneumonia from a few kinds of bacteria, another abscesses with moulds and staphylococci, a third meningitis from *Neisseria* and little else.

**Primary immunodeficiencies** are inherited defects in the cells or molecules of immunity. The word *primary* separates them from *secondary* ones, which are acquired, for example through infection with HIV, malnutrition or medicines. Because many of these conditions show themselves by autoimmunity or uncontrolled inflammation as much as by infections, specialists now prefer **inborn errors of immunity**. The [international classification of 2022](https://doi.org/10.1007/s10875-022-01289-3) counts 485 of them.

## Reading the pattern

| Arm affected | Usual start | Typical infections | Example |
|---|---|---|---|
| T cells, or T and B cells | first months | viruses, fungi such as *Pneumocystis*, live vaccines; long diarrhoea and poor growth | severe combined immunodeficiency |
| Antibodies | after some months, or much later | encapsulated bacteria in ears, sinuses and lungs | X-linked agammaglobulinaemia |
| Phagocytes | often early childhood | *Staphylococcus aureus*, *Aspergillus*; abscesses in skin, lymph nodes, liver | chronic granulomatous disease |
| Late complement | varies | *Neisseria*, repeatedly | lack of C5, C6, C7, C8 or C9 |

The logic is the division of labour. Microbes that live inside cells need T cells. Bacteria wrapped in a slippery capsule are hard for phagocytes to grip until [antibodies](../adaptive-immunity/antibodies.md) coat them. Once swallowed, some must be killed by the phagocyte's own chemistry.

The table is a guide, not a rule. Without T cells, B cells lack help, so a T cell defect is usually an antibody defect too.

![Top: a stem cell gives rise to T cells, B cells and phagocytes. Red crosses mark failing steps: IL2RG and JAK3 on the way to T cells, BTK on the way to B cells, CD40LG between T and B cells, CYBB at the oxygen burst of phagocytes, and the genes of complement C5 to C9. Arrows lead to typical infections: viruses, fungi and live vaccines; encapsulated bacteria; Staphylococcus aureus and Aspergillus; Neisseria. Bottom: IgG from the mother falls with a half-life of 21 days to 37 % after one month, 5 % after three and 0.3 % after six.](../../../figures/immunology/immune-disorders/defects-and-infections.svg)

## Four defects, step by step

**Severe combined immunodeficiency (SCID).** Several genes can be at fault; what they share is that T cells hardly develop.

- *IL2RG* encodes the **common γ chain**, a part of the receptors for interleukins 2, 4, 7, 9, 15 and 21. Without the signal of IL-7, T cells do not mature; without that of IL-15, NK cells are missing. B cells are present but receive no help. The gene lies on the X chromosome, so it is mostly boys who are affected. Lack of *JAK3*, the enzyme that passes the signal on, gives the same picture in both sexes.
- *RAG1* and *RAG2* cut the DNA in [V(D)J recombination](../adaptive-immunity/vdj-recombination.md). Without them there are neither T nor B cells, while NK cells, which do not rearrange receptor genes, are present.

An infant with SCID usually looks healthy at birth. Within months severe infections begin. Untreated, the condition is generally fatal, most often before the first birthday.

**X-linked agammaglobulinaemia.** The enzyme **BTK** transmits the signal of the receptor of early B cells. Without it their development stops in the bone marrow. Mature B cells are nearly absent from the blood, and so are antibodies of all classes. T cells are not directly affected, and most viral infections run their usual course, though certain enteroviruses are an exception. Repeated infections of the airways can leave them permanently widened and scarred (*bronchiectasis*).

**CD40 ligand deficiency.** T cells lack the molecule with which they tell B cells to change class. The blood contains little IgG and IgA, and IgM that is normal or high. The older name was therefore *hyper-IgM syndrome*. The same ligand also instructs macrophages and dendritic cells, which explains why *Pneumocystis* infection, typical of T cell defects, occurs here.

**Chronic granulomatous disease.** Phagocytes swallow microbes normally, but their enzyme **NADPH oxidase** does not work, and no reactive oxygen compounds are formed. The most frequent gene in many countries is *CYBB*, on the X chromosome; other forms are autosomal recessive. Immune cells gather around what cannot be cleared and form nodules, *granulomas*, which can narrow gut or urinary tract. The laboratory test stimulates neutrophils in blood and measures the oxygen compounds directly.

## Worked example: why antibody defects wait

A boy without BTK is often well in his first months. The reason is IgG that crossed the placenta. With no production of his own, the fraction left after a time $t$ is

$$
f(t) = \left(\tfrac{1}{2}\right)^{t/21\unit{d}} .
$$

After 30 days, $f = 37\%$; after 90 days, 5.1 %; after 180 days, 0.26 %. Cover from the mother's antibodies thus fades within the first half-year.

**Checks.** At $t = 0$, $f = 1$; at 63 days, three half-lives, $f = 1/8$. The real fall may be faster in one respect, since a growing infant dilutes the IgG in more blood, and slower in another, since IgG lasts longer when there is little of it.

**The contrast.** Maternal IgG cannot replace T cells. In SCID, infections by viruses and fungi may therefore begin while maternal IgG is still present. The age at the first severe infection is a clue to the arm affected.

## Worked example: finding SCID before it shows

When a T cell receptor gene is cut and joined, a small ring of DNA is left over in the cell. The number of these rings, **TRECs**, in a dried drop of a newborn's blood tells how many T cells have recently left the thymus.

In an early programme in Massachusetts, [described in a review of screening](https://doi.org/10.3389/fped.2019.00373), 100 597 newborns were tested. An abnormal result led to further tests of the blood cells in 78. Of these, 29 had too few T cells, and **1** had SCID.

- Share sent for further tests: $78/100\,597 = 0.08\%$.
- Chance that such an infant has few T cells: $29/78 = 37\%$.
- Chance that the infant has SCID: $1/78 = 1.3\%$.

A positive screening result is thus a question, not a diagnosis, although the test makes few false alarms among all infants. Low values also occur in infants born early and in other conditions.

**Check with larger numbers.** Programmes in 11 American states and the Navajo Nation together found 52 cases in 3 030 083 infants, 1 in about 58 000. At that rate one expects $100\,597/58\,000 \approx 1.7$ cases among the infants of Massachusetts. One case fits. The test does not find defects that leave the number of T cells normal, nor most pure B cell or phagocyte defects.

Early detection matters because of what follows. The main treatment of SCID is the transplantation of blood-forming stem cells. In a retrospective North American study, cited in the same review, 94 % of infants transplanted before the age of 3.5 months survived, against 50 % of older infants with active infection. Those groups were not formed by chance, and in a later, smaller study 81 % of the infants with active infection survived.

## More than infections

An immune system with a missing part is often not merely weak but badly regulated. People with low antibodies can have autoimmune destruction of blood cells. Defects of perforin or of granule release leave [cytotoxic T cells](../adaptive-immunity/cytotoxic-t-lymphocytes.md) unable to end a response, and lead to dangerous inflammation, *haemophagocytic lymphohistiocytosis*.

At the other extreme are very narrow defects. Children with changes in the pathway of the receptor TLR3 are prone to inflammation of the brain by herpes simplex virus, while coping with most other infections.

## Misconceptions and limits

- *"Primary means that it begins in childhood."* It means that the cause lies in the immune system itself. **Common variable immunodeficiency**, a group of antibody deficiencies, is often recognised in adults, and in many people no single responsible gene is found.
- *"A laboratory gap always causes disease."* Many people without IgA are healthy.
- *"Frequent colds in a small child point to immunodeficiency."* Repeated mild infections are common in healthy children. Unusual severity, unusual microbes and poor growth are what raise the question for specialists.
- *"One gene, one disease."* Partial loss of the same gene can give milder or different pictures, and girls who carry *CYBB* variants can have symptoms.
- **Limits.** The figures depend on where people are tested. In regions where parents are often related, recessive forms are more frequent, and in many countries cases probably go unrecognised.

## Place in the wiki

This page shows what is lost when [antibodies](../adaptive-immunity/antibodies.md) or [T cells](../adaptive-immunity/cytotoxic-t-lymphocytes.md) are missing. The patterns of inheritance are those of [Mendelian disorders](../../pathology/genetic-and-developmental-disease/mendelian-disorders.md). The acquired forms are treated under *secondary immunodeficiency*, the lack of complement under *complement system*, and transplantation of stem cells and its main danger under *graft-versus-host disease*.
