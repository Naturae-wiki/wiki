---
id: neuroscience/sensory-systems/cochlea-and-auditory-transduction
title: "Cochlea and auditory transduction"
summary: "How the cochlea separates sound by frequency and how hair cells turn vibration into nerve signals sent to the auditory pathway."
prerequisites: [neuroscience/sensory-systems/sensory-transduction]
tags: [neuroscience, hearing, cochlea, basilar-membrane, tonotopy, hair-cells, endocochlear-potential, auditory-pathway]
aliases: [coclea e trasduzione uditiva, trasduzione uditiva, organo del Corti]
references:
  - title: "Three-dimensional tonotopic mapping of the human cochlea based on synchrotron radiation phase-contrast imaging"
    author: "H. Li, L. Helpard, J. Ekeroot, S. A. Rohani, N. Zhu, H. Rask-Andersen, H. M. Ladak, S. Agrawal"
    url: "https://doi.org/10.1038/s41598-021-83225-w"
    license: "CC-BY-4.0"
    note: "Length of the human basilar membrane in ten cochleae, exponential frequency map, length of the octave bands, use for cochlear implants."
  - title: "Mechanically Gated Ion Channels in Mammalian Hair Cells"
    author: "X. Qiu, U. Müller"
    url: "https://doi.org/10.3389/fncel.2018.00100"
    license: "CC-BY-4.0"
    note: "Hair bundle, tip links, speed of the channels, composition of endolymph, roles of inner and outer hair cells, prestin."
  - title: "Molecular Assembly and Structural Plasticity of Sensory Ribbon Synapses—A Presynaptic Perspective"
    author: "R. A. Voorn, C. Vogl"
    url: "https://doi.org/10.3390/ijms21228758"
    license: "CC-BY-4.0"
    note: "Rows of hair cells, ribbon synapses, share of type I and type II neurons, lack of hair cell regeneration in mammals."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Press the pedal of a piano and sing a note into it: the strings tuned to your note begin to sound and the others stay almost still. The piano has sorted your voice by frequency, and the *place* of the moving strings tells you which note it was. The **cochlea**, the coiled tube of the inner ear, sorts sound in a similar way. In place of separate strings it has one continuous ribbon whose mechanical properties change along its length. Cells standing on the ribbon turn its movement into nerve signals, and one group of them does something that no piano string does: it pushes back.

## From air to the ribbon

Sound moves the eardrum. Three small bones in the middle ear pass the movement on to the fluid of the cochlea. This step is needed because fluid is much harder to move than air: a sound wave in air that meets fluid directly is mostly reflected.

Inside, the coiled tube is divided lengthwise by the **basilar membrane**. In ten human cochleae measured with X-rays it was $34.6\unit{mm}$ long on average, ranging from $31.5$ to $36.9\unit{mm}$. At the **base**, near the middle ear, it is narrow and stiff. Towards the **apex**, at the far end of the coil, it becomes wider and more flexible.

A tone sends a **travelling wave** along the membrane, from base to apex. The wave grows, reaches a peak at one place and then quickly dies. High frequencies peak near the stiff base, low ones near the apex. This ordered map of frequency onto place is called **tonotopy**.

![Left, the basilar membrane uncoiled, base on the left. Travelling waves of three tones peak at places computed from the frequency map: 8 kilohertz at 7 millimetres from the base, 1 kilohertz at 21, 125 hertz at 31. Right, an inner hair cell. Its hairs stand in endolymph, at about plus 90 millivolts and rich in potassium; its body, at about minus 60, lies in perilymph at zero. Potassium enters through the hairs and leaves through the side; ribbon synapses at the bottom contact auditory nerve fibres](../../../figures/neuroscience/sensory-systems/cochlea-and-auditory-transduction.svg)

## The map in numbers

A formula in common use for the human ear is

$$
F = A\,(10^{ax} - K), \qquad A = 165.4\unit{Hz},\; a = 2.1,\; K = 0.88,
$$

where $F$ is the frequency that peaks at a place and $x$ is the distance of that place from the apex, as a fraction of the total length. Solving for the place gives $x = \dfrac{1}{a}\log_{10}\!\left(\dfrac{F}{A} + K\right)$.

### Worked example

Where does a $1000\unit{Hz}$ tone peak? $F/A + K = 6.046 + 0.88 = 6.926$, whose logarithm is $0.8405$, so $x = 0.400$. On a membrane of $34.6\unit{mm}$ this is $13.8\unit{mm}$ from the apex, or $20.8\unit{mm}$ from the base.

For $2000\unit{Hz}$ the same steps give $x = 0.530$. The octave from $1$ to $2\unit{kHz}$ therefore covers $0.130 \times 34.6 \approx 4.5\unit{mm}$. One semitone, a frequency ratio of $2^{1/12}$, covers about $0.36\unit{mm}$ just above $1\unit{kHz}$.

**Checks.** At $x = 1$ the formula gives $20\,700\unit{Hz}$ and at $x = 0$ it gives $20\unit{Hz}$, close to the usual limits of human hearing. When $F$ is much larger than $AK \approx 146\unit{Hz}$, $K$ can be neglected and every octave takes the same length, $\log_{10}2/a = 0.143$ of the membrane or $5.0\unit{mm}$. Equal *ratios* of frequency then occupy equal *lengths*, as on a piano keyboard. Near the apex the octaves are squeezed together.

The map has a practical use. A **cochlear implant** stimulates the nerve through a row of electrodes, and each electrode should carry the frequencies that belong to its place.

## Two kinds of hair cell

