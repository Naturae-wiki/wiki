---
id: immunology/transplant-immunology/graft-rejection
title: "Graft rejection"
summary: "Hyperacute, acute and chronic rejection of transplanted tissue and the immune mechanisms behind each."
prerequisites: [immunology/transplant-immunology/allorecognition]
tags: [immunology, transplantation, rejection, antibodies, t-cells, kidney]
aliases: [rigetto del trapianto, rigetto iperacuto acuto e cronico, rigetto d'organo]
references:
  - title: "Pathophysiology of Rejection in Kidney Transplantation"
    author: "C. L. Tamargo, S. Kant"
    url: "https://doi.org/10.3390/jcm12124130"
    license: "CC-BY-4.0"
    note: "Time courses, criteria for T cell- and antibody-mediated rejection, C4d, frequencies, new antibodies, subclinical rejection."
  - title: "Transplant rejection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Transplant_rejection"
    license: "CC-BY-SA-4.0"
    note: "Hyperacute, acute and chronic forms, chronic changes in lung, heart and liver."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A transplanted kidney can be lost on the operating table, in the second month or in the twelfth year. All three may be called rejection, yet they are not one disease at three speeds. Different weapons are at work, on different parts of the organ.

**Graft rejection** is damage to transplanted tissue by the immune system of the recipient. It follows from [allorecognition](allorecognition.md): the recipient's T cells and antibodies meet molecules of the donor that they do not treat as self. This page uses the kidney as its example, because it is the organ most often transplanted and its rejection has been studied through many biopsies.

## Two ways of sorting

Rejection is sorted by **time** (hyperacute, acute, chronic) and by **mechanism** (T cells, antibodies). The two do not coincide. Hyperacute rejection is caused by antibodies, but acute and chronic rejection can be caused by T cells, by antibodies or by both. Current reports of kidney biopsies follow the *Banff classification*, which asks first about the mechanism. The words "acute" and "chronic" then describe the kind of damage seen under the microscope more than the date.

![Four panels and a time axis. Hyperacute: antibodies line a small vessel that is blocked by a clot. Acute by T cells: T cells surround a kidney tubule and enter its wall. Acute by antibodies: a capillary with antibodies on its lining, a dashed ring of C4d and white cells inside. Chronic: an artery whose channel is narrowed by scar tissue inside the wall. On a logarithmic time axis hyperacute rejection lies between minutes and one day, acute between one week and one year, chronic beyond one year.](../../../figures/immunology/transplant-immunology/four-pictures-of-rejection.svg)

## Hyperacute: antibodies that were there before

1. The recipient already carries antibodies that bind the donor's blood vessels. They may be directed at A or B blood group antigens, or at HLA after a pregnancy, a transfusion or an earlier transplant.
2. The surgeon opens the vessels. Blood flows in, and the antibodies meet their targets on the **endothelium**, the lining of the vessels.
3. Complement is activated at once. The endothelium is damaged, and clotting begins.
4. Clots close the small vessels. Without blood the tissue dies, as described under *cell injury and cell death*.

This takes minutes to hours, and the diagnosis is typically made in the operating room. No new immune response is needed, which explains the speed. It also explains why the event is now rare: antibodies present beforehand can be looked for beforehand, by blood grouping and by the crossmatch (see *histocompatibility matching*).

## Acute rejection by T cells

Here the response starts from the beginning. T cells must recognise the graft in lymphoid tissue, multiply, and travel to it, which usually takes at least some days. Most cases occur in the first months, but later ones are possible, above all when protective treatment is interrupted.

In the kidney the T cells and other white cells gather between the tubules and push into their walls, a picture called **tubulitis**. If they enter the inner layer of arteries, it is **arteritis**, which can also be seen in rejection by antibodies. The damage has several sources:

- CD8 T cells recognise donor class I and kill the cell that carries it.
- CD4 T cells release signals such as interferon gamma, which activate macrophages and raise the number of MHC molecules on the graft, making it easier to see.
- Tubule cells that are injured but survive release signals of their own, such as chemokines that draw in more T cells.

## Acute rejection by antibodies

B cells that bind donor HLA receive help from T cells and turn into cells that secrete **donor-specific antibodies**. An antibody in the blood first meets the endothelium. So the damage is concentrated in the small vessels: white cells collect in the tufts of the glomeruli and in the capillaries around the tubules.

Diagnosis rests on three kinds of evidence taken together: injury in the tissue, signs that antibodies have acted on the endothelium, and donor-specific antibodies in the blood. The third is not always found, and other findings can then stand in for it. A classic sign of the second kind is **C4d**. When antibody activates the classical pathway of complement, component C4 is split, and one fragment, C4d, stays bound to the vessel wall by a covalent bond. It is a footprint: it shows that complement was active there, even when the antibody has gone.

The footprint can mislead both ways. Antibodies can also harm without complement, by engaging *natural killer cells* and other cells that hold the antibody's stem; C4d may then be missing. And C4d can be present in a graft that shows no rejection, as is often seen in kidneys transplanted across the ABO barrier: in [one series](https://doi.org/10.1111/j.1600-6143.2007.02036.x) of planned biopsies of such grafts, 94 % had C4d in the capillaries around the tubules, without a link to antibody-mediated rejection.

About a quarter of acute rejection episodes in the kidney are thought to be at least partly caused by antibodies.

## Chronic rejection

Function declines slowly, typically from more than a year after the transplant. The microscope shows scars, not a fresh attack:

- the walls of the glomerular capillaries are doubled (*transplant glomerulopathy*), and those around the tubules have several layers;
- the inner layer of arteries thickens and narrows the channel;
- tubules shrink and connective tissue takes their place.

A common reading is repeated injury and repair of the endothelium, driven largely by antibodies that arise after the transplantation. In two studies of recipients who had none at the start, 64 of 508 (12.6 %) and 47 of 315 (15 %) formed them. Difficulty in taking the protective medicines regularly was a major risk factor in both. T cells contribute as well.

Other organs scar in their own way. In the lung small airways are closed (*bronchiolitis obliterans*), in the heart the coronary arteries narrow, in the liver bile ducts vanish.

## Worked example: how much do antibodies matter?

A [study from Paris](https://doi.org/10.1056/NEJMoa1302506) followed 1016 recipients of a kidney. Five years after transplantation, graft survival was 94 % in people without donor-specific antibodies, 93 % in those whose antibodies did *not* bind complement, and 54 % in those whose antibodies did.

Convert this into a yearly rate. If a constant share is lost each year, survival is $S(t) = e^{-ht}$, so

$$
h = -\frac{\ln S(5)}{5}.
$$

For $S = 0.54$ this gives $h = 0.123$ per year; for $S = 0.94$, $h = 0.0124$ per year. The crude ratio is about **10**.

**Check.** After 5 years, $e^{-0.123\times5} = 0.54$, as it should be. The same model predicts for 10 years $0.54^2 = 29\%$ against $0.94^2 = 88\%$; this is an extrapolation, not a result.

**What the number does not say.** The authors compared the risks after adjusting for other clinical, functional and tissue findings, and obtained a hazard ratio of 4.78, with a 95 % confidence interval from 2.69 to 8.49. The adjusted value is smaller than our crude one. Part of the difference between the groups goes together with other features, some of which may be consequences of the antibodies. And an association does not prove that removing the antibodies would save the graft.

## What has changed, and what has not

According to the review used here, the share of kidney recipients with acute rejection in the first year fell from 30 to 40 % in the 1990s to between 6 and 11 % for transplants of 2020. The improvement is mostly credited to medicines that restrain T cells. These act less on the production of antibodies, so antibody-mediated rejection now receives more attention. In [one series](https://doi.org/10.1111/j.1600-6143.2011.03840.x) of 315 recipients who had a biopsy because of a clinical problem, 60 kidneys later failed. A cause could be assigned in 56, and in 36 of these (64 %) it was rejection.

## Misconceptions and limits

- *"Rejection always makes itself felt."* A biopsy can show it while function is still normal. This is **subclinical rejection**.
- *"Hyperacute, acute and chronic follow each other."* They are different processes. A graft may show chronic changes without any known acute episode, and acute and chronic damage together.
- *"A slow decline means chronic rejection."* Return of the original disease, infection, medicines that harm the kidney and age can do the same. The cause has to be looked for in tissue and blood.
- *"With perfect matching nothing happens."* Minor antigens remain; only grafts between identical twins escape nearly completely.
- **Limits.** Time limits such as "one year" are conventions. The frequencies are those of kidneys, of certain countries and periods, and differ for other organs.

## Place in the wiki

Rejection is the consequence of [allorecognition](allorecognition.md). How the risk is estimated beforehand is the subject of *histocompatibility matching*; the opposite attack, of graft on host, is *graft-versus-host disease*. The weapons have pages of their own: *cytotoxic T lymphocytes*, *antibodies* and the *complement system*. The hope of a graft accepted without lasting treatment belongs to *peripheral tolerance* and *regulatory T cells*.
