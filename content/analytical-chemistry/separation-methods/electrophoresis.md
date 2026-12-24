---
id: analytical-chemistry/separation-methods/electrophoresis
title: "Electrophoresis"
summary: "Separation of ions and biomolecules by their mobility in an electric field, in gels and in capillaries, and the role of electro-osmotic flow."
prerequisites: [physical-chemistry/electrochemistry/ionic-conductivity, general-chemistry/equilibrium-acids-and-bases/ph-and-autoionisation-of-water]
tags: [analytical-chemistry, separation-methods, electrophoresis, ionic-mobility, electro-osmosis]
aliases: [elettroforesi, elettroforesi capillare, flusso elettroosmotico]
references:
  - title: "Progress of highly reproducible capillary electrophoresis"
    author: "Zhen-Peng Guo, Yi Chen"
    url: "https://doi.org/10.3724/SP.J.1123.2023.12004"
    license: "CC-BY-4.0"
    note: "English abstract only: migration time depends on capillary, field, temperature and buffer; need for a stable electro-osmotic flow; internal standards and mobility scales."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ionisation constants of methanoic and ethanoic acid at 25 °C, used in the example on pH."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Put a narrow band of a mixture of ions in a liquid and switch on an electric field. Each kind of ion drifts at its own speed, cations one way and anions the other, and after a while the single band has become several. This is electrophoresis: a race in which the runners are pulled by their charge and held back by friction. The same drift that makes a solution conduct is used here to take a mixture apart.

Two practical problems shape every version of the method. The liquid must not stir itself, or the bands mix again; and the current must not heat it too much. A gel solves the first problem by holding the liquid in a fine network. A very narrow tube, a capillary, helps with both, and adds something new: the liquid itself starts to move.

## Mobility and what decides it

In a field of strength $\mathcal E$, in $\mathrm{V/m}$, an ion settles at a steady velocity proportional to the field, as described in [conductivity of electrolyte solutions](../../physical-chemistry/electrochemistry/ionic-conductivity.md). In this page velocities carry a sign, positive toward the negative electrode, so we write

$$
v_\text{ep} = \mu\,\mathcal E
$$

where the **electrophoretic mobility** $\mu$, in $\mathrm{m^2\,V^{-1}\,s^{-1}}$, is positive for cations and negative for anions. Its size is the ionic mobility $u$. For a small sphere of charge $q$ and radius $r$ in a liquid of viscosity $\eta$, the balance between the electric force and Stokes friction gives

$$
q\mathcal E = 6\pi\eta r\,v_\text{ep}\qquad\Rightarrow\qquad \mu = \frac{q}{6\pi\eta r}
$$

Mobility thus grows with charge and falls with size, where size includes the water that the ion drags along. In a real buffer the surrounding ions screen the charge, and $\mu$ is smaller than this estimate, which holds at high dilution.

## pH as a control

A weak acid is charged only while it is ionised. Exchange between the two forms is very fast compared with the separation, so each molecule spends a fraction $\alpha$ of its time as the anion and the band moves with the **effective mobility**

$$
\mu_\text{eff} = \alpha\,\mu_{\mathrm{A^-}},\qquad \alpha = \frac{1}{1+10^{\,\mathrm{p}K_a-\mathrm{pH}}}
$$

Take methanoic acid ($K_a = 1.8\times10^{-4}$, $\mathrm{p}K_a = 3.74$) and ethanoic acid ($K_a = 1.8\times10^{-5}$, $\mathrm{p}K_a = 4.74$). At [pH](../../general-chemistry/equilibrium-acids-and-bases/ph-and-autoionisation-of-water.md) 8 both are more than 99.9% ionised, and only the difference between the two anions can separate them. At pH 4.24, midway between the two values, $\alpha = 0.76$ and $0.24$: one acid is on average three times as charged as the other. Choosing the pH is often the strongest tool available. It also has to be held fixed, which is why the liquid is a buffer.

