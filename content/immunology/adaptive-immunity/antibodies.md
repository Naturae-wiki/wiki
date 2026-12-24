---
id: immunology/adaptive-immunity/antibodies
title: "Antibodies"
summary: "The structure of immunoglobulins, the five antibody classes and how antibodies neutralise, opsonise and activate complement."
prerequisites: [immunology/adaptive-immunity/b-cell-activation]
tags: [immunology, antibodies, immunoglobulins, complement, opsonisation]
aliases: [anticorpi, immunoglobuline, classi anticorpali]
references:
  - title: "IgG Subclasses and Allotypes: From Structure to Effector Functions"
    author: "G. Vidarsson, G. Dekkers, T. Rispens"
    url: "https://doi.org/10.3389/fimmu.2014.00520"
    license: "CC-BY-4.0"
    note: "Chains and domains of IgG, table of subclasses (mass, serum level, half-life, C1q and Fc receptor binding, placental transfer), IgG hexamers, FcRn."
  - title: "Antibody"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Antibody"
    license: "CC-BY-SA-4.0"
    note: "Domain size, Fab, Fc and complementarity-determining regions, the five classes and their valency, effector functions, history."
  - title: "To B or Not to B: Understanding B Cell Responses in the Development of Malaria Infection"
    author: "E. L. V. Silveira, M. R. Dominguez, I. S. Soares"
    url: "https://doi.org/10.3389/fimmu.2018.02961"
    license: "CC-BY-4.0"
    note: "Fc receptors in phagocytosis and in antibody-dependent killing."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A plasma cell cannot chase a microbe. It sends out a messenger: a soluble copy of the receptor with which its ancestor first caught the antigen. This messenger, the **antibody** or **immunoglobulin**, is best thought of as an adaptor plug. One end is made to fit a particular target and differs from clone to clone. The other end is one of a few standard shapes, and fits the sockets of the body's defences: phagocytes, complement, killer cells, mast cells.

The adaptor destroys little by itself. It joins a very large variety of targets to a limited set of weapons.

## Structure

An IgG, the commonest antibody in the blood, is a Y about 10 nm across, built from four chains:

- two identical **heavy chains**, about 50 kDa each;
- two identical **light chains**, about 25 kDa each, of type κ or λ.

Disulfide bonds and many weaker contacts hold them together. Each chain is a string of compact domains of about 110 amino acids. The light chain has one variable domain, VL, and one constant domain, CL. The heavy chain has one variable domain, VH, and three constant ones, CH1 to CH3, with a flexible **hinge** between CH1 and CH2.

- The two arms are the **Fab** parts. At the tip of each, VH and VL form a **binding site**. Three short loops from each domain make most of the contact. They are the **complementarity-determining regions**, six per site, and the most variable stretches of the whole molecule.
- The stem is the **Fc** part. It has no say in what is bound. It determines what happens next.

The variable domains come from [V(D)J recombination](vdj-recombination.md). The constant part of the heavy chain defines the class.

![Left, an IgG: two arms, each with the variable domains VH and VL at the tip and the constant domains CH1 and CL behind them; a hinge; and a stem of CH2 and CH3. The arms bind antigen, the stem calls helpers. Top right, assembly: IgG, IgD and IgE have one unit and 2 sites, secreted IgA two units and 4 sites, secreted IgM five units and 10 sites; a J chain joins the units of IgA and IgM. Bottom right, three actions: antibodies cover a toxin or virus so that it cannot reach its receptor; a phagocyte grips the stems of antibodies on a particle; C1 binds several stems on one surface.](../../../figures/immunology/adaptive-immunity/antibody-structure-and-action.svg)

## Five classes

| Class | Heavy chain | Usual form | Where and what for |
|---|---|---|---|
| **IgM** | μ | on the naive B cell one unit; secreted mostly five | first class secreted in a response; very good at starting complement |
| **IgD** | δ | one unit | mainly a receptor on naive B cells |
| **IgG** | γ | one unit | most abundant in blood; enters tissues; crosses the placenta |
| **IgA** | α | in secretions mostly two units; in serum mostly one | gut, airways, saliva, tears, milk |
| **IgE** | ε | one unit | sits on mast cells and basophils; worms and allergy |

People have four subclasses of IgG and two of IgA. They are not interchangeable. IgG1 and IgG3 bind most Fc receptors well and start complement efficiently, IgG2 is prominent against bacterial polysaccharides, and IgG4 hardly binds C1 at all.

How one clone changes the class of its antibody while keeping the binding site is the subject of *affinity maturation and class switching*.

## What a bound antibody does

**Neutralisation.** The antibody covers the part of a toxin or virus that would attach to a cell. This needs only the binding sites, provided they cover the right place or enough of the surface. An antibody that binds elsewhere may be of no use here and still be useful in the next two ways.

**Opsonisation.** Several IgG molecules coat a particle with their stems pointing outwards. Phagocytes have **Fc receptors** for these stems, grip the particle at many points and swallow it. On a target too large to swallow, or on an infected body cell, the same stems can guide *natural killer cells*, which release their toxic granules: **antibody-dependent cellular cytotoxicity**.

