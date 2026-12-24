---
id: anatomy/tissues/nervous-tissue
title: "Nervous tissue"
summary: "The structure of neurons, with dendrites, cell body and axon, and of the glial cells that support and insulate them."
prerequisites: [anatomy/tissues/tissue-types]
tags: [anatomy, histology, nervous-tissue, neuron, glia, myelin, peripheral-nerve]
aliases: [tessuto nervoso, neuroni e cellule gliali, neuroni e nevroglia]
references:
  - title: "Nervous tissue"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nervous_tissue"
    license: "CC-BY-SA-4.0"
    note: "Neuron parts, structural and functional classes, glia of CNS and PNS, composition of grey and white matter, ganglia and nerves, endoneurium, perineurium, epineurium."
  - title: "Myelin Dynamics at the Axon–Oligodendrocyte Interface: Adaptive Conduction Homeostasis in Demyelination, Remyelination and White Matter Repair"
    author: "Matei Șerban, Corneliu Toader, Răzvan-Adrian Covache-Busuioc"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC13607710/"
    license: "CC-BY-4.0"
    note: "Int J Mol Sci 2026. Axon diameters 0.1 to over 10 micrometres; myelin lowers effective membrane capacitance and current loss; nodes and saltatory conduction."
  - title: "Signaling Pathways Controlling Axonal Wrapping in Drosophila"
    author: "Marie Baldenius, Steffen Kautzmann, Suchet Nanda, Christian Klämbt"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10647682/"
    license: "CC-BY-4.0"
    note: "Cells 2023, introduction and section 10. In vertebrates one Schwann cell myelinates one segment of one axon; small axons share a non-myelinating Schwann cell (Remak fibre)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A signal from the toe reaches the spinal cord along a single cell. No other tissue has cells of such a shape, and the shape is the point: nervous tissue is built to receive signals in one place, carry them quickly and without mixing, and hand them on in another place. **Nervous tissue** consists of **neurons**, which do the signalling, and **glial cells** (neuroglia), which insulate, feed, clean and protect them. It forms the brain, the spinal cord and the nerves.

The picture to keep in mind is a wired network with its maintenance crew. The neuron is a wire with an input end and an output end; the glia are the insulation, the power supply and the repair service. The matrix that fills [connective tissue](tissue-types.md) takes up far less room here: in the brain, cells and their processes fill about four fifths of the volume, and only about a fifth lies between them.

## The parts of a neuron

- The **cell body** (soma) contains the nucleus and most of the machinery for making proteins. It keeps the rest of the cell alive.
- **Dendrites** are branching processes, usually many and short, that receive signals from other cells and carry them towards the soma. Their branches enlarge the receiving surface.
- The **axon** is a single process, which may be very long and branches mainly near its end. It carries the **action potential**, a brief electrical pulse, away from the soma. It arises at a cone-shaped region, the **axon hillock**, near which the inputs are summed and the pulse usually starts.
- **Axon terminals** meet the next cell at a **synapse**. At a chemical synapse a narrow gap, the synaptic cleft, separates the two cells; the terminal releases a **neurotransmitter**, which crosses the gap and binds to receptors on the other side.

So the normal direction of flow is dendrite, soma, axon, synapse. The direction is set by where the receptors and the transmitter stores lie, not by the axon membrane itself, which can conduct either way.

## Shapes and roles

Neurons are classified by the number of processes that leave the soma.

- **Multipolar**: one axon and two or more dendrites. This is the main type in the central nervous system and includes the motor neurons.
- **Bipolar**: one axon and one dendrite, at opposite ends. It is found in some sense organs, such as the retina.
- **Pseudounipolar**: one short process that divides into two branches, one to the periphery and one to the spinal cord or brainstem. This is the usual sensory neuron of the body, with its soma in a ganglion beside the spinal cord.

A second classification goes by role. **Sensory** (afferent) neurons carry signals towards the central nervous system, **motor** (efferent) neurons carry them out to muscles and glands, and **interneurons** connect neurons with one another.

![Top, a multipolar neuron: dendrites and a cell body with nucleus on the left, an axon running right inside separate myelin segments with bare gaps, the nodes of Ranvier, and ending in terminals; an arrow shows the direction of the signal. An enlarged cross-section shows an axon with a Schwann cell wound around it in a spiral. Bottom, three shapes: multipolar with many processes, bipolar with one process at each end, and pseudounipolar with one process that splits into two branches](../../../figures/anatomy/tissues/neuron-and-myelin.svg)

## Glial cells

In the **central nervous system** (brain and spinal cord):

- **astrocytes**, star-shaped, regulate the fluid around neurons, support synapses and contact blood vessels;
- **oligodendrocytes** wrap axons in myelin; one cell can serve several segments;
- **microglia** are the resident immune cells, related to macrophages;
- **ependymal cells** line the ventricles and the central canal of the spinal cord.