A protein carries both acidic and basic groups. Below a certain pH its net charge is positive, above it negative, and at the **isoelectric point** the net charge is zero and it stops. In *isoelectric focusing* a pH gradient is set up along the gel. A protein that strays from its own isoelectric point becomes charged and is driven back, so the band sharpens instead of spreading.

## Gels: separating by size

Long DNA molecules show that mobility in free liquid is not always enough. Each added unit brings one more charge and also about the same extra friction, so $q$ and friction grow together and the ratio hardly depends on length. In free solution long strands of different length travel together.

A gel breaks this tie. It is a network of polymer (agarose, or polyacrylamide with finer pores) soaked in buffer. Molecules must find their way through the pores, and longer ones are held back more. Over a limited range the distance travelled falls roughly in proportion to the logarithm of the length, so a mixture of fragments of known length, run in a neighbouring lane, serves as a ruler. Very long strands line up with the field, slide through end first and again move at nearly the same speed; the ruler fails there.

Proteins vary in both charge and shape. In the method called SDS-PAGE they are unfolded and covered with a negatively charged detergent, dodecyl sulfate, in an amount roughly proportional to their mass. All then have a similar ratio of charge to mass, and the polyacrylamide gel sorts them mainly by size.

## Capillaries and electro-osmotic flow

A capillary for electrophoresis is usually a fused-silica tube with an inner diameter of some tens of micrometres. Its wall bears silanol groups, $\mathrm{SiOH}$, which lose protons unless the liquid is strongly acidic and leave negative $\mathrm{SiO^-}$ on the surface. Cations from the buffer gather in a thin layer next to the wall, a few nanometres thick. The field pulls this mobile positive layer toward the negative electrode, and by viscosity it drags along all the liquid in the tube. This is **electro-osmotic flow**.

Its speed follows from a balance of forces in the liquid. Let $y$ be the distance from the wall, $\psi(y)$ the electric potential due to the wall and its layer, $\rho$ the charge density and $\varepsilon$ the permittivity of the liquid. Per unit volume, viscous and electric forces cancel, and Poisson's equation links $\rho$ to $\psi$:

$$
\eta\frac{\dd^2 v}{\dd y^2} = -\rho\,\mathcal E,\qquad \rho = -\varepsilon\frac{\dd^2\psi}{\dd y^2}
\qquad\Rightarrow\qquad \eta\frac{\dd^2 v}{\dd y^2} = \varepsilon\mathcal E\,\frac{\dd^2\psi}{\dd y^2}
$$

Integrate once. Far from the wall both $\dd v/\dd y$ and $\dd\psi/\dd y$ vanish, so the constant is zero. Integrate again from the plane where the liquid begins to slip, where $v=0$ and $\psi$ has a value called the **zeta potential** $\zeta$, to the bulk, where $\psi=0$:

$$
v_\text{eo} = -\frac{\varepsilon\zeta}{\eta}\,\mathcal E = \mu_\text{eo}\,\mathcal E
$$

With $\zeta$ negative the flow goes toward the negative electrode. The tube's radius does not appear: outside the thin layer the whole liquid moves at one speed. Pressure-driven flow is instead fastest in the centre, and that difference in speed would widen the bands.

The two motions add up:

$$
v = (\mu+\mu_\text{eo})\,\mathcal E,\qquad t = \frac{L_d}{v} = \frac{L_dL_t}{(\mu+\mu_\text{eo})V}
$$

where $V$ is the voltage, $L_t$ the total length of the capillary and $L_d$ the length up to the detector. If $\mu_\text{eo}$ exceeds the size of an anion's mobility, that anion is carried to the negative electrode against its own drift. One detector then sees cations first, then the neutral molecules all together, then anions.

![Top: arrows show the net velocity in a capillary with a negative wall. Sodium moves faster than the electro-osmotic flow, a neutral molecule moves with it, ethanoate is slowed but still carried toward the negative electrode, and chloride drifts backward. Bottom: computed signal against time, in the order potassium, sodium, lithium, neutral, ethanoate. Peaks are drawn ten times wider than diffusion alone would make them.](../../../figures/analytical-chemistry/separation-methods/capillary-electrophoresis-with-electro-osmosis.svg)

