---
id: biophysics/biophysics/molecular-motors
title: "Molecular motors"
summary: "Proteins such as kinesin and myosin that convert chemical energy into directed mechanical motion."
prerequisites: [biophysics/biophysics/biomolecules-and-statistical-mechanics]
tags: [biophysics, molecular-motors, kinesin, myosin, atp, stall-force]
aliases: [motori molecolari, proteine motrici]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "A Generalized Kinetic Model for Coupling between Stepping and ATP Hydrolysis of Kinesin Molecular Motors"
    author: "P. Xie, S.-K. Guo, H. Chen"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6801755/"
    license: "CC-BY-4.0"
    note: "Step of 8.2 nm, two-head competition model, fitted parameters for Drosophila kinesin (890, 8 pN, 95 and 3 per second)."
  - title: "Dissecting myosin-5B mechanosensitivity and calcium regulation at the single molecule level"
    author: "L. Gardini, S. M. Heissler, C. Arbore, Y. Yang, J. R. Sellers, F. S. Pavone, M. Capitanio"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6054644/"
    license: "CC-BY-4.0"
    note: "Processive 36 nm steps of myosin-5B, stall near 2 pN, reversal at larger forces."
  - title: "Positive cardiac inotrope omecamtiv mecarbil activates muscle despite suppressing the myosin working stroke"
    author: "M. S. Woody, M. J. Greenberg, B. Barua, D. A. Winkelmann, Y. E. Goldman, E. M. Ostap"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6155018/"
    license: "CC-BY-4.0"
    note: "Working stroke of cardiac myosin, 5.4 nm in the absence of the drug."
---

A **molecular motor** is a protein that turns chemical energy into directed motion. Kinesin carries vesicles along microtubules, the stiff tracks of the cell; myosin pulls on actin filaments and shortens muscle. It is tempting to picture a tiny car engine, but the physics is different. A car coasts and hardly notices thermal jostling. A motor protein stops the instant it stops pushing, and it is struck by water molecules hard enough to throw it about. It works not by overpowering this noise but by *selecting* from it: chemical energy makes forward moves likely and backward moves rare.

## The energy budget

The fuel is ATP, whose hydrolysis to ADP and phosphate releases, under cellular conditions, about $60\unit{kJ/mol}$. For $62.9\unit{kJ/mol}$, a value estimated in human calf muscle during very light exercise, one molecule yields

$$
\Delta\mu = \frac{62.9\times10^{3}\unit{J/mol}}{6.022\times10^{23}\unit{mol^{-1}}} = 1.04\times10^{-19}\unit{J} = 104\unit{pN\,nm} \approx 25\,k_\text{B}T ,
$$

with $k_\text{B}T = 4.12\unit{pN\,nm}$ at $298\unit{K}$. The useful unit is the piconewton-nanometre.

Kinesin takes steps of $d = 8.2\unit{nm}$, the repeat of the microtubule, and normally spends one ATP on each. If a load $F$ pulls backwards, one step does work $Fd$. The second law requires $Fd \le \Delta\mu$, so no motor with this step and one ATP per step can pull harder than

$$
F_\text{max} = \frac{\Delta\mu}{d} = \frac{104\unit{pN\,nm}}{8.2\unit{nm}} \approx 13\unit{pN}.
$$

Real kinesin stalls at $7$ to $8\unit{pN}$. At $8\unit{pN}$ the work of a step would be $66\unit{pN\,nm}$, $63\,\%$ of the budget. Thermal energy sets the other end of the scale: over the same distance it corresponds to a force $k_\text{B}T/d = 0.5\unit{pN}$. Motors pull harder than this, but not by a huge factor.

## Walking hand over hand

Kinesin has two identical **heads**, each able to bind the track and to split ATP. When both are bound, the rear head lets go, swings past its partner and binds in front. It travels $16.4\unit{nm}$ while the body advances $8.2\unit{nm}$. The heads take turns, like hands on a rope. Since one is always attached, kinesin is **processive**: it takes of order a hundred steps before falling off.

Most of the swing is diffusion. A sphere of radius $3\unit{nm}$ in water has $D = k_\text{B}T/6\pi\eta a \approx 7\times10^{-11}\unit{m^2/s}$ and wanders $16.4\unit{nm}$ in a time $x^2/2D \approx 2\unit{\mu s}$. The full cycle takes about ten milliseconds. The motor spends nearly all its time waiting for chemistry.

## Speed against load: a derivation

Let the rear head complete its chemical cycle and detach with rate $k_+$, and the front head with the much smaller rate $k_-$. Whichever detaches is free for a moment and can bind either ahead of the other or behind it. Let $p$ be the probability that it binds ahead. There are four outcomes:

- rear head detaches, binds ahead: a forward step, rate $k_+p$;
- front head detaches, binds behind: a backward step, rate $k_-(1-p)$;
- the other two return the head to where it was: ATP is spent and nothing moves.

The mean velocity is therefore

$$
v = d\,\bigl[k_+p - k_-(1-p)\bigr].
$$

Binding ahead is favoured by an energy $\varepsilon$, since the attached head changes shape and tilts its partner forwards. A backward load $F$ reduces this by $F\delta$, where $\delta$ is a characteristic distance. The Boltzmann ratio is $p/(1-p) = e^{(\varepsilon - F\delta)/k_\text{B}T}$, and the ratio of forward to backward steps becomes

$$
r(F) = \frac{k_+p}{k_-(1-p)} = r_0\,e^{-F\delta/k_\text{B}T}, \qquad r_0 = \frac{k_+}{k_-}e^{\varepsilon/k_\text{B}T}.
$$

