---
id: neuroscience/neurons-and-synapses/neuron-structure
title: "Neuron structure"
summary: "The parts of a nerve cell (dendrites, cell body, axon and terminals) and the main neuron types classified by shape and function."
prerequisites: [anatomy/tissues/tissue-types]
tags: [neuroscience, neuron, axon, dendrite, axonal-transport, neuron-classification]
aliases: [struttura del neurone, neurone, cellula nervosa]
references:
  - title: "Neuron"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Neuron"
    license: "CC-BY-SA-4.0"
    note: "Sizes of soma, dendrites and axons, Nissl bodies, hillock, shape and function classes, Golgi types, neuron and synapse numbers, Cajal 1888 and Waldeyer 1891."
  - title: "Axon-Targeting Motifs: Mechanisms and Applications of Enhancing Axonal Localisation of Transmembrane Proteins"
    author: "L. J. Steele-Nicholson, M. R. Andrews"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8946247/"
    license: "CC-BY-4.0"
    note: "Somatodendritic and axonal compartments, axon initial segment (ankyrin-G, channels), microtubule orientation, cargo filter at the start of the axon."
  - title: "Disruption of axonal transport in neurodegeneration"
    author: "S. H. Berth, T. E. Lloyd"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10232001/"
    license: "CC-BY-4.0"
    note: "Axons up to 1 m, synthesis mostly in the cell body, kinesin anterograde and dynein retrograde, link with neurodegenerative disease."
  - title: "The Role of Axonal Transport in Glaucoma"
    author: "M. S. Dias, X. Luo, V. T. Ribas, H. Petrs-Silva, J. C. Koch"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8999615/"
    license: "CC-BY-4.0"
    note: "Fast (above 0.5 µm/s) and slow (below 0.1 µm/s) axonal transport and their cargoes."
  - title: "Neuronal Polarity: Positive and Negative Feedback Signals"
    author: "T. Takano, Y. Funahashi, K. Kaibuchi"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6491837/"
    license: "CC-BY-4.0"
    note: "One axon and several dendrites arising from similar early processes; receptors on dendritic spines; transmitter release from the axon."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A **neuron** is a cell built to receive signals at one place and deliver a signal somewhere else, sometimes a metre away. Its shape follows from that task. The picture to keep in mind is a tree with a very long trunk: many fine branches collect messages, a compact centre keeps the cell alive and combines what arrives, and one long cable carries the result to a set of endings that pass it on. Among the [four basic tissue types](../../anatomy/tissues/tissue-types.md), nervous tissue is the one made of these cells together with their supporting glia. This page describes the parts of a neuron, explains why a cell of this shape needs an internal transport system, and sorts neurons by shape and by function.

## The parts of a neuron

- The **cell body** (soma) contains the nucleus and most of the machinery that makes proteins. It is usually about $10$ to $25\unit{\mu m}$ across, with extremes from $4$ to $100\unit{\mu m}$. Under the light microscope it shows clumps called **Nissl bodies**, which are rough endoplasmic reticulum and ribosomes, a sign of heavy protein synthesis.
- The **dendrites** are branching processes, typically reaching a few hundred micrometres from the cell body. They receive most of the input. Many carry **dendritic spines**, tiny protrusions bearing receptors for the transmitters released by other neurons.
- The **axon** is a single process, usually much longer than the dendrites and of nearly constant thickness: about $1\unit{\mu m}$ in much of the central nervous system, more in some peripheral nerves. It may give off side branches, and many axons are wrapped in **myelin**, an insulating sheath made by glia and interrupted at the **nodes of Ranvier**.
- The **axon hillock** is the cone where the axon leaves the cell body. Next to it lies the **axon initial segment**, a short stretch whose membrane is packed with voltage-gated ion channels anchored by the protein ankyrin-G. In many neurons this is where the electrical impulse begins.
- The **axon terminals** are swellings at the ends of the axon's branches. At a **synapse**, a terminal lies close to the next cell and releases chemical transmitter on to it.

![Top: a multipolar neuron with branched dendrites carrying spines on the left, a cell body with its nucleus, an axon hillock and initial segment, an axon wrapped in myelin segments separated by nodes of Ranvier, and three axon terminals on the right; an arrow shows signals travelling along the axon away from the cell body. Bottom: four shapes compared. Pseudounipolar, one process that splits in two; bipolar, one axon and one dendrite; multipolar, one axon and many dendrites; anaxonic, several similar processes and no distinct axon.](../../../figures/neuroscience/neurons-and-synapses/neuron-parts-and-shapes.svg)

The figure is not to scale. If the cell body were drawn with this size, a metre-long axon would run for hundreds of metres.

## Two compartments, one direction

A mature neuron is divided into two regions with different proteins in their membranes. The **somatodendritic compartment**, dendrites plus cell body, holds the receptors that respond to transmitter. The **axonal compartment** starts and conducts impulses and releases transmitter. The region where the axon begins acts as a filter between them, turning back many of the vesicles that belong on the dendritic side.

This **polarity** gives signals their usual direction:

1. transmitter from other cells opens channels in the dendrites and cell body, producing small local voltage changes;
2. these spread passively and add together;
3. if the sum at the initial segment is large enough, an impulse starts there;
4. the impulse travels along the axon to every terminal;
5. each terminal converts it back into a chemical signal.

Polarity is not present at first. A young neuron puts out several similar processes; one of them grows faster, becomes the axon, and signals from it keep the others from doing the same, so that they become dendrites.

The details of steps 1 to 5 belong to *Action potential*, *Synaptic transmission* and *Synaptic integration*.

## Why a neuron needs internal transport

Most proteins are made in the cell body, but they are needed at terminals that may be very far away. The axon contains **microtubules**, protein tracks mostly laid with their fast-growing "plus" ends pointing away from the cell body. Motor proteins, powered by ATP, walk along them with their cargo:

