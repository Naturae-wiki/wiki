---
id: physical-chemistry/electrochemistry/corrosion
title: "Corrosion"
summary: "Metal loss as a short-circuited galvanic cell, the rusting of iron, passivation, and protection by coatings and sacrificial anodes."
prerequisites: [physical-chemistry/electrochemistry/nernst-equation]
tags: [physical-chemistry, electrochemistry, corrosion, rust, passivation, cathodic-protection]
aliases: [corrosione dei metalli, corrosione elettrochimica, protezione catodica]
references:
  - title: "Chemistry 2e, Corrosion"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68826/index.cnxml"
    license: "CC-BY-4.0"
    note: "Rusting of iron as a galvanic cell, equation for hydrated iron(III) oxide, stainless steel, galvanised iron, sacrificial anodes."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Potentials of the iron, zinc, tin, copper, magnesium, aluminium and oxygen couples."
  - title: "Corrosion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Corrosion"
    license: "CC-BY-SA-4.0"
    note: "Passive films within about 10 nm, chromium content of stainless steel, chloride and pitting, crevices and oxygen, area ratio, impressed current."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most metals are found in nature as oxides, sulfides or carbonates, and a good deal of energy is spent to extract them. Left in moist air, many go slowly back. **Corrosion** is this loss of metal by reaction with the surroundings. In the presence of water it is an electrochemical process: metal atoms leave as ions at one spot, their electrons travel through the metal, and something else picks them up at another spot.

The picture to keep in mind is a galvanic cell whose two electrodes are parts of the same piece of metal. The metal itself is the wire, the film of water is the electrolyte, and the circuit is permanently closed. All the energy ends as heat, and the anode is the bridge, the ship or the car.

## The two half-reactions

At the **anodic** sites metal dissolves. For iron

$$
\mathrm{Fe(s)\rightarrow Fe^{2+}(aq)+2\,e^-}
$$

At the **cathodic** sites an oxidant takes the electrons. In neutral water in contact with air it is mainly oxygen:

$$
\mathrm{O_2(g)+2\,H_2O(l)+4\,e^-\rightarrow 4\,OH^-(aq)}
$$

In acids hydrogen ions can do it too, $\mathrm{2\,H^++2\,e^-\rightarrow H_2}$. The metal is a good conductor and cannot accumulate charge, so the two processes are tied together: the *total* anodic current equals the *total* cathodic current. Stop either one and corrosion stops. All methods of protection rest on this.

## Is it favoured?

Standard potentials refer to $1\unit{mol/L}$ of iron ions and to $\mathrm{pH}\ 0$ or $14$, far from a wet railing. The [Nernst equation](nernst-equation.md) brings them to realistic conditions. With $E^\circ(\mathrm{Fe^{2+}/Fe})=-0.447\unit{V}$ and, by a common convention, $10^{-6}\unit{mol/L}$ as the concentration of ions next to a corroding metal,

$$
E_\text{anode} = -0.447\unit{V}+\frac{0.05916\unit{V}}{2}\log_{10}10^{-6} = -0.624\unit{V}
$$

For oxygen at $0.21\unit{bar}$ and $\mathrm{pH}\ 7$, at $25\unit{°C}$,

$$
E_\text{cathode} = 1.229\unit{V}-7(0.05916\unit{V})+\frac{0.05916\unit{V}}{4}\log_{10}0.21 = 0.805\unit{V}
$$

The driving voltage is $0.805+0.624=1.43\unit{V}$, as large as in a battery. Every metal whose potential lies below that of oxygen can corrode in aerated water, and this includes copper and silver. Gold ($+1.50\unit{V}$ for $\mathrm{Au^{3+}/Au}$) does not, unless something that binds its ions lowers its potential.

Without oxygen, water at $\mathrm{pH}\ 7$ could still oxidise iron, since the hydrogen couple is at $-0.41\unit{V}$. The driving voltage is only $0.21\unit{V}$ and hydrogen forms slowly, so in neutral water without air iron lasts a long time.

## How iron rusts

A drop of water on a steel plate shows the mechanism.

1. Oxygen from the air reaches the rim of the drop easily, and the middle, under the thicker layer of water, only slowly.
2. Reduction of oxygen therefore settles at the rim, which becomes the cathode. The middle, poor in oxygen, becomes the anode, and iron dissolves *there*.
3. In the drop $\mathrm{Fe^{2+}}$ ions move outwards and $\mathrm{OH^-}$ ions inwards. This closes the circuit. Dissolved salts speed up corrosion because they carry current well.
4. Where they meet in the presence of oxygen, iron(II) is oxidised further and precipitates as hydrated iron(III) oxide, **rust**:

$$
\mathrm{4\,Fe^{2+}+O_2+(4+2}x\mathrm{)\,H_2O\rightarrow 2\,Fe_2O_3}\cdot x\mathrm{H_2O(s)+8\,H^+}
$$

Rust thus appears beside the pit rather than in it. The same difference in oxygen supply explains why corrosion is worst under dirt, in crevices and just below a water line: the hidden, poorly aerated place is the one that is eaten. Adding the electrode reactions and the last equation gives the overall result $\mathrm{4\,Fe+3\,O_2+2}x\,\mathrm{H_2O\rightarrow2\,Fe_2O_3}\cdot x\mathrm{H_2O}$. Both oxygen and water are needed.

