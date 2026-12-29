---
id: developmental-biology/growth-and-form/regeneration
title: "Regeneration"
summary: "How planarians, hydras and salamanders rebuild lost parts, and what limits it in mammals."
prerequisites: [developmental-biology/patterning-and-differentiation/cell-differentiation, developmental-biology/patterning-and-differentiation/morphogen-gradients]
tags: [developmental-biology, regeneration, planarian, hydra, blastema, positional-information]
aliases: ["Rigenerazione", "Rigenerazione animale", "Epimorfosi e morfallassi"]
references:
  - title: "Appendage Regeneration in Vertebrates: What Makes This Possible?"
    author: "V. Daponte, P. Tylzanowski, A. Forlino"
    url: "https://doi.org/10.3390/cells10020242"
    license: "CC-BY-4.0"
    note: "Wound epidermis, blastema timing and cell origin in newts and axolotls, positional memory, nerves, macrophages, mammalian exceptions."
  - title: "Go ahead, grow a head! A planarian's guide to anterior regeneration"
    author: "S. Owlarn, K. Bartscherer"
    url: "https://doi.org/10.1002/reg2.56"
    license: "CC-BY-4.0"
    note: "Regeneration in some species only, neoblasts, wnt1 and notum at wounds, head or tail decision, effects of silencing beta-catenin-1 and APC."
  - title: "Embryonic origin of adult stem cells required for tissue homeostasis and regeneration"
    author: "E. L. Davies, K. Lei, C. W. Seidel, et al."
    url: "https://doi.org/10.7554/eLife.21052"
    license: "CC-BY-4.0"
    note: "Neoblasts as the only dividing somatic cells of adults, loss after irradiation, rescue by transplanting a single neoblast."
  - title: "Is Hydra Axis Definition a Fluctuation-Based Process Picking Up External Cues?"
    author: "M. A. Zhukovsky, S.-E. Sung, A. Ott"
    url: "https://doi.org/10.3390/jdb13030024"
    license: "CC-BY-4.0"
    note: "Size and cell number of Hydra, regeneration of fragments and aggregates as hollow balls, head organiser and Wnt."
  - title: "An evolutionarily-conserved Wnt3/β-catenin/Sp5 feedback loop restricts head organizer activity in Hydra"
    author: "M. C. Vogg, L. Beccari, L. Iglesias Ollé, et al."
    url: "https://doi.org/10.1038/s41467-018-08242-2"
    license: "CC-BY-4.0"
    note: "Abstract: head organiser made of an activator and an inhibitor; Sp5 represses Wnt3, and many heads form when Sp5 is silenced."
  - title: "The Potential of Nail Mini-Organ Stem Cells in Skin, Nail and Digit Tips Regeneration"
    author: "A. Pulawska-Czub, T. D. Pieczonka, P. Mazurek, K. Kobielak"
    url: "https://doi.org/10.3390/ijms22062864"
    license: "CC-BY-4.0"
    note: "Abstract: regrowth of digit tips in rodents and primates is limited to the region next to the nail."
  - title: "Planarian"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Planarian"
    license: "CC-BY-SA-4.0"
    note: "Neoblasts 20 % or more of the cells and the only dividing ones, new growth combined with morphallaxis, remodelling of old tissue, two-headed animals when the Wnt pathway is blocked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Cut a finger and the wound closes with a scar. Cut an axolotl's arm off at the elbow and, over weeks to months, a forearm, a wrist and a hand grow back, joined to the old stump in the right order. Cut a planarian flatworm into several pieces and most of them become whole worms.

Regrowing tissue is only half of the problem. The animal must also know *what* is missing: a hand and not a second elbow, a head at the front and not at the back. Regeneration is growth guided by positional information that adult cells still carry or can rebuild.

## Two routes to a missing part

**Regeneration** is the replacement of a lost body part by new tissue with the correct structure and position. It differs from *repair*, which closes a gap without restoring the pattern. Two routes are usually distinguished:

- **Epimorphosis**: cells gather and divide at the wound, forming a mound called a **blastema**, and the new part grows out of it.
- **Morphallaxis**: the tissue that remains is re-patterned, so that existing cells take on new positions and roles, with little need for growth.

