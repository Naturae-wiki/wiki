---
id: zoology/animal-behaviour/proximate-and-ultimate-causes-of-behaviour
title: "Proximate and ultimate causes of behaviour"
summary: "Four different answers to why an animal does something: mechanism, development, function and evolution."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/natural-selection]
tags: [zoology, animal-behaviour, ethology, tinbergen, adaptation]
aliases: [cause prossime e remote del comportamento, le quattro domande di Tinbergen]
references:
  - title: "Tinbergen's four questions: Two proximate, two evolutionary"
    author: "Randolph M. Nesse"
    url: "https://doi.org/10.1093/emph/eoy035"
    license: "CC-BY-4.0"
    note: "The four questions of 1963, their modern names, the two-by-two table, Mayr's distinction and the objections to the word ultimate."
  - title: "Bird vocalization"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bird_vocalization"
    license: "CC-BY-SA-4.0"
    note: "Syrinx, HVC and RA pathway, androgens, stages of song learning, isolated and deafened birds, territory and mate attraction, singing females."
  - title: "Biology 2e, Behavioral Biology: Proximate and Ultimate Causes of Behavior"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66699/index.cnxml"
    license: "CC-BY-4.0"
    note: "Imprinting of ducklings, also on humans; red belly of male sticklebacks and attacks on red models."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Why does a blackbird sing in spring? One biologist says: because longer days have raised its hormone levels. Another: because it learned the song as a young bird. A third: because singing keeps rivals away and attracts a mate. A fourth: because it descends from birds that sang. They seem to disagree, yet all four may be right. They have heard four different questions in the one word *why*.

Keeping these questions apart is the first tool of the study of behaviour. Many old quarrels, such as "is it hormones or is it adaptation?", come from setting an answer to one question against an answer to another.

## The four questions

A **proximate** cause lies within the life of the individual: how the behaviour is produced. An **ultimate** cause lies in the history of the population: how the behaviour came to be common. The biologist Ernst Mayr made this distinction prominent. In 1963 the ethologist Niko Tinbergen divided each half in two, and the result is known as **Tinbergen's four questions**.

| | How it is now | How it came to be |
|---|---|---|
| **Proximate** | **Mechanism:** which stimuli, nerves, hormones and muscles produce it? | **Development:** how do genes and experience build it during life? |
| **Ultimate** | **Function:** how do differences in the behaviour affect survival and reproduction? | **Evolution:** from what earlier behaviour did it arise, and in which ancestors? |

The table has two axes. The rows separate the individual from the population. The columns separate a state from a history. Function belongs to the ultimate row because it connects to [natural selection](../../evolutionary-biology/mechanisms-of-evolution/natural-selection.md): if variants of a behaviour differ in the number of offspring they leave, and the differences are partly inherited, the behaviour of the population changes.

## One behaviour, four answers: bird song

**Mechanism.** Song is made by the *syrinx*, an organ at the base of the windpipe. A chain of brain regions drives it: in songbirds a region called HVC controls another called RA, which controls the motor neurons of the syrinx. In many species of the temperate zone lengthening days raise the level of testosterone, which acts on these regions and makes singing more likely. Evidence comes from recording, lesions and hormone treatment.

**Development.** A young songbird first memorises the song of an adult, then practises, comparing its own voice with the memory, until the song settles into a stable form. Some species, such as canaries, can still develop new songs as adults. Chaffinches (*Fringilla coelebs*) raised alone do sing, but a simpler and abnormal song; birds deafened before their song is stable also develop an abnormal one. So hearing others and hearing oneself both matter, and so does an inherited readiness. Evidence comes from changing the conditions in which young animals grow.

**Function.** The two main effects of song are to keep rivals out of a territory and to attract mates. Evidence comes from experiments that alter the behaviour and measure the result. If a male is removed and a loudspeaker plays his song, do rivals take longer to move in than into a silent territory? If so, sound alone, without the bird, has the effect.

**Evolution.** This question is answered by comparing species on a *phylogenetic tree*. Songbirds, parrots and hummingbirds learn their vocalisations; most other groups of birds, as far as is known, need no model to copy. Learning therefore probably arose more than once from calls that were not learned, although biologists still debate how many times it was gained or lost.

No answer replaces another. A complete account of testosterone says nothing about whether singing raises the number of young; proof that it does says nothing about which nerves are involved.