**Complement activation.** C1, the first component of the classical pathway of the *complement system*, has six binding heads, each of which holds a stem only weakly. Several stems close together are needed. One IgM offers them within a single molecule once it is bound to a surface. IgG must collect: several molecules have to lie near each other, and there is evidence that they can assemble into rings of six that match the six heads. A free antibody in solution hardly triggers C1, which prevents constant false alarms.

Because of their two or more sites, antibodies can also link particles into clumps, which are easier to clear.

**A long life for IgG.** Cells that line vessels take up plasma continually and digest it. In their acidic vesicles IgG binds a receptor called **FcRn**, which returns it to the blood, where at pH 7.4 it lets go. This explains a half-life of about three weeks for most IgG. The same receptor carries IgG across the placenta, so a newborn starts life with antibodies from the mother.

## Worked example: counting with an antibody

**Mass.** Two heavy and two light chains give $2\times 50 + 2\times 25 = 150$ kDa. As a check, count domains: $2\times 4 + 2\times 2 = 12$, each about 110 residues of about 110 Da, or $12\times 110\times 110 \approx 145\,000$ Da. The agreement is good, given that hinge and sugars were left out.

**Amount.** Typical adult serum levels of the four subclasses are 6.98, 3.8, 0.51 and 0.56 g/L, which vary between people and laboratories. Together they make 11.85 g/L. Dividing by 146 kDa gives

$$
\frac{11.85\ \unit{g/L}}{146\,000\ \unit{g/mol}} \approx 81\ \unit{\mu mol/L} .
$$

IgG1 is 59 % of the total. For comparison, one review gives 50 to 100 ng/mL as the usual level of IgE. By mass that is 120 000 to 240 000 times less than IgG. IgE works from its place on mast cells, so a trace in the blood is enough.

**Persistence.** With a half-life of 21 days and no new production, 63 days are three half-lives, and $(1/2)^3 = 1/8$ of the IgG remains. This is why a mother's antibodies protect an infant for months rather than years.

**Why two arms?** Let one arm release its epitope at a rate $k_\text{off}$, and let a loose arm rebind at a rate $k_\text{r}$ while the other still holds. Call $T_1$ and $T_2$ the mean times to complete release, starting with one or two arms bound:

$$
T_2 = \frac{1}{2k_\text{off}} + T_1, \qquad
T_1 = \frac{1}{k_\text{off}+k_\text{r}} + \frac{k_\text{r}}{k_\text{off}+k_\text{r}}\,T_2 .
$$

Inserting the first into the second and solving,

$$
T_1 = \frac{1}{k_\text{off}}\left(1 + \frac{k_\text{r}}{2k_\text{off}}\right) .
$$

With the invented values $k_\text{off} = 1$ per second and $k_\text{r} = 100$ per second, a single arm holds for 1 s and the two-armed antibody for 51 s. The strength of one site is the **affinity**; the strength of the whole attachment is the **avidity**. IgM often has sites of modest affinity and makes up for it with ten of them.

**Limiting case.** If the second epitope is out of reach, $k_\text{r} = 0$ and $T_1 = 1/k_\text{off}$: the second arm brings no gain. Avidity depends on the spacing of the target as much as on the antibody.

## Misconceptions and limits

- *"Antibodies kill microbes."* Mostly they mark or block. Killing is usually done by phagocytes, complement or NK cells.
- *"An antibody binds one antigen only."* It binds a shape. A different molecule with a similar patch can be bound too, a **cross-reaction**.
- *"Antibodies enter cells and clear viruses there."* In general they act outside cells. Cells already infected are chiefly the task of *cytotoxic T lymphocytes*, although antibodies can mark those that show viral proteins on their surface.
- *"More antibody means more protection."* A test may count antibodies that bind without neutralising. Class, target and place matter as well as amount.
- *"IgM is five times better than IgG."* It is stronger in avidity and complement, but large, so it leaves the vessels poorly, and the usual Fc receptors for IgG do not bind it.
- **Limits.** Subclasses in mice do not correspond one to one to human ones, so results on their functions do not transfer directly. The model for two arms ignores the distances and angles between epitopes.

## A note on history

In 1890 Emil von Behring and Kitasato Shibasaburō showed that serum from immunised animals could transfer protection against toxins. Astrid Fagraeus showed in 1948 that plasma cells make antibodies. Gerald Edelman and Rodney Porter worked out the structure of chains and fragments, and shared the Nobel Prize in 1972.

## Place in the wiki

Antibodies are the product of [B cell activation](b-cell-activation.md), and bind the [epitopes](../antigen-presentation/antigens-and-epitopes.md) described earlier. They are improved in *affinity maturation and class switching*, transferred in *passive immunity*, induced by *vaccination*, and do harm when misdirected, as the pages on *hypersensitivity* and *autoimmunity* explain.