These are ends of a range. Salamander limbs lie near the first, *Hydra* near the second, and planarians use both.

## Planarians: stem cells and polarity

In *Schmidtea mediterranea*, the cells for new tissue come from **neoblasts**, roughly 20 to 30 per cent of all cells in the body. They are the only somatic cells that divide in the adult. Strong irradiation destroys them, and the animal can then neither regenerate nor replace its worn cells, and dies. In some experiments a single transplanted neoblast has repopulated such a host, so at least some neoblasts are pluripotent.

Neoblasts supply cells but do not by themselves decide what to build. A large part of that decision lies in the Wnt pathway, which acts through β-catenin. Within about six hours of a cut, muscle cells near the wound switch on *wnt1* and *notum*. The Notum protein inhibits Wnt signalling, and *notum* is expressed more strongly at wounds that face forwards. In short:

- low Wnt signalling at a wound leads to a head;
- high Wnt signalling leads to a tail.

Silencing *β-catenin-1* makes heads form even at wounds facing backwards. Silencing *APC*, whose product helps to destroy β-catenin, makes tails form at both ends. The fragment also remodels its old tissue to fit a much shorter body.

![Left: a middle fragment of a planarian forms a head where notum keeps Wnt signalling low and a tail where Wnt signalling is high; when the Wnt pathway is blocked, heads form at both ends. Right: computed model of head inhibition in Hydra with illustrative values. After the head is removed at position 0.2, the inhibitor is shown half a lifetime later; it has fallen below the head-forming tendency at the cut (red dot) but not lower down.](../../../figures/developmental-biology/growth-and-form/planarian-polarity-and-graded-head-inhibition.svg)

## Hydra: why one head and not many

*Hydra* is a tube about 1 cm long with a head and tentacles at one end and a foot at the other. Its body column can make a head at many levels, yet an intact animal has one. The classical explanation uses two quantities that both decline from head to foot: a tendency to form a head, $A(x)$, which changes slowly, and an inhibition $I(x)$, which depends on the existing head and disappears quickly without it. A head can form only where

$$
A(x) > I(x).
$$

Suppose the inhibition is carried by a substance made at the head, which spreads with diffusion coefficient $D$ and is lost at rate $k$. In the body

$$
\frac{\partial I}{\partial t} = D\,\frac{\partial^2 I}{\partial x^2} - kI ,
$$

with decay length $\lambda = \sqrt{D/k}$, as for any [morphogen gradient](../patterning-and-differentiation/morphogen-gradients.md). For a body of length $L$ whose foot end lets nothing through, the steady profile is

$$
I(x) = I_0\,\frac{\cosh\big((L-x)/\lambda\big)}{\cosh(L/\lambda)} .
$$

Now remove the head. The source is gone, and $I$ falls everywhere while $A$ barely changes. Take $\lambda = 0.5L$ and, for illustration, $A = 0.5\,I$ at every point of the intact animal, so that no second head can form.

1. If the inhibitor were only lost and did not spread, $I$ would fall as $e^{-kt}$ and drop below $A$ after $\ln 2/k = 0.69$ lifetimes, at the same moment everywhere. Nothing would mark the place for the head.
2. With diffusion, the inhibitor also flows from the cut end, where it is most concentrated, towards the foot. Solving the equation numerically for a cut at $x = 0.2L$, the condition $A > I$ is met first at the cut end, after $0.28$ lifetimes.
3. The new head starts to make inhibitor again, before the lower regions are released, and the system returns to one head.

A cut at $0.4L$ gives $0.35$ lifetimes and one at $0.6L$ gives $0.51$: in the model, the closer the cut to the old head, the sooner a head returns.

**Check.** Integrate the equation over the remaining piece. With no flux at its ends the diffusion term vanishes, so the total inhibitor must fall exactly as $e^{-kt}$; at $kt = 0.5$ the numerical solution gives $0.607$ of the initial amount, equal to $e^{-0.5}$. The opposite limit also makes sense. If $k = 0$ after the cut, the inhibitor only evens out, to $0.39\,I_0$. This stays above the value of $A$ at the cut, $0.34\,I_0$, so no head forms. In this model, regeneration needs an inhibitor that does not last.

