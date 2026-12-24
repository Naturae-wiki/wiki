---
id: history-and-philosophy-of-physics/history-of-physics/italian-physics-history
title: "History of Italian physics"
summary: "Contributions from Galileo and Volta to Fermi and the Via Panisperna group."
prerequisites: [history-and-philosophy-of-physics/history-of-physics/scientific-revolution]
tags: [history-of-physics, galileo, volta, fermi, slow-neutrons]
aliases: [storia della fisica italiana, ragazzi di via Panisperna]
references:
  - title: "Enrico Fermi"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Enrico_Fermi"
    license: "CC-BY-SA-4.0"
    note: "Checked the Rome chair, the members of the group, the neutron experiments of 1934, the effect of paraffin on silver, the mistaken new elements, the Nobel Prize and the emigration."
  - title: "Alessandro Volta"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Alessandro_Volta"
    license: "CC-BY-SA-4.0"
    note: "Checked Volta's posts, the dispute with Galvani, the materials of the pile, the letter to the Royal Society of 20 March 1800 and the law of capacitance."
  - title: "A brief history of Florentine physics from the 1920s to the end of the 1960s"
    author: "Roberto Casalbuoni, Daniele Dominici, Massimo Mazzoni"
    url: "https://arxiv.org/abs/2207.05441"
    license: "CC-BY-4.0"
    note: "Checked Corbino and Garbasso, Fermi's statistics and Dirac's, the chairs of 1926, Rossi's coincidence circuit, Occhialini's move to Cambridge and the racial laws."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Physics has no nationality, but physicists work in places, with teachers, funds and governments. This page follows one country through three moments: Galileo in the seventeenth century, Alessandro Volta around 1800, and the group that gathered around Enrico Fermi in Rome between the two world wars. The picture to keep in mind is of a few bright periods, each depending on a small number of people and on the institutions that let them work, and each easily interrupted. For the last of them we can do more than tell the story. The discovery that Fermi's group made on 22 October 1934 rests on a calculation with colliding spheres, and we shall carry it out.

## The idea in words

The three moments share a pattern. Someone turned a vague subject into one with *a controllable source and a measured quantity*.

- **Galileo** slowed down falling by using inclined planes, so that times and distances could be compared.
- **Volta** replaced the brief spark of static electricity with a steady current.
- **Fermi** replaced charged projectiles, which nuclei repel, with neutrons, and then learned to control the neutrons' speed.

## The main steps

**Galileo.** His telescopic discoveries were published in 1610. His study of falling bodies and projectiles, the *Discourses on Two New Sciences*, followed in 1638. The page on the [scientific revolution](scientific-revolution.md) places them beside the work of Copernicus, Kepler and Newton, and the page on [free fall](../../mechanics/kinematics/free-fall.md) gives the law in modern form.

**Volta.** Volta taught at Como and, from 1779, at the University of Pavia. He found that the charge $Q$ on a conductor is proportional to its electrical tension $V$, which we now write $Q = CV$, where $C$ is the capacitance. Luigi Galvani of Bologna had seen the muscles of a frog's leg contract when touched by two metals, and spoke of *animal electricity*. Volta held that the leg was only a detector and that the two different metals were the source. He replaced the leg with paper soaked in brine, and then stacked many pairs of metal discs separated by brine-soaked cardboard. This *pile*, described in a letter to the Royal Society of London dated 20 March 1800, gave a continuous current. Its consequences belong to the page on *Nineteenth-century classical physics*. The unit of electric potential, the volt, is named after him.

**Rome and Florence.** In the 1920s two directors rebuilt Italian physics, Antonio Garbasso in Florence and Orso Mario Corbino in Rome, whose institute stood in Via Panisperna. In 1926 Fermi, then working in Florence, published the statistics of particles that obey Pauli's exclusion principle. Paul Dirac reached the same result independently a few months later, hence the name Fermi-Dirac statistics. In the same year Corbino obtained for Rome one of the first Italian chairs of theoretical physics, and Fermi won it. Franco Rasetti, Edoardo Amaldi, Emilio Segrè, Ettore Majorana and later Bruno Pontecorvo joined him. They are remembered as the *Via Panisperna boys*. Fermi's theory of beta decay followed in 1933 and 1934.

