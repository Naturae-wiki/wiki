---
id: optics/lasers/q-switching
title: Q-switching
summary: Producing short, intense laser pulses by temporarily spoiling the cavity quality factor.
prerequisites: [optics/lasers/optical-resonators]
tags: [optics, lasers, q-switching, pulsed-lasers, rate-equations, saturable-absorber]
aliases: [commutazione del Q, laser a impulsi giganti]
references:
  - title: "Q-switching"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Q-switching"
    license: "CC-BY-SA-4.0"
    note: "Low Q while pumping, inversion limited by spontaneous emission, giant pulse of tens of ns in Nd:YAG, acousto-optic, electro-optic and mechanical switches, saturable absorber as passive switch."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A tap that runs all day delivers as much water as a tank emptied in a second, but only the tank can knock a door down. An ordinary laser is like the tap. As soon as the gain exceeds the losses the light starts, and it carries energy away as fast as the pump supplies it. The inversion never rises much above the threshold.

To fill the tank one must stop the laser from lasing. Block the light inside the cavity, for example by covering a mirror, and keep pumping. Without feedback the atoms go on accumulating in the upper level, far beyond the usual threshold. Then uncover the mirror suddenly. The light finds an enormous gain, grows from a few photons to a blinding pulse in some tens of nanoseconds, and empties the store. The cover acts on the quality factor $Q$ of the cavity, low while the energy is stored and high while it is released; hence the name **Q-switching**.

## The two phases

The symbols are those of [optical resonators](optical-resonators.md). $S$ is the fraction of energy that survives a round trip without gain, $L$ the distance between the mirrors, and

$$
\tau_c = \frac{2nL}{c\ln(1/S)}, \qquad Q = 2\pi\nu\tau_c
$$

are the photon lifetime and the quality factor at the frequency $\nu$. A shutter that adds losses reduces $S$, therefore $\tau_c$ and $Q$, and raises the threshold inversion.

**Storage.** With the shutter closed there is no laser light. For a four-level medium with weak pumping, the density $\Delta N$ of the inversion obeys $\dd\Delta N/\dd t = WN-\Delta N/\tau$, with $W$ the pump rate, $N$ the density of active ions and $\tau$ the lifetime of the upper level. Starting from zero,

$$
\Delta N(t) = WN\tau\left(1-e^{-t/\tau}\right) .
$$

After $\tau$ it has reached $63\%$ of its final value, and after $2\tau$ $86\%$. Pumping much longer is a waste, because what enters is lost as spontaneous emission. A good medium for Q-switching therefore has a long $\tau$: $230\unit{\mu s}$ for neodymium in YAG. Dyes, whose upper level lives a few nanoseconds, are unsuitable.

**Release.** The shutter opens, in a time short compared with the growth of the pulse. From now on everything happens so quickly that pumping and spontaneous decay can be ignored.

## Equations of the pulse

Let $N_\text{i}$ be the total inversion at the opening, in number of atoms: $\Delta N$ times the volume of the medium filled by the beam. Let $n(t)$ be the inversion at time $t$ and $q(t)$ the number of photons in the cavity. (In this section $n$ is not the refractive index.) Assume that

- the gain and loss in one round trip are small enough to be spread evenly over time, so the pulse must last longer than a round trip;
- light and inversion are uniform over the cross-section;
- the lower laser level empties at once, so each stimulated emission lowers the inversion by 1.

Let $N_\text{th}$ be the threshold inversion with the shutter open. Photons are lost at the rate $q/\tau_c$. At threshold, stimulated emission exactly replaces them, and it is proportional to both $n$ and $q$. So it is $(n/N_\text{th})\,q/\tau_c$, and

$$
\frac{\dd q}{\dd t} = \frac q{\tau_c}\left(\frac n{N_\text{th}}-1\right), \qquad \frac{\dd n}{\dd t} = -\frac n{N_\text{th}}\,\frac q{\tau_c} .
$$

**The start.** At first $n \approx N_\text{i}$. With $r = N_\text{i}/N_\text{th}$, the photons grow as $e^{(r-1)t/\tau_c}$. They start from about one, given by spontaneous emission, so a pulse with a maximum $q_\text{max}$ needs the **build-up time**

