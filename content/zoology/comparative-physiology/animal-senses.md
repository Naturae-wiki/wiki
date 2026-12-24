---
id: zoology/comparative-physiology/animal-senses
title: "Animal senses beyond our own"
summary: "Echolocation, electric and magnetic senses, ultraviolet and polarised vision, and what each is used for."
prerequisites: [neuroscience/sensory-systems/sensory-transduction]
tags: [zoology, animal-senses, echolocation, electroreception, magnetoreception, polarised-light]
aliases: [sensi degli animali, ecolocalizzazione, elettrorecezione e magnetorecezione]
references:
  - title: "Biology 2e, Fishes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66589/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ampullae of Lorenzini and detection of prey by sharks. Its statement that only aquatic or amphibious animals have the sense is corrected here from the review on bees."
  - title: "Biology 2e, Vision"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66408/index.cnxml"
    license: "CC-BY-4.0"
    note: "Human visible range, near-ultraviolet vision of bees and nectar guides."
  - title: "Biology 2e, Reptiles"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66591/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ultraviolet vision of some snakes and rodent trails; infrared-sensitive pits of pit vipers."
  - title: "Animal echolocation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Animal_echolocation"
    license: "CC-BY-SA-4.0"
    note: "Call frequencies, durations and repetition rates, terminal buzz, Doppler compensation, moth ears, toothed whales, oilbirds, swiftlets and shrews."
  - title: "Magnetoreception in birds"
    author: "Roswitha Wiltschko, Wolfgang Wiltschko"
    url: "https://doi.org/10.1098/rsif.2019.0295"
    license: "CC-BY-4.0"
    note: "Inclination compass, need for short-wavelength light, radical pairs and cryptochrome, magnetite hypothesis, size of single-domain grains, open questions, turtles."
  - title: "The bee, the flower, and the electric field: electric ecology and aerial electroreception"
    author: "Dominic Clarke, Erica Morley, Daniel Robert"
    url: "https://doi.org/10.1007/s00359-017-1176-6"
    license: "CC-BY-4.0"
    note: "Electric sense in fish, amphibians and platypus; detection of floral fields by hairs of bumble bees; distances up to 10 cm."
  - title: "Insect Responses to Linearly Polarized Reflections: Orphan Behaviors Without Neural Circuits"
    author: "Tanja Heinloth, Juliane Uhlhorn, Mathias F. Wernet"
    url: "https://doi.org/10.3389/fncel.2018.00050"
    license: "CC-BY-4.0"
    note: "Skylight pattern, dorsal rim area, aligned microvilli and orthogonal receptor pairs, polarised reflections from water, Brewster angle, backswimmers."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Stand in a garden at dusk. A bat hears echoes that you cannot hear, a bee has been steering by a pattern in the sky that you cannot see, and a migrating bird may be reading the direction of the Earth's magnetic field. The physical world is the same for all; the part of it that reaches the nervous system is not.

A sense needs three things: a form of energy that carries useful information, a receptor cell that turns it into a change of voltage ([sensory transduction](../../neuroscience/sensory-systems/sensory-transduction.md)), and neurons that compare the signals of many receptors. For each sense below, ask what the signal is, what detects it, and what it is used for.

## Echolocation: timing one's own voice

In **echolocation** an animal emits a sound and analyses the echoes. Most bats and the toothed whales do this with great precision; oilbirds, some swiftlets and some shrews have simpler forms. The receptors are hair cells of the inner ear, as in other mammals and birds; the unusual parts are the control of the voice and the processing in the brain.

**Distance** comes from delay. Sound travels to the target and back at speed $c$, so a target at distance $R$ returns an echo after

$$
t = \frac{2R}{c}, \qquad\text{hence}\qquad R = \frac{ct}{2}.
$$

**Direction** comes from differences of intensity and arrival time between the two ears. **Relative speed** comes from the [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md): a bat flying at $5\unit{m/s}$ towards a wall and calling at $80\unit{kHz}$ hears, with $c = 343\unit{m/s}$, an echo at $80 \times (343+5)/(343-5) = 82.4\unit{kHz}$. Horseshoe bats lower their call by about the amount needed to keep the echo at the frequency their ear resolves best.