**Cosmic rays.** In Florence, on the hill of Arcetri, Bruno Rossi published in 1930 a circuit that registers a signal only when several counters fire together. Giuseppe Occhialini took this technique to Cambridge in 1931 and, with Patrick Blackett, made cosmic rays trigger the cloud chamber that photographed them.

## Neutrons in Via Panisperna

In January 1934 Irène Curie and Frédéric Joliot showed in Paris that alpha particles can make ordinary elements radioactive. Alpha particles are positively charged and are repelled by nuclei. In March Fermi tried neutrons, which have no charge. His source, radon mixed with beryllium, was weak, but it worked, and the group went through the elements in order.

In October they noticed that the activity induced in silver depended on what stood nearby. On 22 October Fermi put a piece of paraffin wax between the source and the target, and the activity rose, in the best cases by about a hundred times. By the afternoon he had an explanation. Paraffin is full of hydrogen. A neutron that hits a hydrogen nucleus, a proton of almost its own mass, loses much of its energy, and a slow neutron is captured more easily than a fast one.

## The argument: how a neutron slows down

Let a neutron of mass $m$ and speed $v$ (in $\mathrm{m/s}$) strike a nucleus at rest of mass $Am$, where $A$ is close to the mass number. The collision is [elastic](../../mechanics/newtonian-dynamics/elastic-collisions.md). Work in the frame of the centre of mass, which moves at

$$
v_\text{cm} = \frac{v}{A+1}
$$

In that frame the neutron arrives with speed $v-v_\text{cm} = Av/(A+1)$. An elastic collision turns the direction of this velocity by some angle $\theta$ and leaves its size unchanged. To return to the laboratory we add $\vec v_\text{cm}$. The square of the final speed $v'$ is

$$
v'^2 = \left(\frac{Av}{A+1}\right)^2+\left(\frac{v}{A+1}\right)^2+\frac{2Av^2}{(A+1)^2}\cos\theta
$$

The kinetic energy $E$ is proportional to the square of the speed, so