![Left: a water drop on iron. Iron dissolves in the middle, oxygen is reduced at the rim, electrons flow through the metal and rust forms in between. Right: scratches through a zinc and a tin coating. Zinc is the anode and protects the exposed iron; with tin the exposed iron is a small anode fed by a large cathode and dissolves fast.](../../../figures/physical-chemistry/electrochemistry/rusting-drop-and-scratched-coatings.svg)

## How fast: from current to thickness

The charge that leaves with the ions measures the metal lost. For a corrosion current density $j$ (anodic current per unit area), Faraday's constant gives the moles of metal per unit area and time, $j/(nF)$. Multiplying by the molar mass $M$ and dividing by the density $\rho$ gives the speed at which the surface recedes:

$$
v = \frac{jM}{nF\rho}
$$

For iron with $j=10\unit{\mu A/cm^2}$, $M=55.85\unit{g/mol}$, $n=2$ and $\rho=7.87\unit{g/cm^3}$,

$$
v = \frac{(1.0\times10^{-5}\unit{A/cm^2})(55.85\unit{g/mol})}{2\,(96485\unit{C/mol})(7.87\unit{g/cm^3})} = 3.7\times10^{-10}\unit{cm/s} = 0.12\unit{mm/year}
$$

Units: $\mathrm{A/cm^2\times g/mol}$ divided by $\mathrm{C/mol\times g/cm^3}$ is $\mathrm{cm/s}$. A sheet one millimetre thick, attacked evenly on one side, would last about nine years. Even attack is the harmless case. If the oxygen reduced on a large area is paid for by a hole a hundred times smaller, the current density in the hole is a hundred times larger, and the sheet is pierced in about a month.

This explains an important rule for metals in contact. The metal with the lower potential becomes the anode and corrodes faster than it would alone, and the damage is worst when the anode is *small* and the cathode *large*. A steel rivet in a copper sheet is destroyed quickly; a copper rivet in a steel sheet does much less harm.

## Passivation

The potentials say that aluminium ($-1.66\unit{V}$) should corrode far more readily than iron. In ordinary use it hardly does. The first oxide to form is a compact film, a few nanometres thick, that sticks to the metal and separates it from water and oxygen; a scratch heals at once. The metal is **passive**. Chromium behaves in the same way, and steel with at least about $11\%$ of chromium, *stainless steel*, acquires a protective film rich in chromium oxide. Ordinary rust is porous and flakes off, and gives no such protection.

Passivity is a matter of kinetics, not of thermodynamics, and it can be lost. The film of aluminium dissolves in most strong acids and in strong bases. Chloride ions break passive films locally, and the result is **pitting**, a few deep holes in a surface that looks intact.

## Protection

- **Keep the reactants out.** Paint, plastic, grease or a layer of another metal separate iron from water and oxygen. A coating is as good as its weakest point.
- **Zinc coatings.** On *galvanised* steel the zinc has the lower potential ($-0.76$ against $-0.45\unit{V}$). Where the coating is scratched, zinc is the anode and the exposed iron the cathode, on which oxygen is reduced without loss of iron. Tin ($-0.14\unit{V}$) does the opposite: it protects only while it is intact, and in a scratch the iron becomes a small anode. (Inside sealed food cans the order may reverse, because some organic acids bind tin ions and lower the potential of tin.)
- **Sacrificial anodes.** Blocks of zinc, magnesium or aluminium alloy, connected electrically to a hull or a buried pipe, supply the electrons in place of the iron. A zinc block delivering $0.10\unit{A}$ for a year ($3.156\times10^{7}\unit{s}$) loses $m = ItM/(nF) = 0.10\times3.156\times10^{7}\times65.38/(2\times96485) = 1069\unit{g}$, about a kilogram.
- **Impressed current.** A power supply can push the electrons into the structure instead, with an inert electrode as anode. This and the previous method are called *cathodic protection*: the whole object is made a cathode.
- **Change the metal or the medium.** Alloying gives passivity; removing oxygen from the water of a closed boiler takes away the cathodic reaction.

## Common mistakes and limits

- **Looking for the damage where the oxygen is.** Oxygen feeds the cathode; the metal is lost at the anode, often where oxygen is scarce.
- **Predicting rates from potentials.** The voltage tells whether corrosion is possible. The rate depends on films, on the supply of oxygen and on conductivity.
- **Thinking that zinc works only as a barrier.** It protects bare iron nearby as well, but only as far as the water film conducts ions between them.
- **Using the table order everywhere.** Films and complexes shift the potentials of real metals. In sea water, passive stainless steel behaves as a much nobler metal than iron.

## Connections

This page applies the [Nernst equation](nernst-equation.md) and the idea of a [galvanic cell](galvanic-cells.md) to an unwanted cell. *Pourbaix diagrams* map, against potential and pH, where a metal is immune, passive or corroding. *Electrode kinetics* explains how the anodic and cathodic reactions settle at one common potential and one rate. The *extraction of metals* is the opposite journey, from oxide to metal.