- **kinesins** carry it outwards (*anterograde* transport): synaptic vesicle components, mitochondria, newly made proteins;
- cytoplasmic **dynein** carries it back (*retrograde* transport): worn material for recycling and chemical signals from the target.

Vesicles and organelles move in the **fast** component, above about $0.5\unit{\mu m/s}$; much of the soluble and structural protein moves in the **slow** component, below about $0.1\unit{\mu m/s}$ on average. Other structural filaments, the **neurofilaments**, support the cell's shape. Failure of axonal transport is an early feature of several neurodegenerative diseases, and the neurons with the longest axons are especially exposed to it.

## Worked example: how extreme is the shape?

Take a cell body modelled as a sphere of diameter $20\unit{\mu m}$ and an axon modelled as a cylinder of diameter $1\unit{\mu m}$ and length $1\unit{m} = 10^6\unit{\mu m}$. These are round illustrative values; a real axon this long is often thicker.

**Volume.** The cell body has $\tfrac{4}{3}\pi (10)^3 \approx 4.2\times10^{3}\unit{\mu m^3}$; the axon has $\pi (0.5)^2 \times 10^6 \approx 7.9\times10^{5}\unit{\mu m^3}$, about $190$ times more.

**Membrane.** The cell body has $4\pi(10)^2 \approx 1.26\times10^{3}\unit{\mu m^2}$; the axon has $\pi \times 1 \times 10^6 \approx 3.14\times10^{6}\unit{\mu m^2}$, exactly $2500$ times more.

So the "cell" one sees around the nucleus is a small part of this cell: more than $99\,\%$ of its volume, and even more of its membrane, is axon.

**Delivery time.** At $0.5\unit{\mu m/s}$, a vesicle needs $10^6 / 0.5 = 2\times10^{6}\unit{s} \approx 23$ days to travel one metre without pausing. At $0.1\unit{\mu m/s}$ it needs about $116$ days.

**Check: could diffusion do the job?** The typical time to diffuse a distance $L$ in one dimension is $t = L^2/2D$. With $D = 10\unit{\mu m^2/s}$, assumed here as an order of magnitude for a protein in cytoplasm, $t = 10^{12}/20 = 5\times10^{10}\unit{s}$, about $1600$ years. Over $L = 10\unit{\mu m}$, the size of an ordinary cell, the same formula gives $5\unit{s}$. Because the time grows as $L^2$, diffusion serves small cells well and long axons not at all.

## Neurons sorted by shape

- **Multipolar**: one axon and two or more dendrites. This is the common pattern in the central nervous system. *Motor neurons* of the spinal cord, *pyramidal cells* of the cerebral cortex, with a triangular cell body, and *Purkinje cells* of the cerebellum, whose tree can have over a thousand branches, are examples.
- **Bipolar**: one axon and one dendrite, found in special senses such as the retina and the olfactory epithelium.
- **Pseudounipolar**: a single short process leaves the cell body and divides into two long branches, one towards the skin, muscle or organ and one towards the central nervous system. Sensory neurons of the dorsal root ganglia have this shape. They are also an exception to the scheme above: their impulses normally start at the far end of the peripheral branch, not next to the cell body. Whether they have an initial segment at all was long doubted; a 2022 study in *Brain* found one on the stem axon of myelinated cells of this type.
- **Anaxonic**: several processes, none recognisable as an axon.

By length of axon, Camillo Golgi separated **type I** neurons, whose long axons connect distant regions (pyramidal and Purkinje cells), from **type II**, whose short axons stay local (granule cells).

## Neurons sorted by function

- **Sensory (afferent)** neurons carry information towards the central nervous system.
- **Motor (efferent)** neurons carry commands from it to muscles and glands.
- **Interneurons** connect neurons with one another within the central nervous system.

Shape and function are independent labels, so a complete description uses both: a dorsal root ganglion cell is a pseudounipolar sensory neuron, and a spinal motor neuron is a multipolar efferent neuron of Golgi type I.

**Check on the numbers.** The human brain has about $8.6\times10^{10}$ neurons, and each is estimated to have on average $7000$ synaptic connections. The product, $6\times10^{14}$, lies just above the usual range of estimates for adults, $10^{14}$ to $5\times10^{14}$ synapses. These are rough estimates, and agreement to within a small factor is all one can ask.

## Common mistakes and limits

- **"Nerve" and "neuron" are not synonyms.** A nerve is a bundle of many axons with connective tissue around it, outside the brain and spinal cord; most of the cell bodies lie elsewhere.
- **"Dendrites are short and axons are long."** Usually, but the definition rests on function and molecular make-up. Some axons are shorter than a millimetre.
- **"The neuron makes its own myelin."** Myelin belongs to glial cells wrapped around the axon.
- **"Neurons fuse into a network."** Santiago Ramón y Cajal argued in 1888, from the bird cerebellum, that each nerve cell is a separate unit. This is the *neuron doctrine*; Heinrich Wilhelm Waldeyer introduced the word "neuron" in 1891.
- **Limits of the textbook drawing.** The one-way scheme is a summary of the commonest case. Neurons without a distinct axon do not fit it, and many neurons differ in ways that neither shape nor function alone captures.

## Connections

This page builds on [the four basic tissue types](../../anatomy/tissues/tissue-types.md). *Glial cells* describes the cells that make myelin and support neurons. *Action potential* and *Axonal conduction and myelination* explain how the axon carries an impulse, *Synaptic transmission* what happens at the terminal, and *Synaptic integration* how the dendritic tree combines its inputs. At a larger scale, *Divisions of the nervous system* uses the afferent and efferent classes to organise the whole system.