$$
\frac{E'}{E} = \frac{A^2+1+2A\cos\theta}{(A+1)^2}
$$

The largest value, at $\theta=0$, is $1$. The smallest, at $\theta=180^\circ$, is

$$
\alpha = \left(\frac{A-1}{A+1}\right)^2
$$

For hydrogen $\alpha = 0$: one head-on collision can stop the neutron. For lead, with $A=207$, $\alpha = 0.981$, so the neutron keeps at least 98% of its energy.

**The average.** Suppose that all directions are equally likely in the centre-of-mass frame. Then $\cos\theta$ is uniformly distributed between $-1$ and $1$, and since $E'$ is linear in $\cos\theta$, the ratio $y = E'/E$ is uniform between $\alpha$ and $1$. Each collision *multiplies* the energy by a factor, so the useful average is that of the logarithm:

$$
\xi = \left\langle\ln\frac{E}{E'}\right\rangle = -\frac{1}{1-\alpha}\int_\alpha^1\ln y\,\dd y
$$

An antiderivative of $\ln y$ is $y\ln y-y$. It equals $-1$ at $y=1$ and $\alpha\ln\alpha-\alpha$ at $y=\alpha$, which gives

$$
\xi = 1+\frac{\alpha\ln\alpha}{1-\alpha}
$$

After $n$ collisions the logarithm of the energy has dropped on average by $n\xi$. To go from $E_0$ to a final energy $E_\text{f}$ takes about

$$
n = \frac{1}{\xi}\ln\frac{E_0}{E_\text{f}}
$$

## Worked example: hydrogen, carbon and lead

Take a fast neutron of $E_0 = 2\unit{MeV}$, a round value, and slow it to the thermal energy at room temperature, $E_\text{f} = 0.0253\unit{eV}$. The logarithm is $\ln(7.91\times10^7) = 18.19$.

| Nucleus | $A$ | $\alpha$ | $\xi$ | collisions $n$ |
|---|---|---|---|---|
| hydrogen | 1 | 0 | 1 | 18 |
| carbon | 12 | 0.716 | 0.158 | 115 |
| lead | 207 | 0.981 | 0.00963 | 1890 |

![Neutron energy against number of collisions, both on logarithmic axes, starting from 2 MeV. The solid hydrogen curve reaches the thermal energy of 0.025 eV after about 18 collisions, the dashed carbon curve after about 120 and the dotted lead curve after about 1900](../../../figures/history-and-philosophy-of-physics/history-of-physics/neutron-slowing-down.svg)

The figure plots $E_0e^{-n\xi}$, with the final counts rounded to two figures. Hydrogen needs about a hundred times fewer collisions than lead.

**Why slowness helps.** A neutron passing a nucleus of size $d$ stays near it for a time $d/v$. For many nuclei at low energy the probability of capture is proportional to this time, a rule called the *$1/v$ law*. The speed is $v = \sqrt{2E/m}$, with $m = 1.675\times10^{-27}\unit{kg}$, which gives $1.96\times10^7\unit{m/s}$ at $2\unit{MeV}$ and $2.20\times10^3\unit{m/s}$ at $0.0253\unit{eV}$. The slow neutron stays about 8900 times longer. The gain seen in 1934 was far smaller. Only part of the neutrons were slowed and reached the target, and the $1/v$ law does not hold over the whole range of energies.

## After 1934

The group also bombarded uranium and thorium, and believed that it had made new, heavier elements. Ida Noddack suggested that the nucleus might instead have broken into lighter pieces. She was not followed up, and the supposed elements were later recognized as products of fission. Fermi received the Nobel Prize in 1938 for the new radioactive elements and for the reactions of slow neutrons.

By then the group was dispersing. Majorana disappeared in 1938, soon after taking a chair in Naples. In the same year the fascist government's racial laws drove out Rossi, and they threatened Fermi's wife, Laura Capon, who was Jewish. The Fermis left for Stockholm and went on to New York. In Chicago, on 2 December 1942, Fermi's team started the first nuclear reactor, in which slow neutrons keep the fission going.

Work in Italy did not stop. In experiments begun in Rome in 1945, Marcello Conversi, Ettore Pancini and Oreste Piccioni showed that the main particle of penetrating cosmic rays does not interact strongly with nuclei. At Frascati, a group led by Bruno Touschek, born in Vienna, built AdA, the first storage ring for electrons and positrons, which held its first electrons in February 1961.

## Checks and limits

**Dimensions.** $\alpha$, $\xi$ and $n$ are ratios or logarithms of ratios, so they are pure numbers.

**Limiting cases.** For $A\to1$, $\alpha\to0$ and $\alpha\ln\alpha\to0$, so $\xi\to1$. For large $A$, $\xi\approx2/A$: for lead this gives $0.00966$, close to the exact value.

**Limits of the calculation.** We assumed free nuclei at rest and equal probability for all directions. Below about $1\unit{eV}$ the binding and thermal motion of the hydrogen atoms matter. Fast neutrons can also excite a heavy nucleus and lose energy in that way, so the count for lead is only an elastic estimate. Capture along the way is ignored too.

**Limits of the story.** Three moments leave out most of the physicists and most of the years. "Italian" is itself a loose label, since the Italian state was founded only in the nineteenth century, after both Galileo and Volta had died.

## Common mistakes

- **"Heavy materials stop neutrons best."** For slowing by elastic collisions, light nuclei are far better. A ball bouncing off a wall keeps its speed; one that hits an equal ball can lose it all.
- **"Fermi discovered fission in 1934."** His group produced it without recognizing it.
- **"Volta proved Galvani wrong."** Volta was right that two metals and a wet conductor give a current. Nerves and muscles nevertheless do produce electrical signals of their own.
- **"The paraffin was pure luck."** Fermi said that he chose it without conscious reasoning. But the effect of hydrogen on neutrons was already being studied, and he explained the result within hours.

## Connections

The page builds on the [scientific revolution](scientific-revolution.md). The wider setting of Fermi's work is on the page on *Birth of modern physics*, and the later story belongs to *Twentieth-century physics*. The collision argument is an application of [elastic collisions](../../mechanics/newtonian-dynamics/elastic-collisions.md), and the same reasoning is used to choose the moderator of a nuclear reactor.