Wnt signalling, including Wnt3, drives head formation, and it switches on the transcription factor Sp5, which in turn represses *Wnt3*. When *Sp5* is silenced, animals with many heads appear. But Sp5 acts inside cells and does not itself diffuse, so the model's $I$ should be read as an effective quantity.

## Rebuilding without growth: an estimate

A *Hydra* of 1 cm has about $10^5$ cells. A fragment or a clump of about $10^4$ cells can round up into a hollow ball and become a small, complete animal in a few days. How long will it be if no cell divides?

The wall is a sheet of roughly constant thickness, so cell number scales with area, that is, with length squared if the proportions are kept:

$$
\frac{\ell}{\ell_0} = \sqrt{\frac{10^4}{10^5}} \approx 0.32 , \qquad \ell \approx 3\ \unit{mm}.
$$

A solid body would give the cube root instead, $0.46$. The result is an animal about a third as long with the right proportions, obtained by re-patterning.

## Salamander limbs: a blastema with a memory

After amputation in a newt or an axolotl, the steps are these.

1. Epidermis covers the wound within hours and thickens into an **apical epidermal cap**, which signals to the tissue below.
2. Within days, cells collect under the cap and form the blastema. Some are resident stem cells; others are mature cells that have **dedifferentiated**, losing specialised features and dividing again.
3. The blastema grows, and its cells differentiate into the missing segments.

The blastema is not a uniform mass of pluripotent cells. In the axolotl most of its cells stay close to their origin: muscle precursors make muscle, while connective tissue cells are more flexible and can form cartilage and bone. Species differ too. Newts can obtain new muscle from dedifferentiating muscle fibres, whereas axolotls rely on stem cells marked by PAX7.

Cells also keep a **positional memory** along the limb. A wrist blastema grafted on an upper-arm stump forms a hand, while the stump supplies the segments in between. Retinoic acid can reset that memory, so that a wrist blastema builds a whole limb. Growth further depends on nerves, which supply factors that the blastema needs, and on macrophages: if these are removed early, the limb fails to regenerate.

## What limits mammals

Mammals do regenerate some things. Blood, gut lining and epidermis are renewed from stem cells, and the liver recovers its mass, as described in [tissue regeneration and repair](../../pathology/inflammation-and-repair/tissue-regeneration-and-repair.md). Deer regrow antlers every year, spiny mice close holes in their ears with little scarring, and young mice and children can regrow a fingertip when enough of the nail region remains. What is missing is the replacement of a whole limb. Several differences are thought to contribute:

- the wound is closed quickly by fibrosis, and a scar takes the place where a blastema might form;
- mature cells such as muscle fibres rarely re-enter the cell cycle, and the controls that stop them also help to restrain tumours;
- immune cells respond differently, with macrophages more inclined to promote scarring.

None of these has been shown to be the single cause, and restoring one of them has not produced a whole mammalian limb.

## Common mistakes

- **"Any piece of any flatworm regrows."** Ability varies widely among planarian species, and some cannot rebuild a head from a posterior piece.
- **"Blastema cells are embryonic stem cells."** Most vertebrate blastema cells have a restricted fate.
- **"Regeneration simply replays development."** Many genes are reused, but the start is an adult stump.
- **"Simple animals regenerate, complex ones do not."** Salamander limbs are as elaborate as ours, and many invertebrates regenerate poorly. How often the ability was lost or gained is debated.
- **Taking the model values literally.** $A/I$ and $\lambda$ were chosen, not measured.

## Connections

Regeneration asks adult cells to repeat, reverse or bypass [cell differentiation](../patterning-and-differentiation/cell-differentiation.md), and it reads position from gradients such as those in [morphogen gradients](../patterning-and-differentiation/morphogen-gradients.md). A local activator and a spreading inhibitor are the starting point of *Turing patterns*. The signals of the blastema overlap with those of *Limb development*; neoblasts are a case of *Stem cells*.