At the **stall force** $F_\text{S}$ steps in both directions are equally common, $r = 1$, so $F_\text{S} = (k_\text{B}T/\delta)\ln r_0$ and

$$
r(F) = r_0^{\,1 - F/F_\text{S}} .
$$

Solving the definition of $r$ for $p$ gives $p = r/(r + k_+/k_-)$. Inserting this in the velocity,

$$
v(F) = d\,k_+\,\frac{r(F) - 1}{r(F) + k_+/k_-} .
$$

*Dimensions:* length times rate; the fraction is a pure number. *Limits:* for $r\gg k_+/k_-$ every cycle gives a forward step and $v = dk_+$. At stall $v = 0$. For a very large load $r\to0$ and $v\to -dk_-$: the motor walks slowly backwards.

### Worked example

Values fitted to measurements on fruit-fly kinesin with plenty of ATP are $r_0 = 890$, $F_\text{S} = 8\unit{pN}$, $k_+ = 95\unit{s^{-1}}$ and $k_- = 3\unit{s^{-1}}$. Then $k_+/k_- = 31.7$ and, without load,

$$
v(0) = (8.2\unit{nm})(95\unit{s^{-1}})\,\frac{889}{921.7} = 751\unit{nm/s}.
$$

| load (pN) | $r$ | speed (nm/s) | power (pN nm/s) |
|---:|---:|---:|---:|
| 0 | 890 | 751 | 0 |
| 2 | 163 | 648 | 1300 |
| 4 | 29.8 | 365 | 1460 |
| 6 | 5.5 | 94 | 560 |
| 8 | 1 | 0 | 0 |

The power peaks at $1590\unit{pN\,nm/s}$, or $1.6\times10^{-18}\unit{W}$, near $3.2\unit{pN}$. In this model the heads together split $k_+ + k_- = 98$ ATP per second, an input of $10\,200\unit{pN\,nm/s}$, so the efficiency there is about $16\,\%$. Efficiency falls to zero both without load, where no work is done, and at stall, where ATP is burnt while the motor marks time.

![Left, three stages of a kinesin step on a track with sites 8.2 nanometres apart: head A is behind, lets go and swings past head B, then binds two sites further on, having moved 16.4 nanometres while the body moved 8.2. Right, computed speed and power against opposing load: speed falls from 751 nanometres per second to zero at the stall force of 8 piconewtons and is slightly negative beyond, and power peaks near 3 piconewtons](../../../figures/biophysics/biophysics/kinesin-stepping.svg)

## Speed against fuel

With little ATP the motor waits for it. If ATP binds at rate $k_\text{b}[\mathrm{ATP}]$ and the remaining chemistry takes a mean time $1/k_\text{cat}$, the mean times add:

$$
\frac dv = \frac{1}{k_\text{cat}} + \frac{1}{k_\text{b}[\mathrm{ATP}]}
\quad\Longrightarrow\quad
v = \frac{d\,k_\text{cat}\,[\mathrm{ATP}]}{[\mathrm{ATP}] + K_\text{M}}, \qquad K_\text{M} = \frac{k_\text{cat}}{k_\text{b}} .
$$

This is the *Michaelis–Menten* law. It is linear at low concentration and saturates at high.

Fluctuations reveal more than the mean. If a step requires $n$ successive random events, each with rate $k$, the waiting time has mean $n/k$ and variance $n/k^2$. The ratio of variance to squared mean is $1/n$. The irregularity of stepping thus counts the slow stages in the cycle, even when they cannot be seen.

## Why bother with motors?

A vesicle of radius $0.25\unit{\mu m}$ has in water $D \approx 9\times10^{-13}\unit{m^2/s}$. Diffusing one metre along a nerve fibre would take $x^2/2D \approx 6\times10^{11}\unit{s}$, some 18 000 years. At $0.75\unit{\mu m/s}$, with motors relieving one another, it takes 15 days. The drag at that speed is

$$
F = 6\pi\eta a v \approx 0.004\unit{pN}
$$

in water, a tiny fraction of the stall force. Cytoplasm resists large cargo far more strongly: at a thousand times the viscosity of water the drag would be $3.5\unit{pN}$, within reach of one motor or a few.

## Different motors for different jobs

- **Myosin II**, the muscle motor, has a working stroke of about $5\unit{nm}$ and then lets go. One head is useless for transport, but large teams of them take turns on a filament and pull smoothly.
- **Myosin V** carries cargo along actin. The myosin-5B form walks in $36\unit{nm}$ steps and stalls near $2\unit{pN}$. Again the work per step at stall, $72\unit{pN\,nm}$, is below one ATP: a longer step means a weaker pull, like a higher gear.
- **Rotary motors** such as ATP synthase turn a shaft, driven by ions flowing across a membrane.

## Common mistakes and limits

- **"A motor coasts between steps."** Inertia is negligible; the motor protein itself stops in far less than a nanosecond when the force stops, and even a large vesicle in about ten nanoseconds.
- **"Thermal noise alone could drive it."** At equilibrium forward and backward steps balance exactly. Direction comes from the free energy of ATP.
- **"One ATP always means one step."** That holds well at low load, but less so near stall.
- **The model has limits.** It assumes plentiful ATP and a single characteristic distance. Experiments disagree on whether the stall force depends on ATP concentration, and fits to different preparations and buffers give stall forces between $7$ and $8\unit{pN}$.

## Where this leads

*Optical tweezers* are the instrument that measured these steps and forces. In physiology the collective action of myosin II appears as the *sliding filament mechanism* and *cross-bridge cycling*.
