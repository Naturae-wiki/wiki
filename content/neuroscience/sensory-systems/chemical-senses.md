---
id: neuroscience/sensory-systems/chemical-senses
title: "Taste and smell"
summary: "The chemical senses: taste receptor cells for the basic tastes and olfactory receptor neurons with their many odorant receptors."
prerequisites: [neuroscience/sensory-systems/sensory-transduction]
tags: [neuroscience, taste, smell, olfaction, taste-buds, odorant-receptors, olfactory-bulb, combinatorial-code]
aliases: [gusto e olfatto, sensi chimici, olfatto]
references:
  - title: "Topographic organization in the olfactory bulb"
    author: "C. Lodovichi"
    url: "https://doi.org/10.1007/s00441-020-03348-w"
    license: "CC-BY-4.0"
    note: "Olfactory transduction through cyclic AMP, one receptor per neuron, convergence on glomeruli, mitral and tufted cells, regeneration."
  - title: "The human olfactory transcriptome"
    author: "T. Olender, I. Keydar, J. M. Pinto et al."
    url: "https://doi.org/10.1186/s12864-016-2960-3"
    license: "CC-BY-4.0"
    note: "Counts of intact and disrupted odorant receptor genes in the human genome."
  - title: "Alteration, Reduction and Taste Loss: Main Causes and Potential Implications on Dietary Habits"
    author: "D. Risso, D. Drayna, G. Morini"
    url: "https://doi.org/10.3390/nu12113284"
    license: "CC-BY-4.0"
    note: "Papillae and taste buds, the obsolete tongue map, receptor types, flavour, reported taste loss that is loss of smell, TAS2R38."
  - title: "Stem Cells and Cell-Free Therapies for Olfactory Epithelium Regeneration: Insights from Experimental Models"
    author: "K.-I. Yi, J.-H. Park, S.-D. Kim, S. J. Mun, K.-S. Cho"
    url: "https://doi.org/10.3390/ijms26189024"
    license: "CC-BY-4.0"
    note: "Basal cells and lifelong renewal, targets of the olfactory bulb in the cortex, primary route that bypasses the thalamus."
  - title: "Converging Signaling Networks Drive Taste Bud Morphogenesis, Turnover, and Regeneration"
    author: "I. Y. Jo, J.-W. Kim, J. K. Kim, J.-O. Shin"
    url: "https://doi.org/10.3390/ijms27135644"
    license: "CC-BY-4.0"
    note: "Size, turnover and cell types of taste buds, nerves that supply them, degeneration after a nerve is cut."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Hold your nose and put a fruit sweet on your tongue. You notice that it is sweet, perhaps sour, and little else. Let go of your nose, and strawberry or lemon arrives at once. The tongue gave you a short answer from a short list. The nose gave you one of thousands.

Both senses detect molecules by contact, so they are called **chemical senses**. They solve different problems. Taste judges what is about to be swallowed: is it food, is it spoiled, might it be poison? A few categories are enough. Smell must recognise mixtures of volatile substances that nobody could list in advance. The two sets of receptors are built accordingly.

## Taste: a few questions

Taste cells sit in **taste buds**, clusters of about $50$ to $100$ cells. Most buds lie in small bumps of the tongue, the *papillae*, and others in the palate and throat. Five basic tastes are usually distinguished, and each has its own detector.

| Taste | Typical signal | Detector |
|---|---|---|
| sweet | sugars | receptor made of TAS1R2 and TAS1R3 |
| umami | glutamate and other amino acids | receptor made of TAS1R1 and TAS1R3 |
| bitter | many unrelated substances, some toxic | about $25$ receptors of the TAS2R family |
| sour | acids | $\text{H}^+$ channel, OTOP1 |
| salty | sodium | probably a $\text{Na}^+$ channel (ENaC), at least in rodents |

The table hides two different mechanisms.

- **Sour and salty: the ion is the signal.** $\text{H}^+$ or $\text{Na}^+$ flows through a channel into the cell and depolarises it directly.
- **Sweet, umami and bitter: the molecule stays outside.** It binds to a G protein-coupled receptor. An enzyme then makes the messenger $\text{IP}_3$, which releases $\text{Ca}^{2+}$ from stores inside the cell. The $\text{Ca}^{2+}$ opens a channel called TRPM5, and the cell depolarises.

Three types of cell share the work. **Type II** cells detect sweet, umami or bitter, normally one of the three each. **Type III** cells detect sour. **Type I** cells wrap and support the others. Unlike hair cells or photoreceptors, taste cells do fire action potentials. Type II cells then do something unusual: they have no synaptic vesicles, and their transmitter, **ATP**, leaves through a large channel in the membrane.

**Why is one bitter cell given many receptors?** A single bitter cell can carry a large part of the $25$ types. It therefore responds to many poisons but cannot say which one it met. For the decision "spit it out" this is no loss.

Signals from the front of the tongue travel in a branch of the *facial* nerve and those from the back in the *glossopharyngeal* nerve. They reach the *nucleus of the solitary tract* in the medulla, then the thalamus, then the **insula** and the cortex next to it.

## Smell: a pattern across many lines

High in the nose lies a patch of **olfactory epithelium**. Its receptor cells are true neurons. Each sends hair-like *cilia* into the mucus, and a thin axon through a perforated plate of the skull (the *cribriform plate*) into the **olfactory bulb** of the brain.