**Why ultrasound?** An object much smaller than the wavelength $\lambda = c/f$ scatters little sound. At $40\unit{kHz}$ in air $\lambda = 8.6\unit{mm}$, about the size of a small moth; at $1\unit{kHz}$ it would be $34\unit{cm}$. The price is range, because air absorbs high frequencies more strongly. In water sound is more than four times faster, about $1500\unit{m/s}$, so a dolphin needs about $175\unit{kHz}$ for the same wavelength.

### Worked example: the hunt of a bat

Many bats avoid calling while an echo arrives. Two limits follow for a call of duration $d$ repeated with period $T$. The call must end before the echo starts, so $2R/c > d$. The echo must return before the next call, so $2R/c < T$. Together,

$$
\frac{cd}{2} < R < \frac{cT}{2}.
$$

Suppose a searching bat makes 12 calls per second, each lasting $8\unit{ms}$. Then $cd/2 = 343 \times 0.008/2 = 1.37\unit{m}$ and $cT/2 = 343/(12\times 2) = 14.3\unit{m}$. A moth at $0.5\unit{m}$ lies outside this window: its echo returns after $2.9\unit{ms}$, during the call. With 160 calls of $1\unit{ms}$ per second the window becomes $0.17$ to $1.07\unit{m}$, and the moth is inside. The faster rate also refreshes the picture: at $5\unit{m/s}$ the bat moves $42\unit{cm}$ between two search calls, but $3\unit{cm}$ between two of the final ones.

**Check with observation.** Hunting bats do shorten their calls and raise the rate as they close in, from roughly 10 to 20 calls per second to as many as 200 in the *terminal buzz*. Horseshoe bats break the rule of no overlap: they use long calls of nearly constant frequency and separate call from echo by frequency instead of time.

