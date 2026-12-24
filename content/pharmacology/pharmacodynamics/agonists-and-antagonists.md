---
id: pharmacology/pharmacodynamics/agonists-and-antagonists
title: "Agonists and antagonists"
summary: "How full, partial and inverse agonists activate receptors to different degrees, and how competitive, non-competitive and irreversible antagonists block them."
prerequisites: [pharmacology/pharmacodynamics/drug-receptor-interactions]
tags: [pharmacology, pharmacodynamics, receptors, efficacy, agonist, antagonist]
aliases: [agonisti e antagonisti, agonisti e antagonisti recettoriali, antagonismo competitivo]
references:
  - title: "Receptor antagonist"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Receptor_antagonist"
    license: "CC-BY-SA-4.0"
    note: "Kinds of antagonist and their effect on the curve; phenoxybenzamine, memantine, naloxone, buprenorphine; H1 antihistamines as inverse agonists."
  - title: "Adenosine Receptor Profiling Reveals an Association between the Presence of Spare Receptors and Cardiovascular Disorders"
    author: "E. Fenouillet, G. Mottola, N. Kipson, F. Paganelli, R. Guieu, J. Ruf"
    url: "https://doi.org/10.3390/ijms20235964"
    license: "CC-BY-4.0"
    note: "Receptor reserve; its detection with irreversible antagonists; partial agonists that act as full agonists where a reserve exists."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Many keys go into the same lock, but not every key turns it. One opens the door fully. Another turns part of the way and sticks. A third fits, does not turn, and as long as it stays there no other key can be used.

Drugs at a receptor differ in the same way. How readily a drug *binds* is its **affinity**, the subject of [drug-receptor interactions](drug-receptor-interactions.md). How far it *activates* the receptor once bound is its **efficacy**. A drug that activates is an **agonist**. A drug that binds and blocks the action of an agonist is an **antagonist**. The two properties are separate, and most of this page follows from that.

## Receptors that switch on by themselves

The lock picture misses one thing. Many receptors flicker between a resting shape $\mathrm R$ and an active shape $\mathrm R^*$ with no ligand present. This is **constitutive activity**. A ligand does not create the active shape; it shifts the balance by binding one shape better than the other. This is the **two-state model**.

**Step 1: no ligand.** Let $L_0 = [\mathrm R^*]/[\mathrm R]$ be the balance of the empty receptor.

**Step 2: binding.** A ligand A binds $\mathrm R$ with dissociation constant $K$ and $\mathrm R^*$ with $K^*$. Mass action gives

$$
[\mathrm{AR}] = [\mathrm R]\,x, \qquad
[\mathrm{AR}^*] = [\mathrm R^*]\,\frac{[\mathrm A]}{K^*} = [\mathrm R]\,L_0\,\alpha x,
\qquad x = \frac{[\mathrm A]}{K},\quad \alpha = \frac{K}{K^*} .
$$

The number $\alpha$ is the preference for the active shape.

**Step 3: the active share.** Divide the active forms by all four forms; $[\mathrm R]$ cancels:

$$
f = \frac{[\mathrm R^*] + [\mathrm{AR}^*]}{[\mathrm R] + [\mathrm{AR}] + [\mathrm R^*] + [\mathrm{AR}^*]}
= \frac{L_0(1+\alpha x)}{1 + x + L_0(1+\alpha x)} .
$$

**Step 4: the two ends.** Without ligand $f = L_0/(1+L_0)$. With the receptor saturated, $x\to\infty$, $f = \alpha L_0/(1+\alpha L_0)$. The ligand has multiplied the balance by $\alpha$.

Take $L_0 = 0.1$, an invented value, so that 9 % of the empty receptors are active:

| $\alpha$ | active share at saturation | name |
|---|---|---|
| 100 | 91 % | **full agonist** |
| 10 | 50 % | **partial agonist** |
| 1 | 9 %, unchanged | **neutral antagonist** |
| 0.1 | 1 % | **inverse agonist** |

An inverse agonist lowers activity below its resting level. If the receptor has no measurable resting activity, there is nothing to lower, and the inverse agonist looks like a plain antagonist. That is why many drugs first called antagonists were later reclassified. The antihistamines acting at the H1 receptor are an example.

![Left: share of active receptors against ligand concentration for four ligands. From 9 percent without ligand a full agonist raises it to 91 percent, a partial agonist to 50 percent, a neutral antagonist leaves it at 9 percent, an inverse agonist lowers it to 1 percent. Right: effect of a full agonist against its concentration. A competitive antagonist at nine times its dissociation constant moves the curve tenfold to the right with the same maximum; putting 60 percent of the receptors out of action lowers the maximum to 40 percent.](../../../figures/pharmacology/pharmacodynamics/agonist-antagonist-curves.svg)

## Partial agonists: helper and rival

At full occupancy a **partial agonist** still gives less than the greatest response the tissue can produce. Buprenorphine at the µ opioid receptor is a well-known case.

Suppose for simplicity that the effect is proportional to activated receptors, that a full agonist F counts 1 per occupied receptor, and that a partial agonist P counts 0.5. Keep P at nine times its dissociation constant.

- *P alone* occupies 90 % of the receptors: effect $0.5\times 90 = 45\,\%$.
- *Little F* ($0.1K_F$) alone gives 9 %. With P present the total is 46 %. The partial agonist **adds** effect.
- *Much F* ($9K_F$) alone gives 90 %. With P present each occupies 47.4 %, and the effect is $47.4 + 23.7 = 71\,\%$. The partial agonist **takes away** effect.