1. An odorant dissolves in the mucus and binds to an **odorant receptor** on the cilia, a G protein-coupled receptor.
2. The G protein activates adenylyl cyclase, which makes **cyclic AMP**.
3. Cyclic AMP opens channels that let in $\text{Na}^+$ and $\text{Ca}^{2+}$. The neuron depolarises and fires.

(In [photoreceptors](sensory-transduction.md) a related messenger falls and channels close. Here the messenger rises and channels open.)

The human genome contains $857$ genes of this family, of which $391$ were counted as intact; the rest are disrupted copies. A mouse has about $1000$ working ones. Two rules organise them:

- **One neuron, one receptor.** Each neuron uses only one of the genes.
- **One glomerulus, one receptor.** The axons of all neurons with the same receptor, scattered through the epithelium, meet in the same few round knots of the bulb, the **glomeruli**. Each output neuron of the bulb (**mitral** or **tufted** cell) draws its main input from a single glomerulus.

![Left, a computed example with eight receptor types and three odours. Odour 1 activates types a and d, odour 2 activates b, d and g, odour 3 activates c, f and h; a stronger dose of odour 3 also activates g. Middle, neurons of types a, b and c lie scattered in the nose; their axons cross the skull and are sorted so that each type ends in its own glomerulus. Right, a taste bud opening to the saliva, with a type II cell for sweet, umami or bitter, a supporting type I cell and a type III cell for sour](../../../figures/neuroscience/sensory-systems/chemical-senses.svg)

Receptors are not matched one to one with odours. One receptor recognises several odorants, one odorant activates several receptors, and different odorants activate different *combinations*. This is the **combinatorial code**, found in the mouse by Malnic and colleagues in 1999. The left part of the figure imitates it with invented sensitivities.

### Worked example: counting patterns

Suppose a receptor type is simply active or silent, and take $391$ types. How many odours could be told apart?

- If each odour had *its own* receptor: $391$.
- If each odour activated exactly *two*: $\binom{391}{2} = \dfrac{391 \times 390}{2} = 76\,245$.
- If each activated exactly *three*: $\binom{391}{3} = \dfrac{391 \times 390 \times 389}{6} \approx 9.9$ million.

Combination turns a list of hundreds into millions.

**Limiting case.** If all receptors were in *one* cell type, as with bitter taste, only one message would be left, however many receptors there were. The gain comes from keeping the lines separate, and that is what the two rules achieve.

**What the count does not say.** It is the number of possible patterns, not of odours that people can distinguish. Receptors overlap in what they bind, responses are graded and noisy, and similar patterns are confused. Published estimates of the number of odours we can tell apart depend strongly on the assumptions made.

The convergence has a second benefit. If $n$ neurons report the same receptor with independent noise, their average is $\sqrt{n}$ times less noisy; for $n = 100$, ten times. Weak odours can be picked out of the background.

Concentration can also change the code. In the figure a stronger dose of odour 3 recruits one more type. This may be why some substances smell different when they are concentrated.

## To the cortex, and flavour

From the bulb, axons run directly to the **piriform cortex**, the *amygdala* and the *entorhinal cortex*, which leads to the hippocampus. Smell is unusual among the senses because this first route to the cortex does not pass through the thalamus. The close links with regions for emotion and memory are often proposed as the reason why a smell can recall a scene so vividly.

What we call the *taste* of food is mostly **flavour**: taste, smell and the sensations of touch, warmth and sting carried by the *trigeminal* nerve. Vapours from the mouth reach the olfactory epithelium from behind, through the throat, which explains the experiment with the sweet.

It also explains a common mismatch. People who report that they have lost their taste have usually lost smell. In specialised clinics only about $5\,\%$ of patients turn out to have a disorder of taste itself. A cold can cause the loss, by blocking the way to the olfactory epithelium.

## Cells that are replaced

Both senses expose their cells to the outside world, and both renew them. In adult mice taste cells are replaced in roughly 8 to 22 days, depending on the papilla. Olfactory neurons are replaced throughout life from *basal cells*, which is rare for neurons, and each new axon has to find the right glomerulus. Recovery after damage is therefore possible, but it is not assured: severe injury, chronic inflammation and age all limit it.

## Common mistakes and limits

- **"The tongue has a map, sweet at the tip and bitter at the back."** Papillae in all taste areas respond to several tastes. There are regional differences in sensitivity, but no exclusive zones.
- **"Hot peppers have a taste."** The burning comes from trigeminal endings that respond to heat and pain.
- **"Everyone lives in the same chemical world."** Variants of the bitter receptor gene *TAS2R38* make the substance phenylthiocarbamide intensely bitter to some people and tasteless to others.
- Most of the wiring described here was worked out in mice. Humans have fewer working receptors, and the bulb is organised less strictly.
- The cells and the transmission for salty taste, especially in humans, are still being investigated.

## Place in the wiki

[Sensory transduction](sensory-transduction.md) gives the general scheme and the idea of the labelled line, which taste follows more closely than smell. [Ion channels](../../biophysics/biophysics/ion-channels.md) covers the channels at the end of each cascade, and *Cochlea and auditory transduction* a sense in which force opens the channel directly.
