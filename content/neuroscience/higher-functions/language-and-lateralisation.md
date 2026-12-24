---
id: neuroscience/higher-functions/language-and-lateralisation
title: "Language and hemispheric lateralisation"
summary: "The cortical networks for language, including Broca's and Wernicke's areas, and functional differences between the two hemispheres."
prerequisites: [neuroscience/nervous-system-organisation/cerebral-cortex]
tags: [neuroscience, language, lateralisation, broca-area, wernicke-area, aphasia, handedness, split-brain]
aliases: [linguaggio e lateralizzazione emisferica, area di Broca e area di Wernicke, dominanza emisferica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "From Broca and Wernicke to the Neuromodulation Era: Insights of Brain Language Networks for Neurorehabilitation"
    author: "G. Nasios, E. Dardiotis, L. Messinis"
    url: "https://doi.org/10.1155/2019/9894571"
    license: "CC-BY-4.0"
    note: "History, classical model and its limits, dorsal and ventral streams, extent of Broca's patients' lesions, reorganisation after early damage."
  - title: "Gaussian Mixture Modeling of Hemispheric Lateralization for Language in a Large Sample of Healthy Individuals Balanced for Handedness"
    author: "B. Mazoyer, L. Zago, G. Jobard et al."
    url: "https://doi.org/10.1371/journal.pone.0101165"
    license: "CC-BY-4.0"
    note: "Counts of typical, ambilateral and strongly atypical lateralisation in 144 right-handers and 153 left-handers, used in the example and figure."
  - title: "Split-Brain: What We Know Now and Why This is Important for Understanding Consciousness"
    author: "E. H. F. de Haan, P. M. Corballis, S. A. Hillyard et al."
    url: "https://doi.org/10.1007/s11065-020-09439-3"
    license: "CC-BY-4.0"
    note: "Naming and matching across the midline after section of the corpus callosum, abilities of each hemisphere, what remains unified."
---
The two halves of the brain look almost like mirror images. Yet an injury to the left half often leaves a person struggling to speak, while the same injury on the right usually does not. Language was one of the first mental abilities to be traced to a part of the brain, and it is still the clearest case of **lateralisation**: a function that relies more on one hemisphere than on the other.

The words "more on" matter. Lateralisation is a matter of degree, it varies between people, and it does not split the mind into two characters.

## Two areas and a cable

In 1861 Paul Broca described a patient who understood what was said to him but could utter almost only one syllable, "tan". After his death a lesion was found in the lower part of the left frontal lobe. In the 1870s Carl Wernicke described the reverse: patients who spoke fluently, but in sentences that made little sense, and who did not understand others. Their damage was in the upper rear part of the left temporal lobe.

From this grew the classical model.

- **Broca's area**, the triangular and opercular parts of the left inferior frontal gyrus, prepares speech.
- **Wernicke's area**, the rear of the left superior temporal gyrus, recognises words.
- The **arcuate fasciculus**, an arched bundle of fibres, joins the two.

The loss of language through brain damage is called **aphasia**. The model predicts three forms:

| Damage | Speech | Understanding | Repeating a sentence |
|---|---|---|---|
| Broca's region | slow, effortful, few small words | relatively spared | poor |
| Wernicke's region | fluent, words wrong or invented | poor | poor |
| The connection | fluent, with sound errors | spared | **poor** |

The third, *conduction aphasia*, was deduced from the model: someone who understands and speaks, but cannot pass what is heard to what is said.

## From areas to streams

The scheme remains useful at the bedside but is too simple. Modern imaging and careful study of lesions have changed it in three ways.

1. **The areas are not single units.** Broca's area contains parts that respond selectively to language beside parts that take part in many demanding tasks. When the preserved brains of Broca's first patients were examined with modern methods, the damage turned out to reach much deeper than the area that bears his name.
2. **The network is larger.** It includes the middle and lower temporal lobe, the inferior parietal lobe, premotor cortex, basal ganglia, thalamus and cerebellum.
3. **Traffic runs on two routes.** In the *dual-stream* model, sounds are first analysed in the upper temporal lobes of both sides. Then
   - a **dorsal stream**, strongly on the left, turns sound into articulation: it serves speaking, repeating and learning new words;
   - a **ventral stream**, more evenly shared by both hemispheres, turns sound into meaning.

The model explains an old puzzle. Understanding single words often survives damage to the left side better than speaking does, since the ventral route has a partner on the right.

![Left, left hemisphere from the side, front on the left: Broca's region in the lower frontal lobe and Wernicke's region in the upper rear temporal lobe; a dorsal stream arches between them for sound to speech, and a ventral stream runs forward along the temporal lobe for sound to meaning. Right, bars of the organisation of language: right-handers 90 per cent typical left, 10 both sides, 0 strongly right; left-handers 78, 15 and 7](../../../figures/neuroscience/higher-functions/language-and-lateralisation.svg)

## Measuring the asymmetry

In a scanner one compares activity during a language task on the two sides. If $L$ and $R$ measure it, the **laterality index** is

$$
\mathrm{LI} = 100\,\frac{L-R}{L+R}.
$$

It runs from $+100$, all left, through $0$, equal, to $-100$, all right. *Example:* with $L = 75$ and $R = 25$ units, $\mathrm{LI} = +50$. Even this clearly left-sided person uses the right hemisphere for a quarter of the total. The value also depends on the task, the region and the threshold chosen, so indices from different studies cannot be compared directly.

## Worked example: handedness and language

In one study $297$ healthy people produced sentences silently in a scanner. Left-handers were recruited on purpose until they made up half the group.

| | Typical, left | Both sides | Strongly right |
|---|---|---|---|
| Right-handers (144) | 130 | 14 | 0 |
| Left-handers (153) | 120 | 23 | 10 |

**First result.** $120/153 = 78\,\%$ of the left-handers use mainly the left hemisphere, as right-handers do. Left-handers are *not* mirror images of right-handers.

**From the sample to the population.** About $10\,\%$ of people are left-handed, the value assumed in the study, so each row must be weighted:

- strongly right: $0.9\times0 + 0.1\times\frac{10}{153} = 0.65\,\%$;
- both sides: $0.9\times\frac{14}{144} + 0.1\times\frac{23}{153} = 8.75\,\% + 1.50\,\% = 10.3\,\%$;
- typical: $0.9\times\frac{130}{144}+0.1\times\frac{120}{153} = 81.3\,\%+7.8\,\% = 89.1\,\%$.

**Check.** $0.65 + 10.3 + 89.1 = 100\,\%$ within rounding. The raw count would have given $10/297 = 3.4\,\%$ for the first group, five times too much, because the sample was enriched.

**A surprise.** Of all people with language on both sides, $8.75/10.3 = 85\,\%$ are right-handed, although each single left-hander is more likely to belong there. There are simply many more right-handers.

**How sure is the zero?** None among $144$ does not mean never. If the true share were $p$, the chance of seeing none would be $(1-p)^{144}$, which drops below $5\,\%$ only for $p > 2.1\,\%$. Rare right-handers with language on the right are compatible with the data, and they are indeed known from people who had strokes.

## What the right hemisphere does

The right side is not silent. It contributes to the *melody* of speech, which carries irony and mood, and to following a story or a joke. It has advantages of its own: in many people it leads in recognising faces, in judging spatial relations and in directing attention. After a stroke, neglect of one half of space is about twice as common with damage on the right as on the left (38 % against 18 % in a systematic review).

## When the bridge is cut

The hemispheres exchange information mainly through the **corpus callosum**. It has been cut in some people with severe epilepsy that did not respond to other treatment, to stop seizures from spreading.

In daily life these people seem much as before. Special tests reveal the separation. An object shown briefly in the *right* half of the visual field reaches the left hemisphere, and is named. The same object shown on the *left* reaches the right hemisphere: the person may say that they saw nothing, or cannot name it, and yet the *left hand* picks it out by touch. The right hemisphere has recognised the object, but cannot say so.

Not everything is divided. Many of the people studied can report *that* something appeared, and roughly *where*, anywhere in the visual field, by voice or with either hand. Whether such a person has one stream of consciousness or two is still debated.

## The young brain can move language

When the left hemisphere is damaged around the time of birth, language often develops in the right one or in both. Such children usually speak far better than adults with similar damage. The left side therefore has an early *advantage*, not a monopoly. In adults the network also reorganises, but less completely.

## Common mistakes and limits

- **"People are left-brained or right-brained."** Single functions are lateralised, and to different degrees; whole personalities are not.
- **"Aphasia is a loss of intelligence."** It affects language. A person with aphasia may think clearly and be unable to show it in words.
- **"Aphasia is a problem of the mouth or the ears."** Signers can have it too, with similar lesions on the left. Slurred speech from weak muscles is a different thing, *dysarthria*.
- **"Broca's area produces speech."** Damage limited to it often causes only a passing disturbance.
- **"Left-handers have language on the right."** About one in fifteen did in the study above.
- **Limits.** Textbook types of aphasia are often mixed. A scan shows which regions take part, not which are indispensable. The three groups come from a statistical model of a continuous index, and other rules for the borders give other shares: when the same study simply split the scale at zero, 94 % of right-handers and 84 % of left-handers counted as typical.

## Place in the wiki

This page takes the areas of Broca and Wernicke from the [cerebral cortex](../nervous-system-organisation/cerebral-cortex.md) and follows them into a network. The crossing of the pathways, on which the split-brain tests depend, is explained in [divisions of the nervous system](../nervous-system-organisation/divisions-of-the-nervous-system.md). *Stroke and cerebral ischaemia* covers the most frequent cause of aphasia, and *Memory systems* the store of words and facts.
