---
id: pathology/cell-injury/free-radical-cell-injury
title: "Free radical injury and oxidative stress"
summary: "How reactive oxygen species from metabolism, inflammation, radiation and toxin breakdown damage lipids, proteins and DNA when they outpace the cell's antioxidant defences."
prerequisites: [pathology/cell-injury/cell-injury-and-death]
tags: [pathology, cell-injury, free-radicals, oxidative-stress, antioxidants, lipid-peroxidation]
aliases: [danno da radicali liberi, stress ossidativo, specie reattive dell'ossigeno]
references:
  - title: "Biological Activities of Reactive Oxygen and Nitrogen Species: Oxidative Stress versus Signal Transduction"
    author: "A. Weidinger, A. V. Kozlov"
    url: "https://doi.org/10.3390/biom5020472"
    license: "CC-BY-4.0"
    note: "Primary species controlled by enzymes and used as signals; toxic secondary species formed with a metal or a second radical."
  - title: "Programmed Cell-Death by Ferroptosis: Antioxidants as Mitigators"
    author: "N. Kajarabille, G. O. Latunde-Dada"
    url: "https://doi.org/10.3390/ijms20194968"
    license: "CC-BY-4.0"
    note: "Fenton reaction, iron storage in ferritin, chain of lipid peroxidation, GPX4 and glutathione, vitamin E, ferroptosis."
  - title: "Acetaminophen-Induced Hepatotoxicity in Obesity and Nonalcoholic Fatty Liver Disease: A Critical Review"
    author: "K. Begriche, C. Penhoat, P. Bernabeu-Gentey, J. Massart, B. Fromenty"
    url: "https://doi.org/10.3390/livers3010003"
    license: "CC-BY-4.0"
    note: "Paracetamol, formation of NAPQI by CYP2E1, loss of glutathione, binding to mitochondrial proteins, oxidants, necrosis."
  - title: "Ultrafast Processes Occurring in Radiolysis of Highly Concentrated Solutions of Nucleosides/Tides"
    author: "J. Ma, S. A. Denisov, A. Adhikary, M. Mostafavi"
    url: "https://doi.org/10.3390/ijms20194963"
    license: "CC-BY-4.0"
    note: "Radiation splits water; the hydroxyl radical is the main species of indirect damage to DNA; direct damage also occurs."
  - title: "Meta-regression analyses, meta-analyses, and trial sequential analyses of the effects of supplementation with beta-carotene, vitamin A, and vitamin E singly or in different combinations on all-cause mortality"
    author: "G. Bjelakovic, D. Nikolova, C. Gluud"
    url: "https://doi.org/10.1371/journal.pone.0074558"
    license: "CC-BY-4.0"
    note: "53 randomised trials with low risk of bias, 241,883 participants; relative risks of death with beta-carotene and vitamin E supplements."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Electrons in molecules like to go about in pairs. A molecule with an odd electron tends to take a partner from its neighbour, which is then left in the same condition, so that the disturbance is handed on like a stolen chair in a crowded room. Oxygen produces such molecules readily, and we live by burning oxygen. The cell therefore makes them all the time, uses some of them, and keeps a staff of enzymes and small molecules to clear them away. Injury begins when production outruns this staff. This page follows the oxidants from their origin to the damage they do, and shows why the balance, more than the oxidants themselves, decides the result.

## Definitions

- A **free radical** is an atom or molecule with one or more unpaired electrons. The dot in $\mathrm{{}^{\bullet}OH}$ marks it.
- **Reactive oxygen species** (ROS) are oxidants derived from oxygen. Some are radicals, such as **superoxide**, $\mathrm{O_2^{\bullet-}}$, and the **hydroxyl radical**, $\mathrm{{}^{\bullet}OH}$. Others are not, such as **hydrogen peroxide**, $\mathrm{H_2O_2}$.
- **Antioxidants** are enzymes or small molecules that remove oxidants or stop the reactions they start.
- **Oxidative stress** is the state in which oxidants are formed faster than they can be controlled, so that cell components are altered.

A useful division is by reactivity. Superoxide, hydrogen peroxide and nitric oxide react with few targets, and the first two have enzymes dedicated to their removal. The dangerous species are mostly formed from them in a second step: the hydroxyl radical, or **peroxynitrite**, made when superoxide meets nitric oxide. No enzyme is known that is dedicated to the hydroxyl radical, and none could easily catch it, because it reacts with almost any organic molecule it touches.

## Where the oxidants come from

1. **Respiration.** Some electrons leave the respiratory chain early and reduce oxygen to superoxide. A figure of about 2 % of the electrons is often quoted; it comes from isolated mitochondria, and the share in living tissue is uncertain.
2. **Inflammation.** Phagocytes have an enzyme, NADPH oxidase, that makes superoxide on purpose, as a weapon against microbes.
3. **Radiation.** Ionising radiation splits water and yields hydroxyl radicals directly. It also ionises DNA itself.
4. **Chemicals.** Enzymes of the liver turn some foreign substances into reactive products. In rats, carbon tetrachloride becomes the trichloromethyl radical, which starts the oxidation of membranes.
5. **Return of oxygen** after a period without blood, treated under *ischaemic and reperfusion injury*.

## The chain of reactions and its controls

Step by step, with the controls beside each step:

1. Oxygen takes one electron and becomes superoxide.
2. **Superoxide dismutase** (SOD) turns it into hydrogen peroxide:

$$
\mathrm{2\,O_2^{\bullet-} + 2\,H^+ \longrightarrow H_2O_2 + O_2} .
$$

3. **Catalase** and the **glutathione peroxidases** turn hydrogen peroxide into water. The second group uses glutathione (GSH), a small peptide that is oxidised to GSSG and regenerated by another enzyme:

$$
\mathrm{2\,H_2O_2 \longrightarrow 2\,H_2O + O_2} , \qquad \mathrm{H_2O_2 + 2\,GSH \longrightarrow GSSG + 2\,H_2O} .
$$

4. If hydrogen peroxide meets free ferrous iron before it is removed, the **Fenton reaction** takes place:

$$
\mathrm{Fe^{2+} + H_2O_2 \longrightarrow Fe^{3+} + OH^- + {}^{\bullet}OH} .
$$

This is why the storage of iron inside the protein ferritin counts as an antioxidant defence. When oxidants rise moderately, the cell also makes more of its defences, through the transcription factor NRF2.

![Flow diagram in two parts. Above, oxygen takes one electron and becomes superoxide, SOD turns it into hydrogen peroxide, and catalase or glutathione peroxidase with glutathione turns that into water. A red branch leads from hydrogen peroxide through free iron to the hydroxyl radical, which is also made when ionising radiation splits water, and which damages proteins, DNA and lipids where it forms. Below, in a membrane, a lipid radical takes up oxygen and becomes a peroxyl radical, which takes a hydrogen from the next lipid, so the loop repeats; vitamin E traps the peroxyl radical and ends the chain, and GPX4 with glutathione turns the lipid hydroperoxide left behind into a harmless alcohol.](../../../figures/pathology/cell-injury/oxidants-and-defences.svg)

## What is damaged

**Lipids.** Polyunsaturated fatty acids lose a hydrogen atom easily. The lipid radical that remains takes up oxygen and becomes a peroxyl radical, which takes a hydrogen from the next lipid. This is **lipid peroxidation**: one hit alters many molecules, and the membrane becomes disordered and leaky. The products include aldehydes, such as malondialdehyde, that bind to proteins and DNA. When peroxides of membrane lipids accumulate because the enzyme GPX4 cannot remove them, the cell can die by **ferroptosis**, a form of death that depends on iron.

**Proteins.** Oxidation of side chains and cross-linking change their shape and can abolish the activity of enzymes and pumps. In this way ROS join the other routes to [cell injury](cell-injury-and-death.md).

**DNA.** Bases are modified and strands broken. Damage that is badly repaired leaves mutations.

Vitamin E, which sits in membranes, gives a hydrogen atom to the peroxyl radical. The radical it becomes is too sluggish to carry the chain on efficiently.

## Worked example 1: how far, how many

**Distance.** In a cell the hydroxyl radical lasts about $10^{-9}\unit{s}$. With the diffusion coefficient of a small molecule in water, $D \approx 2.3 \times 10^{-9}\unit{m^2/s}$, the typical distance covered is

$$
d = \sqrt{6Dt} = \sqrt{6 \times 2.3\times10^{-9} \times 10^{-9}}\unit{m} \approx 3.7\unit{nm} ,
$$

roughly the thickness of a membrane. Damage therefore falls where the radical is born, and the place of the iron decides the victim. Hydrogen peroxide lives far longer and can travel before it does harm.

**Chain length.** Suppose a peroxyl radical attacks the next lipid at a rate $g$ and is trapped by an antioxidant at a rate $t$. It attacks on average $g/t$ times before it is trapped, so each initial hit oxidises

$$
N = 1 + \frac{g}{t}
$$

lipids. If $g = t$, $N = 2$. If the antioxidant falls to a tenth, so does $t$, and $N = 1 + 10 = 11$: more than five times the damage from the same number of hits. **Check:** with very abundant antioxidant $N$ tends to 1, not to 0. A chain breaker limits the spread, but it does not prevent the first hit.

## Worked example 2: a poison with a threshold

The liver disposes of most **paracetamol** by harmless routes. A small part is converted, mainly by the enzyme CYP2E1, into a reactive product called NAPQI. This is an electrophile that binds sulphur groups; it is not itself a free radical. Glutathione binds it first. After an overdose glutathione runs out, NAPQI binds proteins, above all in mitochondria, and these then leak superoxide. Peroxynitrite forms, the inner membrane becomes permeable, ATP falls and the cell dies by necrosis.

A small model shows why the harm has a threshold. Give the cell 100 units of glutathione, let it make at most 10 units an hour, and let NAPQI use one unit each. After 4 hours:

| NAPQI per hour | Glutathione left | NAPQI bound to proteins |
|---|---|---|
| 8 | 100 | 0 |
| 20 | $100 - 4\times10 = 60$ | 0 |
| 40 | 0, reached at $100/30 = 3.3\unit{h}$ | $0.67 \times 30 = 20$ |

Doubling the load from 20 to 40 units an hour takes the bound amount from nothing to 20. **Check:** while NAPQI stays below 10 units an hour, the reserve never falls. A smaller reserve or slower synthesis brings the threshold closer. The numbers are invented to show the shape of the relation and must not be read as amounts of a drug. The antidote acetylcysteine is a precursor for new glutathione, which is the reasoning behind it.

## Misconceptions and limits

**"Free radicals are only harmful."** Neutrophils need them to kill, as people with an inherited lack of NADPH oxidase show by their severe infections. At low levels hydrogen peroxide and nitric oxide are also ordinary signals between and within cells.

**"So antioxidant tablets must protect."** Trials have not borne this out. In a meta-analysis of 53 randomised trials with low risk of bias and 241,883 adults, supplements of beta-carotene above usual dietary amounts went with a slightly higher mortality (relative risk 1.06, 95 % confidence interval 1.02 to 1.09), and so did vitamin E (1.03, 1.00 to 1.05). Possible reasons are that a supplement may not reach the place where radicals arise, and that signals and defences are blunted as well.

**"ROS and free radicals are synonyms."** Hydrogen peroxide has no unpaired electron.

**"Oxidised molecules prove the cause."** Dying cells produce oxidants whatever killed them. Markers of oxidation in a diseased tissue show that stress is present; to show that it came first takes other evidence.

**Limits of the models.** Rates are taken as constant and mixing as perfect. In a cell, trapping falls as the antioxidant is used up, and the lipids nearest the source are hit first.

## Place in the wiki

This page expands one of the four mechanisms listed under [cell injury and cell death](cell-injury-and-death.md). *Ischaemic and reperfusion injury* applies it to the return of blood, *leukocyte recruitment and phagocytosis* shows the same oxidants used as weapons, and *patterns of necrosis* describes what the dead tissue looks like.