$$
t_\text{b} \approx \frac{\tau_c}{r-1}\ln q_\text{max} .
$$

**The maximum.** Divide the first equation by the second. Time disappears:

$$
\frac{\dd q}{\dd n} = \frac{N_\text{th}}n-1 .
$$

Integrating from $n = N_\text{i}$, where $q \approx 0$,

$$
q = N_\text{i}-n+N_\text{th}\ln\frac n{N_\text{i}} .
$$

The number of photons is greatest when $\dd q/\dd t = 0$, that is at $n = N_\text{th}$:

$$
q_\text{max} = N_\text{th}\,(r-1-\ln r) .
$$

Beyond this point the gain no longer covers the losses. The photons already in the cavity continue to consume the inversion while they leave.

**The energy.** The pulse ends when $q = 0$ again, with a residual inversion $N_\text{f}$. Let $\eta = 1-N_\text{f}/N_\text{i}$ be the fraction of the inversion used. The solution for $q$ gives

$$
r\eta = \ln\frac1{1-\eta} ,
$$

an equation to be solved numerically:

| $r$ | $\eta$ | $q_\text{max}/N_\text{th}$ | full width at half maximum$/\tau_c$ |
|---|---|---|---|
| $1.5$ | $0.58$ | $0.095$ | $8.1$ |
| $2$ | $0.80$ | $0.31$ | $4.5$ |
| $3$ | $0.94$ | $0.90$ | $2.7$ |
| $4$ | $0.980$ | $1.61$ | $2.1$ |
| $8$ | $0.9997$ | $4.92$ | $1.3$ |

(The last column comes from integrating the two equations numerically.) In all, $N_\text{i}-N_\text{f} = \eta N_\text{i}$ photons are emitted. If a fraction $\eta_\text{c}$ of the losses is useful transmission through the output mirror, the energy and the peak power delivered are

$$
E = \eta_\text{c}\,h\nu\,\eta N_\text{i}, \qquad P_\text{max} = \eta_\text{c}\,\frac{h\nu\,q_\text{max}}{\tau_c} .
$$

The duration is about their ratio, $E/P_\text{max} = \tau_c\,r\eta/(r-1-\ln r)$. High inversion and short photon lifetime make short pulses, but the pulse can hardly be shorter than $\tau_c$, because the light must have time to leave.

![Left: one cycle. While the losses (dotted) are high the inversion (dashed) accumulates; when they drop, a short pulse of light empties it. The duration of the pulse and of the opening is greatly exaggerated. Right: computed pulse for an initial inversion four times the threshold, with time counted from the opening of the switch. The number of photons (solid) is greatest at the moment when the inversion (dashed) crosses the threshold.](../../../figures/optics/lasers/q-switched-pulse.svg)

## Worked example: a neodymium laser

A Nd:YAG rod of length $\ell = 5.0\unit{cm}$ and radius $3.0\unit{mm}$ is completely filled by the beam. It has $\sigma = 2.8\times10^{-23}\unit{m^2}$, distributed losses $\alpha = 0.5\unit{m^{-1}}$, and mirrors with $\mathcal R_1 = 1$ and $\mathcal R_2 = 0.50$. The optical length of the cavity is $nL = 0.30\unit{m}$.

- **Cavity.** $\ln(1/S) = \ln2+2\alpha\ell = 0.743$, so $\tau_c = 2.0\unit{ns}/0.743 = 2.7\unit{ns}$. At $1064\unit{nm}$, $Q = 4.8\times10^6$.
- **Threshold.** $\Delta N_\text{th} = 0.743/(2\ell\sigma) = 2.65\times10^{23}\unit{m^{-3}}$. The volume is $1.41\unit{cm^3}$, so $N_\text{th} = 3.75\times10^{17}$ ions.
- **Storage.** Let the pump bring the inversion to $r = 4$, which means $0.77\%$ of the neodymium. The stored energy is $4N_\text{th}h\nu = 0.28\unit{J}$, with $h\nu = 1.87\times10^{-19}\unit{J}$.
- **Energy.** $\eta = 0.98$, and $\eta_\text{c} = \ln2/0.743 = 0.93$. The pulse carries $E = 0.26\unit{J}$.
- **Peak power.** $q_\text{max} = 1.61N_\text{th} = 6.1\times10^{17}$ photons and $P_\text{max} = 39\unit{MW}$.
- **Times.** The pulse is $2.1\tau_c = 5.6\unit{ns}$ wide at half maximum. The build-up takes about $13.6\tau_c = 37\unit{ns}$ by the formula, and $39\unit{ns}$ in the numerical solution.