![Left: bars on a logarithmic time axis show the approximate span each question looks at for bird song: mechanism from hundredths of a second to a year, development from days to a couple of years, function over one or several generations, evolution up to tens of millions of years. Right: a computed model in which the benefit of singing levels off while the cost grows in proportion to the hours; their difference is greatest at 2.4 hours a day](../../../figures/zoology/animal-behaviour/four-questions-and-song-model.svg)

## Worked example: what a functional explanation predicts

A functional explanation should risk a prediction. Take a simple model, with invented numbers, of a male that sings $h$ hours a day. The first hours do most to attract a mate and deter rivals, so the benefit levels off. Each hour costs feeding time and exposes him to predators, so the cost grows in proportion to $h$. In young raised per season,

$$
W(h) = B\,(1 - e^{-h/h_0}) - c\,h ,
$$

with $B = 3$ young, $h_0 = 1.5\unit{h}$ and $c = 0.4$ young per daily hour. At the maximum the slope is zero:

$$
\frac{\dd W}{\dd h} = \frac{B}{h_0}\,e^{-h/h_0} - c = 0
\quad\Rightarrow\quad e^{-h/h_0} = \frac{c h_0}{B}
\quad\Rightarrow\quad h^* = h_0 \ln\frac{B}{c\,h_0} .
$$

The second derivative, $-(B/h_0^2)\,e^{-h/h_0}$, is negative, so this is a maximum. Numerically $h^* = 1.5\ln 5 = 2.4\unit{h}$, with a benefit of $2.40$, a cost of $0.97$ and a net gain of $1.43$ young.

**Predictions.** If predators become common and $c$ doubles to $0.8$, then $h^* = 1.5 \ln 2.5 = 1.4\unit{h}$: the males that leave most young now sing less. **Limiting case.** If $c h_0 \ge B$, that is $c \ge 2$, even the first minute costs more than it brings and the best choice is silence. If singing did not decline where the risk is higher, the model, or the function assumed in it, would be in doubt.

The bird solves no equation. It follows proximate rules, such as "sing when the days are long and no hawk is in sight". Selection has acted on variation in those rules. The two levels meet here: function predicts what the rules should achieve, and mechanism shows what the rules are.

## Check: when the rule misfires

If proximate and ultimate causes are truly different, they should come apart in unusual conditions. They do.

Newly hatched ducklings follow the first large moving object they see and form a bond with it. In nature this is almost always their mother, who protects them. If the first thing is a person, they follow the person. The mechanism works as usual, but the function fails. The duckling does not follow "in order to be protected"; it follows because of a rule that, in its ancestors, usually led to protection.

Male three-spined sticklebacks (*Gasterosteus aculeatus*) offer the same lesson. In the breeding season they attack rivals, which have red bellies. In experiments they also attack crude models that hardly resemble a fish, if the lower half is red. The stimulus is "red below"; the advantage is driving off rivals.

Such errors are valuable evidence about mechanism, because they show which features of the world the animal responds to.

## Common mistakes and limits

- **"Ultimate means more important or final."** It means more distant in time. Because the word misleads, many authors now write *evolutionary* instead.
- **"The animal does it in order to have more young."** Function is an effect of past selection, not an intention. A bird may be motivated to sing; it need not know about offspring.
- **"Development is the genes, evolution is the environment"**, or the reverse. Genes and environment both take part in development, and evolution changes how they interact.
- **"Learned behaviour has no evolutionary explanation."** What an animal learns, from whom and at what age has itself evolved.
- **"Everything has a function."** A behaviour may be a side effect of another trait, or a legacy of conditions that have changed. Function must be tested, not told as a plausible story.
- **"Proximate means how, ultimate means why."** A handy first rule, but each of the four can be put as a "why" and as a "how".
- The boundary is not perfect. Behaviour that an animal learns can change the selection acting on its descendants, so some biologists stress that causes run in both directions.

## Connections

The function of a behaviour is studied with the ideas of [natural selection](../../evolutionary-biology/mechanisms-of-evolution/natural-selection.md) and *fitness and adaptation*. The next pages each take up part of the table. *Innate and learned behaviour* looks at development, *animal communication* at how signals work and why they stay reliable, *animal migration* at the compass mechanisms and the advantage of the journey. *Optimal foraging* develops models of cost and benefit like the one above and tests them with real animals, and *mating systems and parental care* asks why the two sexes often behave differently.
