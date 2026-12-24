---
id: neuroscience/neurological-disorders/multiple-sclerosis
title: "Multiple sclerosis"
summary: "An immune-mediated disease that strips myelin from central nervous system axons, slowing or blocking conduction."
prerequisites: [neuroscience/neurons-and-synapses/axonal-conduction-and-myelination]
tags: [neuroscience, multiple-sclerosis, demyelination, myelin, conduction-block, oligodendrocytes, autoimmunity]
aliases: [sclerosi multipla, sclerosi a placche]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "The Molecular Basis for Remyelination Failure in Multiple Sclerosis"
    author: "J. Gruchot, V. Weyers, P. Göttle, M. Förster, H.-P. Hartung, P. Küry, D. Kremer"
    url: "https://doi.org/10.3390/cells8080825"
    license: "CC-BY-4.0"
    note: "Inflammation, demyelination and neurodegeneration, precursor cells, why repair fails, microglia, blood-brain barrier, relapsing and progressive disease."
  - title: "Multiple sclerosis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Multiple_sclerosis"
    license: "CC-BY-SA-4.0"
    note: "Sites of lesions, symptoms, courses and their frequency, age and sex, risk factors, twins, Epstein-Barr virus, oligoclonal bands, criteria."
---
An axon in the brain or spinal cord carries its signals fast because it is wrapped in *myelin*. In **multiple sclerosis** (MS) the immune system attacks this wrapping, here and there, at different times. Where myelin is gone, impulses arrive late or not at all. What a person notices depends on which wires were hit: vision, sensation, strength, balance.

The name describes the tissue. The scars, or *scleroses*, are **multiple**. The disease is usually said to be scattered in *space*, over several parts of the central nervous system, and in *time*, over several episodes. About $2.9$ million people live with it. It most often begins between 20 and 40, and affects two to three times as many women as men.

## What happens in a plaque

A **plaque** is a patch of damage, typically around a small vein. Common places are the optic nerves, the brainstem, the spinal cord and the white matter beside the ventricles. Grey matter is affected as well.

1. **Entry.** Lymphocytes that react to components of the nervous system cross the *blood–brain barrier*, which leaks at that spot. T cells take part, and so do B cells.
2. **Attack.** These cells and the *microglia* and macrophages they activate damage myelin and **oligodendrocytes**, the cells that make it. Swelling adds to the disturbance.
3. **Loss.** Stretches of axon lie bare. Some axons are cut already at this stage.
4. **Settling.** After days or weeks the inflammation dies down and the barrier closes again.
5. **Repair, in part.** Precursor cells, some 5 to 8 % of all cells in the adult brain, can mature into new oligodendrocytes and wrap the axon again.

Repair often fails. The precursors are present, but many stop before they mature, held back by debris of old myelin and by inflammatory signals among other things. Success falls with age and with the length of the disease. What is left is a scar made by astrocytes.

Myelin of the *peripheral* nerves, made by Schwann cells, is generally spared.

## Worked example: crossing a bared stretch

Use the numbers of the page on [axonal conduction](../neurons-and-synapses/axonal-conduction-and-myelination.md), for an axon $1\unit{\mu m}$ thick: $2.6\unit{m/s}$ with myelin, $0.6\unit{m/s}$ without myelin but with sodium channels all along. A repeat of internode and node is $0.14\unit{mm}$.

**Just after the attack.** Below the sheath there are few sodium channels. In the model of that page an impulse passes four bared internodes, arriving $1.5\unit{ms}$ late, but stops when seven are bared in a row. Seven repeats are $7\times0.14 = 0.98\unit{mm}$. In this model a plaque only a millimetre long can block a thin axon. A plaque of $10\unit{mm}$ spans $10/0.14 \approx 71$ repeats, so the axon falls silent.

**Later.** The impulse can pass again if the bare membrane acquires sodium channels, or if new myelin forms. New sheaths are thinner and shorter than the old. Suppose they give half the normal speed, $1.3\unit{m/s}$.

| State of the $10\unit{mm}$ stretch | Speed (m/s) | Time to cross (ms) | Delay (ms) |
|---|---|---|---|
| healthy | $2.6$ | $3.8$ | $0$ |
| freshly bared | none | never | signal lost |
| bare, with new channels | $0.6$ | $16.7$ | $12.8$ |
| remyelinated | $1.3$ | $7.7$ | $3.8$ |

**What it shows.** Signals return in the last two rows, but they stay late. A person may see well again after an attack on the optic nerve while the electrical response of the brain to a visual pattern remains delayed. Recovery of function is not the same as repair.