![Left: horizontal bars on a logarithmic distance axis show the window in which an echo returns after the end of one call and before the next, computed for three phases of a hunt; it moves from 1.37 to 14.3 metres in the search to 0.17 to 1.1 metres in the final buzz. Right: computed amplitude of three signals relative to 0.1 metre, on logarithmic axes. The echo in air falls to one thousandth at about 2.3 metres, the field of an electric dipole at 1 metre, the disturbance of a fish's own electric field at about 0.3 metre](../../../figures/zoology/comparative-physiology/echolocation-and-electric-range.svg)

## Electric senses

Nerves, muscles and ion-pumping membranes make small currents flow through the water around an animal. Sharks and rays detect them with the **ampullae of Lorenzini**: jelly-filled canals that open at the skin and end on receptor cells sensitive to voltage. Some other fishes, some amphibians and the platypus (*Ornithorhynchus anatinus*) have electric receptors too, which arose more than once in evolution. Two uses must be separated.

- **Passive electroreception** picks up fields made by others. A shark can find a fish hidden in sand.
- **Active electrolocation** resembles echolocation. Weakly electric fishes of Africa and South America produce a field with a special organ and sense how nearby objects distort it. Many also communicate with these discharges.

Why is the range short? An animal acts roughly as a pair of opposite poles, a dipole, whose field falls as $1/r^3$. In the active case the fish's field at the object falls as $1/r^3$; the object responds as a small dipole of its own, and the field of that dipole falls as $1/r^3$ again on the way back. The product is $1/r^6$: at twice the distance the signal is $2^6 = 64$ times weaker, against $2^2 = 4$ times for the pressure of an echo from a small target, before absorption. These laws hold at distances larger than the bodies involved. The electric sense therefore serves close work, in dark or muddy water where eyes fail.

Air conducts badly, and the canals of a shark would not work there. Yet bumble bees (*Bombus terrestris*) distinguish charged from uncharged artificial flowers: the field pushes on charged hairs, and mechanoreceptors at their base respond. The effect has been shown over distances up to about $10\unit{cm}$.

## A magnetic sense

The [Earth's field](../../geophysics/solid-earth/geomagnetism.md), about $50\unit{\mu T}$ at middle latitudes, offers a direction (a compass) and values that change with place (part of a map). Behaviour shows that birds, sea turtles and others use it. The receptors are not yet identified with certainty. Two mechanisms are the main candidates.

**Grains of magnetite.** To turn against random thermal motion, a magnetic grain needs an energy $mB$ that is not small compared with $k_\text{B}T$. The magnetisation of magnetite is about $4.8\times10^5\unit{A/m}$. A cube of side $50\unit{nm}$ then has $m = 6.0\times10^{-17}\unit{A\,m^2}$, and at $313\unit{K}$

$$
\frac{mB}{k_\text{B}T} = \frac{6.0\times10^{-17}\times 5\times10^{-5}}{4.3\times10^{-21}} \approx 0.7 .
$$

For a side of $100\unit{nm}$ the volume and the ratio are 8 times larger, $5.6$. One such grain, or a chain of smaller ones, is a usable compass needle that could pull on a channel.

**Radical pairs.** Light absorbed by the protein cryptochrome, present in the retina of birds, creates two molecules with one unpaired electron each. The field influences how their spins evolve, and so the chemical products. For a single electron spin the same ratio is only $10^{-7}$, so the field cannot align it at equilibrium. The proposed effect works because the pair starts far from equilibrium and reacts before it reaches it. This idea fits two findings in birds: the compass needs light of short wavelength, and it reads the *inclination* of the field lines, not which end is north.

A single sense need not serve every animal: the compass of sea turtles works in darkness, and that of the mammals studied responds to polarity.

## Seeing more in light

**Ultraviolet.** Human vision covers about $380$ to $740\unit{nm}$; our lens absorbs most of the ultraviolet before it reaches the retina. Bees have receptors for ultraviolet, blue and green, and see little or nothing of deep red. Many flowers carry patterns visible in the ultraviolet, *nectar guides*, that lead to the nectar. Many birds have a cone type sensitive to violet or ultraviolet, and some snakes follow ultraviolet marks in the trails of rodents.

**Polarisation.** Light scattered by the air is partly polarised, in a pattern arranged around the Sun. A patch of blue sky is thus enough to work out where a hidden Sun stands. In insect photoreceptors the pigment sits in tiny tubes, the *microvilli*, and absorbs best when the light vibrates along them. At the upper edge of many insect eyes, cells with straight microvilli come in pairs at right angles. For light of intensity $I$, degree of polarisation $p$ and angle $\varphi$ from the first direction, two ideal cells receive

$$
S_1 = \tfrac{I}{2}(1 + p\cos 2\varphi), \qquad S_2 = \tfrac{I}{2}(1 - p\cos 2\varphi).
$$

Adding gives $I$, subtracting gives $Ip\cos 2\varphi$, so

$$
\frac{S_1 - S_2}{S_1 + S_2} = p\cos 2\varphi .
$$

Brightness has cancelled. With $p = 0.6$ and $\varphi = 20^\circ$ the result is $0.46$, for a bright or a dim sky. For $p = 0$ it is zero, as it must be. It is also $0.46$ at $-20^\circ$, so one pair is ambiguous, and insects compare many pairs with different orientations.

Bees and desert ants use this compass on foraging trips. Water also polarises light by reflection, horizontally and most strongly at an angle of incidence of $\arctan 1.33 = 53^\circ$; flying backswimmers (*Notonecta*) find ponds this way.

## Common mistakes and limits

- **"Bats are blind."** Bats have working eyes, and many fruit bats rely mainly on them.
- **"Animals with an extra sense have better senses."** Receptors and brain tissue cost energy. A sense persists where its information is worth the cost, and can be lost where it is not.
- **"The electric sense exists only in water."** It is far more common there, but bees show another mechanism in air.
- A behavioural response shows that an animal detects a stimulus, not what it experiences or which cell responds.
- The list is not complete: pit vipers detect infrared radiation with pits on the face, and fishes sense water movements with the lateral line.

## Connections

[Sensory transduction](../../neuroscience/sensory-systems/sensory-transduction.md) gives the general scheme; [cochlea and auditory transduction](../../neuroscience/sensory-systems/cochlea-and-auditory-transduction.md) and [retina and phototransduction](../../neuroscience/sensory-systems/retina-and-phototransduction.md) treat the mammalian receptors that bats and dolphins put to special use. The page on *animal migration* combines the magnetic, solar and stellar compasses on a journey; *animal communication* shows how signals meet the senses of receivers and of eavesdroppers. Many moths hear a hunting bat and dive.