On the basilar membrane sits the **organ of Corti**, with one row of **inner hair cells** and three rows of **outer hair cells**. Each cell carries a bundle of stiff hairs, the *stereocilia*, arranged like a staircase. Fine **tip links** join the top of each hair to the side of its taller neighbour.

When the membrane moves up and down, the bundles are pushed to and fro:

1. **Deflection towards the tallest hairs** stretches the tip links, and channels near the lower ends of the links open. No enzyme is involved, so this is very fast: microseconds in the cells where it could be measured, and in mammals too fast to be timed accurately.
2. **$\text{K}^+$ enters** (with some $\text{Ca}^{2+}$) and depolarises the cell.
3. **$\text{Ca}^{2+}$ channels open** at the base of the cell, and glutamate is released onto nerve endings. Structures called *ribbons* hold vesicles ready, so that release can be fast and can continue.
4. **Deflection the other way** slackens the links, the channels close and release falls.

The hair cell itself fires no action potential in the mature ear. It gives a graded [receptor potential](sensory-transduction.md); the impulses begin in the nerve fibre.

The two types have different jobs. **Inner hair cells** report to the brain: about $95\,\%$ of the neurons of the auditory nerve contact them, and each inner hair cell is served by several, roughly $5$ to $30$. **Outer hair cells** amplify. When they depolarise they shorten, by means of the membrane protein **prestin**, and this movement feeds energy into the wave at its peak. For faint sounds the gain is about $40$ to $60\unit{dB}$, which is a factor of $100$ to $1000$ in amplitude. Mice without prestin lose about $50\unit{dB}$ of sensitivity.

A living ear can even emit sound. These **otoacoustic emissions**, picked up by a microphone in the ear canal, are used to test hearing in newborn babies, who cannot say what they hear.

## A battery for the hair cells

Why does $\text{K}^+$ *enter*, when in most cells it leaves? The hairs do not stand in ordinary extracellular fluid. They stand in **endolymph**, with about $150\unit{mM}$ of $\text{K}^+$ and almost no $\text{Na}^+$. The rest of the cell lies in **perilymph**, which resembles ordinary extracellular fluid. A tissue in the outer wall, the **stria vascularis**, secretes the endolymph and holds it at about $+80$ to $+100\unit{mV}$ relative to perilymph, the **endocochlear potential**.

Take $+90\unit{mV}$ outside the hairs and $-60\unit{mV}$ inside the cell. The concentrations of $\text{K}^+$ on the two sides are nearly equal, so the driving force is simply the voltage difference:

$$
90 - (-60) = 150\unit{mV}.
$$

Without the endocochlear potential it would be $60\unit{mV}$, so the battery raises the current through each open channel about $2.5$ times.

**Check: how does the $\text{K}^+$ get out?** At the side of the cell the equilibrium potential for $\text{K}^+$, with $4\unit{mM}$ outside and an assumed $150\unit{mM}$ inside, is $61.5\log_{10}(4/150) \approx -97\unit{mV}$ at body temperature. The cell, at $-60\unit{mV}$, is above it, so $\text{K}^+$ leaves by itself. The ion runs downhill at both ends. The energy is spent by the stria vascularis, away from the vibrating cells.

## Two codes, and the route to the cortex

The nerve carries frequency in two ways. The **place code** says which fibre fires. The **time code** uses the moment of firing: at low frequencies the voltage of the inner hair cell follows each cycle, and impulses keep to a fixed part of the cycle (**phase locking**). Towards higher frequencies the membrane of the cell becomes too slow to follow: the ripple in its voltage is already much reduced at about $2\unit{kHz}$. Well above that, the voltage simply stays raised while the tone lasts, and place must do the work.

The fibres end in the **cochlear nucleus** of the brainstem. From there signals pass through the **inferior colliculus** in the midbrain and the **medial geniculate body** of the thalamus to the **auditory cortex** in the temporal lobe.

Before they reach the midbrain, some signals from the two ears are compared in the **superior olive**. Low sounds are located mainly by *time* differences and high ones mainly by differences in *level*, because the head shadows short waves. The time differences are tiny: for ears $0.2\unit{m}$ apart and sound at $340\unit{m/s}$, at most about $0.6\unit{ms}$. This is one reason why the timing of hair cell synapses matters. It also explains why damage on one side of the brain above this level seldom makes one ear deaf: both ears are represented on both sides.

## Common mistakes and limits

- **"Hair cells are neurons with axons."** They have none. They pass their signal on to neurons.
- **"Outer hair cells send most of the sound information."** They are more numerous, but their main role is mechanical.
- **"Lost hair cells grow back."** In mammals they are not replaced. Loud sound can raise the threshold for a time or permanently, and in ageing the high frequencies usually go first.
- **"A normal hearing threshold means an undamaged ear."** In animals, nerve endings can be lost while the threshold stays normal. How much this *hidden hearing loss* matters in people is still studied.
- **"The cochlea is a set of independent resonators."** The piano is only a first picture. The places are coupled by fluid, the wave travels, and the amplifier makes the response depend on level.
- The map is an average. Cochleae differ in length, and the peak for loud sounds is broader than for faint ones.

## Place in the wiki

[Sensory transduction](sensory-transduction.md) gives the general scheme, and [Ion channels](../../biophysics/biophysics/ion-channels.md) the background on gating and driving force. For the physics of a system that responds best at one frequency see [Resonance](../../mechanics/oscillations/resonance.md). The neighbouring senses are in *Somatosensation*, whose endings are also opened by force, and *Taste and smell*.