The same molecule therefore acts as an agonist or as an antagonist, depending on what else is at the receptor.

"Partial" also depends on the tissue. Where there is a large receptor reserve, a partial agonist may reach the full response. Prenalterol, a ligand of β1 adrenoceptors, has been reported as full agonist, partial agonist and antagonist in different tissues.

## Competitive antagonism, derived

A **competitive antagonist** B binds reversibly to the same site as the agonist A, so that a receptor carries A, or B, or neither.

**Step 1: two equilibria.** With dissociation constants $K_A$ and $K_B$,

$$
[\mathrm{AR}] = [\mathrm R]\frac{[\mathrm A]}{K_A}, \qquad [\mathrm{BR}] = [\mathrm R]\frac{[\mathrm B]}{K_B} .
$$

**Step 2: conservation.** All receptors are free or carry one of the two:

$$
[\mathrm R]_T = [\mathrm R]\left(1 + \frac{[\mathrm A]}{K_A} + \frac{[\mathrm B]}{K_B}\right) .
$$

**Step 3: occupancy by the agonist.** Divide $[\mathrm{AR}]$ by $[\mathrm R]_T$ and multiply above and below by $K_A$:

$$
\theta_A = \frac{[\mathrm A]}{[\mathrm A] + K_A\left(1 + \dfrac{[\mathrm B]}{K_B}\right)} .
$$

This is the **Gaddum equation**. It is the old occupancy equation with one change: $K_A$ is multiplied by

$$
r = 1 + \frac{[\mathrm B]}{K_B} .
$$

To obtain the occupancy it had before, the agonist needs a concentration $r$ times higher, *whatever* that occupancy was. So on a logarithmic axis the whole curve moves to the right by $\log_{10} r$, without change of shape or maximum. The block can be overcome: it is **surmountable**. The factor $r$ is the *dose ratio*.

## Worked example

Take an agonist with $K_A = 100$ nmol/L and a competitive antagonist with $K_B = 2$ nmol/L (invented values). The antagonist is present at 18 nmol/L, so $r = 1 + 18/2 = 10$.

| agonist | $\theta_A$ without B | $\theta_A$ with B | occupied by B |
|---|---|---|---|
| 1 µmol/L | 90.9 % | $1000/(1000+1000) = 50.0\,\%$ | 45.0 % |
| 10 µmol/L | 99.0 % | $10\,000/(10\,000+1000) = 90.9\,\%$ | 8.2 % |

Ten times more agonist brings back exactly the 90.9 % of the first row.

**Checks.** With $[\mathrm B]=0$, $r=1$ and the ordinary equation returns. With $[\mathrm B] = K_B$, $r=2$: an antagonist that would occupy half of the receptors by itself is offset by doubling the agonist. In the first row the free receptors are $100 - 50 - 45 = 5\,\%$, and $[\mathrm A]/K_A = 10$ times this is 50 %, as it should be.

Naloxone, which competes at opioid receptors, belongs here. How much agonist it displaces depends on both concentrations and both affinities.

## Blocks that more agonist does not lift

**Irreversible antagonists** bind so firmly, often by a covalent bond, that they do not leave on the time scale of interest. Adding agonist cannot displace them. If a share $q$ of the receptors is still in working order, the agonist can occupy at most this share, and $\theta_A$ becomes $q[\mathrm A]/([\mathrm A]+K_A)$. With effect proportional to occupancy the maximum falls to $q$ and the midpoint stays. Phenoxybenzamine blocks α adrenoceptors in this way; function returns as new receptors are made.

**Non-competitive antagonists** in the narrower sense bind at another site, an *allosteric* one, or act on a later step, and prevent the response even while the agonist is bound. Here too the maximum typically falls.

**Uncompetitive antagonists** need the receptor to be activated before they can bind. Memantine at the NMDA receptor is the standard example. Such a block grows with the activity of the receptor.

A receptor reserve changes the picture. In isolated rat and guinea pig atria, an irreversible antagonist left only about 2 % of the adenosine A1 receptors in working order, yet a full agonist still produced nearly its full effect, at higher concentrations. The curve had moved to the right, as with a competitive antagonist. Its shape alone does not prove the mechanism.

## Misconceptions and limits

- *"An antagonist has the opposite effect of the agonist."* A neutral antagonist has no effect of its own on the receptor. What is seen in the body is the loss of the natural messenger's action, and it can be large if that messenger was active.
- *"A partial agonist is a weak binder."* Its ceiling says nothing about affinity.
- *"A competitive antagonist lowers the maximum."* At equilibrium it does not. If it leaves slowly and the agonist is present only briefly, however, equilibrium is not reached and the maximum can fall.
- **Limits.** The two-state model is the simplest that works. Real receptors have several active shapes, and a ligand may favour one signalling pathway over another. The term *non-competitive* is used by some authors for irreversible drugs too, so its definition should be checked in each text.

## Place in the wiki

This page adds activation and rivalry to the [binding equation](drug-receptor-interactions.md); the signals that follow are described in [receptors and second messengers](../../physiology/cell-physiology/receptors-and-second-messengers.md). How efficacy and receptor reserve shape the measured curve, and how $K_B$ is read from its shift, is the subject of *the dose-response relationship*. The decline of an agonist's action with time belongs to *tolerance and receptor desensitisation*.