To store $0.28\unit{J}$ within a lifetime of $230\unit{\mu s}$ takes a power of the order of a kilowatt. Q-switching multiplies it by more than ten thousand, without adding any energy.

The pulse lasts less than three round trips of $2.0\unit{ns}$. The first assumption is therefore only roughly satisfied, and a more exact calculation must follow the light along the cavity.

## How to switch

- **Rotating mirror.** One mirror turns rapidly and is aligned with the other only for an instant. Simple, but slow and sensitive to vibration.
- **Electro-optic switch.** A crystal whose birefringence is controlled by a voltage is placed between a polarizer and a mirror. With the voltage that makes it a quarter-wave plate, light that goes through twice returns with its polarization turned by $90^\circ$, and the polarizer rejects it. Removing the voltage in a few nanoseconds opens the cavity.
- **Acousto-optic switch.** An ultrasonic wave in a piece of glass forms a grating which diffracts part of the light out of the cavity. It opens when the sound is turned off. It is slower and blocks less gain, but suits lasers pumped continuously, with thousands of pulses per second.
- **Saturable absorber.** A material which absorbs weak light and becomes transparent to strong light opens by itself. The first photons that exceed the losses bleach it, and the $Q$ rises. This **passive** method needs no electronics, but the instant of the pulse is less well defined. The absorber must saturate more easily than the gain, otherwise the inversion is used up before the switch opens.

In a laser pumped continuously and switched at regular intervals $T$, the inversion recovers as $1-e^{-T/\tau}$. If $T \gg \tau$ each pulse has the full energy. If $T \ll \tau$ the energy per pulse falls and the average power tends to that of the continuous laser.

## Checks and limiting cases

- **Dimensions.** $h\nu\,q/\tau_c$ is an energy divided by a time; $r$, $\eta$ and $q$ are pure numbers.
- **Just above threshold.** Let $r = 1+\epsilon$. Then $r-1-\ln r \approx \epsilon^2/2$ and $\eta \approx 2\epsilon$. The peak power vanishes as $\epsilon^2$ and the duration grows as $4\tau_c/\epsilon$.
- **Large $r$.** $\eta \to 1$ and $E/P_\text{max} \to \tau_c$: the inversion is converted into photons almost at once, and these leave the cavity in the time $\tau_c$.
- **Numerical test.** The integration confirms $q_\text{max}$ and $N_\text{f}$ to four figures.

## Common mistakes and limits

- **Thinking that Q-switching increases the energy.** For the same pumping it usually gives a little less than free running. It increases the *power*.
- **Expecting ever larger stores.** Before the switch opens, spontaneous photons are amplified in a single pass through the rod. Here the gain per pass is $e^{4\Delta N_\text{th}\sigma\ell} = 4.4$. With much larger values this amplified light empties the store, or stray reflections make the rod lase with the shutter closed.
- **Confusing it with mode-locking.** There the pulse is shorter than the round trip and travels to and fro. Here light fills the whole cavity, and nanoseconds are the natural scale.
- **Using these equations for three-level lasers.** Each emission then lowers the inversion by 2, since the atom arrives in the lower level and stays there.
- **Underestimating the danger.** Such pulses can damage optical coatings, and even a weak reflection can injure an eye before it can blink.

## Connections

The page makes the losses $\ln(1/S)$ of [optical resonators](optical-resonators.md) depend on time, and uses the storage in a long-lived level described in [population inversion](population-inversion.md). *Mode-locking* produces pulses a thousand or more times shorter by acting on the phases of the modes. The high peak power is what makes *second-harmonic generation* and other nonlinear effects efficient.