## Worked example

Take $V = 25.0\unit{kV}$, $L_t = 0.60\unit{m}$, $L_d = 0.50\unit{m}$, water at $25\,^\circ\mathrm{C}$ ($\varepsilon = 6.94\times10^{-10}\unit{F/m}$, $\eta = 0.89\times10^{-3}\unit{Pa\,s}$) and an assumed $\zeta = -80\unit{mV}$.

1. The field is $25000/0.60 = 4.17\times10^{4}\unit{V/m}$.
2. $\mu_\text{eo} = 6.94\times10^{-10}\times0.080/(0.89\times10^{-3}) = 6.24\times10^{-8}\unit{m^2\,V^{-1}\,s^{-1}}$, so the liquid moves at $2.6\unit{mm/s}$. A neutral molecule arrives after $192\unit{s}$.
3. For $\mathrm{Na^+}$, $\mu = +5.19\times10^{-8}$ in the same unit. The sum is $11.43\times10^{-8}$ and $t = 105\unit{s}$.
4. For ethanoate, $\mu = -4.24\times10^{-8}$. The sum is $2.00\times10^{-8}$ and $t = 600\unit{s}$.
5. For $\mathrm{Cl^-}$, $\mu = -7.91\times10^{-8}$. The sum is negative: it leaves at the inlet and is never detected.

These mobilities are limiting values; those in a working buffer are lower.

**Units.** $\mathrm{(F/m)\,V/(Pa\,s)} = \mathrm{(C\,V^{-1}\,m^{-1})\,V/(J\,m^{-3}\,s)} = \mathrm{C\,m^2/(J\,s)} = \mathrm{m^2\,V^{-1}\,s^{-1}}$, as a mobility requires.

## Why the peaks are so narrow

In the best case only diffusion along the tube widens a band. With diffusion coefficient $D$ its variance after a time $t$ is $\sigma^2 = 2Dt$. The sharpness is expressed by the number of theoretical plates, $N = L_d^2/\sigma^2$:

$$
N = \frac{L_d^2}{2Dt} = \frac{(\mu+\mu_\text{eo})\,V}{2D}\,\frac{L_d}{L_t}
$$

A higher voltage shortens the time and so gives sharper peaks. For $\mathrm{Na^+}$, with $D = \mu k_BT/e = 1.33\times10^{-9}\unit{m^2/s}$, this is $N = 8.9\times10^5$. Large molecules, with their small $D$, can in principle do better still. Real numbers are lower, because the injected plug has a length, the detector sees a finite window, and some molecules stick to the wall.

Voltage cannot be raised without limit. The heat released per unit volume is $\kappa\mathcal E^2$, with $\kappa$ the conductivity. A warm centre is less viscous than the cooler wall, so ions there run ahead. A narrow tube loses heat easily, and this is the main reason for using one.

## Common mistakes and limits

- **Confusing the electrodes.** DNA, being negative, moves toward the positive electrode in a gel. In a bare silica capillary at neutral pH the flow may carry anions the other way.
- **Reading a size from any gel.** Without SDS, or a uniform charge per length as in DNA, charge and shape also matter.
- **Identifying a peak by its time alone.** The time changes with voltage, temperature, buffer and the state of the wall. Mobilities, or times relative to an internal standard, are more reproducible.
- **Expecting to separate neutral molecules.** They all travel with the flow. They need an additional charged partner to which they bind differently.
- **Forgetting the acid limit.** At low pH the silanol groups are mostly protonated and the flow nearly disappears.

## Connections

This page puts to work the ionic mobilities found from conductivity and the control of charge by pH. The layer of ions at the wall is the subject of *electrical double layer*, which also explains its thickness. Plates and resolution are treated in *principles of chromatography*; there, separation comes from the distribution between two phases, whereas here a single phase is enough. A capillary can also feed a *mass spectrometer*, which identifies what the field has separated.