In the **peripheral nervous system**:

- **Schwann cells** wrap axons; each myelinating Schwann cell serves one segment of one axon, while thin axons lie in groups in the folds of a Schwann cell that makes no myelin;
- **satellite glial cells** surround the cell bodies in ganglia.

Glia are not a vast majority, as was long repeated. A 2016 review of 150 years of cell counts concludes that the human brain contains fewer than 100 billion glial cells, about as many as its neurons (roughly 86 billion in one widely cited count), and not ten times as many.

## Grey matter, white matter, nerves

**Grey matter** contains the cell bodies, the dendrites, most of the synapses and glia; it is where signals are combined. **White matter** contains mostly myelinated axons, and its colour comes from the lipid of the myelin. It connects one area of grey matter with another. A bundle of axons is called a **tract** in the central nervous system and a **nerve** in the peripheral; a cluster of cell bodies outside the central nervous system is a **ganglion**.

A nerve is not nervous tissue alone. Three sleeves of connective tissue hold it together: the **endoneurium** around each fibre, the **perineurium** around each bundle (fascicle), which also limits what can diffuse in, and the **epineurium** around the whole nerve.

## Why myelin helps: a simple model

An axon membrane is a thin insulator between two conducting fluids, so it stores charge like a capacitor and also leaks. To move the pulse forward, current must first charge the next stretch of membrane; charge used for that, or lost by leakage, is not available further along.

Wrap the axon $n$ times. Each turn of a glial cell adds **two** membranes, one for each side of the flattened cell, so the path from inside to outside crosses

$$
N = 2n + 1
$$

membranes, counting the axon's own. Treat them as equal layers in series, each with capacitance $c$ and resistance $r$ for the area considered. Resistances in series add, $R = Nr$. For capacitors in series the voltages add at equal charge, so $1/C = N/c$ and $C = c/N$.

For $n = 50$ turns, $N = 101$: the wrapped stretch needs about a hundredth of the charge for the same voltage change, and leaks about a hundredth of the current. The pulse is therefore renewed only at the gaps between segments, the **nodes of Ranvier**, where sodium channels are concentrated. It seems to jump from node to node, which is called **saltatory conduction**.

**Checks.** With no myelin, $n = 0$ gives $N = 1$, the bare membrane. The model treats the layers as flat and equal, and the bare axon as large compared with the sheath; in a real thick sheath the outer turns have a larger area, so the gain is somewhat smaller than $N$. It also shows what happens in **demyelination**, as in multiple sclerosis: capacitance and leakage rise in the damaged stretch, and the pulse slows or fails although the axon may still be intact.

## Worked example: how much of a neuron is axon?

Take a motor neuron that reaches the foot, with an axon of length $L = 1\unit{m}$ and diameter $10\unit{\mu m}$, and a soma idealised as a sphere of diameter $50\unit{\mu m}$ (round illustrative figures).

- Axon volume: $\pi (5\times10^{-6}\unit{m})^2 \times 1\unit{m} \approx 7.9\times10^{-11}\unit{m^3}$.
- Soma volume: $\tfrac43\pi(25\times10^{-6}\unit{m})^3 \approx 6.5\times10^{-14}\unit{m^3}$.
- Ratio: about $1200$. More than $99.9\,\%$ of this volume lies in the axon.

If the soma were enlarged to a ball $10\unit{cm}$ across, a factor of $2000$, the axon would be $2\unit{cm}$ thick and $2\unit{km}$ long. Yet most of the cell's proteins are made in the soma and must be carried out along the axon. This is why the axon beyond a cut degenerates: it is separated from its supply.

## Common mistakes and limits

- **"A nerve is a neuron."** A nerve is an organ-like bundle of many axons, with glia, connective tissue and vessels. The cell bodies lie elsewhere.
- **"Nerve fibre, axon and nerve mean the same."** A nerve fibre is one axon with its glial sheath.
- **"Myelin belongs to the neuron."** It is the membrane of a glial cell.
- **"All axons are myelinated."** Many thin ones are not, and still conduct, more slowly.
- **"Dendrites are always short."** The peripheral branch of a pseudounipolar neuron carries signals towards the soma, yet is long, myelinated and built like an axon. The shape classes are idealisations.
- **"Glia are only glue."** They control the environment in which neurons work, and a whole group of brain tumours, the gliomas, is named after them.

## Place in the wiki

This page builds on [the four basic tissue types](tissue-types.md). *Divisions of the nervous system* arranges this tissue into organs. *Neuron structure* looks inside the cell, *Action potential* explains the pulse, and *Axonal conduction and myelination* replaces the capacitor model used here with a full one. *Blood-brain barrier* continues the story of astrocytes and vessels.