**Timing matters too.** Take a neighbour $2\unit{\mu m}$ thick. With myelin, speed is proportional to diameter, so it needs $1.9\unit{ms}$ and arrives $1.9\unit{ms}$ before the thinner axon. Bare, speed grows as the square root of diameter: $0.6\sqrt2 = 0.85\unit{m/s}$, and it needs $11.8\unit{ms}$. The gap is now $16.7 - 11.8 = 4.9\unit{ms}$. A volley that arrived nearly together is smeared out, and the target may respond less.

**Check.** For a stretch of length zero all delays vanish. They grow in proportion to its length, so several short plaques in one path add up.

![Left, an axon crossing a stretch of 10 millimetres in four states: healthy, 3.8 milliseconds; freshly bared, the impulse stops; bare with new sodium channels, 16.7 milliseconds; remyelinated with thin, short sheaths, 7.7 milliseconds. Right, schematic curves of disability against years: a relapsing-remitting course with peaks and incomplete recovery; one that turns into steady worsening, called secondary progressive; and a primary progressive course that worsens from the start](../../../figures/neuroscience/neurological-disorders/multiple-sclerosis.svg)

## From wires to symptoms

Each symptom follows from the path affected, and from what conduction in it has become.

| What happens | Example |
|---|---|
| Block | blurred vision in one eye, weakness, numbness |
| Slowing and smearing | poor coordination, trouble with fast, precise signals |
| Impulses that arise by themselves in bare axons | tingling; an electric feeling down the back when the neck bends (*Lhermitte's sign*) |
| Block that comes and goes | worse vision or strength when warm (*Uhthoff's phenomenon*) |

The last row looks strange, because normal axons conduct *faster* when warm. But warmth also shortens the impulse, so that less charge is delivered to the next stretch of membrane. A healthy node has charge to spare. A partly bared axon that only just succeeds may now fail. Cooling restores it, which shows that no new damage has been done.

**Fatigue** is common, and its mechanism is not well understood. Changes in thinking, mood and bladder control also occur.

## The course over years

- **Relapsing-remitting:** new symptoms appear over days, last for weeks and then fade, wholly or in part. About four people in five start this way.
- **Secondary progressive:** after years, disability grows steadily, with few relapses or none.
- **Primary progressive:** steady worsening from the start, in 10 to 20 %.

Two processes overlap. *Inflammation* that enters from the blood explains relapses. A slower **neurodegeneration**, with activated microglia behind a closed barrier and loss of axons, explains most of the lasting disability. A bare axon is at risk because it has lost the support of its sheath and spends more energy on pumping sodium.

This division matches what treatments do. Drugs that restrain the immune system reduce relapses and new lesions, to different degrees and with different risks. They do much less for steady progression. No treatment is yet established that restores myelin.

## Why it begins

There is no single known cause.

- **Virus.** In a large study of US military personnel the risk of MS rose about 32 times after infection with the *Epstein–Barr virus*. Yet most adults carry this virus and very few have MS. It seems to be nearly necessary, and far from sufficient.
- **Genes.** An identical twin of an affected person has a risk of about 30 %, a non-identical twin about 5 %. Genes matter, but in most identical pairs the second twin is not affected. Variants of immune genes, above all *HLA-DR15*, contribute most.
- **Surroundings.** Smoking and low vitamin D are associated with higher risk. MS is commoner far from the equator, with exceptions.

There is no single test. The diagnosis combines symptoms, magnetic resonance images, often antibodies made within the nervous system (*oligoclonal bands* in the cerebrospinal fluid), and the exclusion of other causes.

## Common mistakes and limits

- **"MS is a disease of the muscles."** The muscles and their nerves are generally healthy. The fault lies in the central pathways.
- **"Only myelin is damaged."** Axons are lost from early on.
- **"The size of the lesions gives the disability."** A small plaque in the spinal cord can matter more than a large one in a silent region.
- **"It is inherited."** Risk is; the disease itself is not passed on directly.
- **"Symptoms in heat mean a new attack."** They can come from old plaques and pass on cooling. A page cannot tell the two apart in a given person.
- **Limits of the example.** The speeds come from a model with channels of the squid, the threshold of seven internodes depends on its settings, and the speed after repair is assumed. Real plaques contain axons in all states at once.

## Place in the wiki

[Conduction and myelination](../neurons-and-synapses/axonal-conduction-and-myelination.md) supplies the physics used here. *Glial cells* describes oligodendrocytes and microglia, *Neurodegeneration* the later phase, and *Autoimmunity* the loss of tolerance behind the attack.
