---
id: experimental-methods/detectors-and-accelerators/gaseous-detectors
title: "Gaseous detectors"
summary: "Detectors that collect ionization in a gas, including ionization chambers, proportional counters and Geiger counters."
prerequisites: []
tags: [experimental-methods, radiation-detectors, ionization, proportional-counter, geiger-counter, gas-gain]
aliases: [rivelatori a gas, camera a ionizzazione e contatore proporzionale, contatore Geiger-Müller]
references:
  - title: "Gaseous ionization detector"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gaseous_ionization_detector"
    license: "CC-BY-SA-4.0"
    note: "Three operating regions set by voltage: ionization chamber without gas multiplication, proportional counter with discrete avalanches, Geiger region."
  - title: "Geiger–Müller tube"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Geiger%E2%80%93M%C3%BCller_tube"
    license: "CC-BY-SA-4.0"
    note: "UV photons spread avalanches, positive ions end the discharge, 1e9 to 1e10 ion pairs, pulse independent of energy, organic or halogen quenching, dead time."
  - title: "Proportional counter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Proportional_counter"
    license: "CC-BY-SA-4.0"
    note: "P-10 as 90% argon and 10% methane; about 30,000 ion pairs per MeV, consistent with W near 34 eV. Gain formula not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A gas is normally an excellent insulator. When a fast charged particle crosses it, it knocks electrons off some of the molecules and leaves behind a thin trail of free electrons and positive ions. Put two electrodes in the gas with a voltage between them, and those charges drift apart, the electrons to the positive electrode and the ions to the negative one. A pulse of current flows in the external circuit: the particle has been turned into an electrical signal.

That is the whole principle of a gaseous detector. What distinguishes one type from another is the electric field. In a weak field the detector only collects the charge that the particle freed. In a strong field each electron gains enough energy between collisions to free further electrons, and the gas itself amplifies the signal, by a factor of thousands or many millions. The same tube can be an **ionization chamber**, a **proportional counter** or a **Geiger counter**, depending on the voltage applied.

## From deposited energy to charge

Suppose a particle deposits an energy $E_\text{dep}$ in the gas. The mean number of electron-ion pairs is

$$
N = \frac{E_\text{dep}}{W},
$$

where $W$ is the mean energy spent per pair. For fast electrons it is about $34\unit{eV}$ in air and $26\unit{eV}$ in argon. This is roughly twice the energy needed to ionize one molecule, because much of the energy goes into exciting molecules without ionizing them, or into the motion of the freed electrons. The useful fact is that $W$ depends only weakly on the type and energy of the radiation, so $N$ measures the deposited energy. The charge freed is $Ne$, with $e = 1.602\times10^{-19}\unit{C}$ the [elementary charge](../../electromagnetism/electrostatics-in-vacuum/electric-charge.md).

Charged particles ionize directly, at the rate given by the [Bethe-Bloch formula](../../nuclear-physics/radiation-matter-interaction/energy-loss-bethe-bloch.md). Photons must first transfer energy to an electron, by one of the processes described in [photon attenuation](../../nuclear-physics/radiation-matter-interaction/photon-attenuation.md). Since a gas is about a thousand times less dense than a solid, most gamma rays cross it without interacting, and a gas counter sees them mainly through electrons knocked out of its walls.

## The ionization chamber

At very low voltage some electrons and ions meet and recombine before they reach the electrodes. As the voltage rises the losses vanish, and the collected charge settles at a constant value, $Q = Ne$. A detector working on this plateau is an ionization chamber. If $\dot n$ particles per second each deposit $E_\text{dep}$, the mean current is

$$
I = \dot n\, e\,\frac{E_\text{dep}}{W}.
$$

It does not depend on the exact voltage, which makes the chamber stable and accurate. That is why ionization chambers are the standard instruments of [radiation dosimetry](../../medical-physics/medical-physics/radiation-dosimetry.md).

**Example.** Americium-241 emits alpha particles of $5.49\unit{MeV}$. For alpha particles in air $W$ is slightly larger than for electrons, about $35\unit{eV}$. One that stops completely in air makes $N = 5.49\times10^6/35 \approx 1.6\times10^5$ pairs, a charge of $2.5\times10^{-14}\unit{C}$. With $1000$ alpha particles per second the current is $2.5\times10^{-11}\unit{A}$, or $25\unit{pA}$. It is measurable with a good electrometer, but it shows the weakness of the method: a single lightly ionizing particle, which leaves only about a hundred pairs per centimetre of argon, is lost in the electronic noise.

## Gas amplification around a thin wire

To detect such small deposits the charge must be multiplied inside the gas. Between two collisions an electron in a field $E$ gains an energy equal to $eE$ times its free path along the field. Once some electrons gain enough to ionize a molecule, one electron becomes two, two become four, and a **Townsend avalanche** develops. If $\alpha$ is the mean number of ionizations per electron and per unit length (the first Townsend coefficient, in $\mathrm{m^{-1}}$), then $n$ electrons advancing by $\dd s$ produce $\dd n = \alpha n\,\dd s$ new ones. Integrating along the path gives the **gas gain**

$$
M = \frac{n}{n_0} = \exp\left(\int \alpha\,\dd s\right).
$$

The standard geometry is a thin wire of radius $a$, held at a positive voltage $V$, along the axis of a grounded tube of inner radius $b$. For a tube much longer than it is wide, and as long as the charge in the gas is too small to disturb the field, *Gauss's law* makes the field inversely proportional to the distance $r$ from the axis, $E = C/r$. The constant follows from the voltage: $V = \int_a^b E\,\dd r = C\ln(b/a)$. So

$$
E(r) = \frac{V}{r\,\ln(b/a)}.
$$

The field is enormous at the wire and weak elsewhere. Multiplication starts only where $E$ exceeds a threshold $E_\text{min}$, that is, inside the radius

$$
r_c = \frac{V}{E_\text{min}\ln(b/a)}.
$$

To find $M$ we need $\alpha(E)$. A simple model, due to Diethorn, takes $\alpha$ proportional to the field above threshold: the number of electrons doubles each time they fall through a fixed potential difference $\Delta V$. Then $\alpha = (\ln 2/\Delta V)\,E$, and

$$
\ln M = \frac{\ln 2}{\Delta V}\int_a^{r_c}\frac{V}{r\ln(b/a)}\,\dd r
= \frac{\ln 2}{\Delta V}\,\frac{V}{\ln(b/a)}\,\ln\frac{V}{a\,E_\text{min}\ln(b/a)}.
$$

$\Delta V$ and $E_\text{min}$ are fitted to measurements for each gas, and $E_\text{min}$ is proportional to the gas density. For P-10, a mixture of $90\%$ argon and $10\%$ methane, at atmospheric pressure, commonly used values are $\Delta V = 23.6\unit{V}$ and $E_\text{min} = 48\unit{kV/cm}$.

## Worked example: a proportional counter

Take $a = 25\unit{\mu m}$, $b = 1\unit{cm}$, $V = 1500\unit{V}$ and P-10 gas at atmospheric pressure. Then $\ln(b/a) = 5.99$.

- **Field at the wire:** $1500\unit{V}/(25\times10^{-4}\unit{cm}\times5.99) = 100\unit{kV/cm}$. At the tube wall it is only $0.25\unit{kV/cm}$.
- **Avalanche region:** $r_c = 52\unit{\mu m}$, so all the multiplication takes place within $27\unit{\mu m}$ of the wire surface, in less than $0.003\%$ of the volume.
- **Gain:** the electrons fall through $184\unit{V}$ in that region, which is $184/23.6 = 7.8$ doublings, so $M = 2^{7.8} \approx 220$.

Because the avalanche region is so small, nearly every primary electron is freed outside it and drifts in to be amplified by the same mean factor. The output charge $Q = MNe$ is then **proportional** to the deposited energy, wherever the particle crossed. Between two flat plates the gain would instead depend on how far from the anode each electron was freed.

An X-ray of $5.9\unit{keV}$ absorbed in this counter frees $N = 5900/26 \approx 227$ electrons, and the output is $MNe \approx 8\times10^{-15}\unit{C}$. The width of the measured peak comes from two fluctuations. The number of pairs has variance $FN$, where the *Fano factor* $F \approx 0.17$ is below 1 because the total energy is fixed and the ionizations are therefore not independent. The avalanche started by each electron also varies, with relative variance $b_0 \approx 0.5$. The avalanches are independent, so

$$
\left(\frac{\sigma_Q}{Q}\right)^2 = \frac{F + b_0}{N}.
$$

The full width at half maximum of a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) peak is $2.355\,\sigma$, which gives $2.355\sqrt{0.67/227} \approx 13\%$. This statistical limit is close to what good counters achieve.

![Left: electric field against distance from the axis for the counter of the example, on logarithmic scales; only in the narrow shaded band next to the wire does it exceed the multiplication threshold. Right: electrons collected against voltage for events of 100 000 pairs (solid) and 100 pairs (dashed). Region 1 is the ionization chamber, 2 the proportional counter, 3 limited proportionality, 4 the Geiger region, where both events give the same pulse. The gain follows the formula of this page; recombination at low voltage and the ceiling of a billion electrons are illustrative.](../../../figures/experimental-methods/detectors-and-accelerators/gas-gain-and-operating-regions.svg)

## The Geiger counter

As the voltage rises further, the slow positive ions left by the avalanche form a cloud that weakens the field around the wire. Large events are then amplified less than small ones, and proportionality is lost. Higher still, ultraviolet photons from excited molecules start new avalanches all along the wire. The discharge stops only when the sheath of ions has lowered the field below threshold, and the final charge, of order $10^9$ electrons or more, no longer depends on what started it. This is the Geiger-Müller regime, named after Hans Geiger and Walther Müller. The pulse is large enough to need almost no electronics, but it only says *that* a particle passed, not how much energy it left.

Two details matter in practice.

**Quenching.** Ions of the main gas arriving at the tube wall can free electrons there and restart the discharge. A small amount of an organic or halogen gas prevents this: it takes over the charge from the ions on the way and absorbs the ultraviolet light, spending the energy on breaking up its own molecules.

**Dead time.** While the ion sheath drifts away the tube cannot respond. Suppose each recorded count blocks the counter for a fixed time $\tau$, and that particles arriving in that time have no effect. At a recorded rate $m$ the counter is dead for a fraction $m\tau$ of the time, so of the true rate $n$ only $m = n(1 - m\tau)$ is recorded, and

$$
n = \frac{m}{1 - m\tau}.
$$

With $\tau = 100\unit{\mu s}$ and $m = 2000\unit{s^{-1}}$ the counter is dead $20\%$ of the time, and the true rate is $2500\unit{s^{-1}}$. In this model the recorded rate can never exceed $1/\tau = 10^4\unit{s^{-1}}$.

## Checks

- **Dimensions.** $\alpha\,\dd s$ is a pure number, as an exponent must be. In the gain formula $V/\Delta V$ is a ratio of voltages and $a E_\text{min}$ is a voltage, so both factors are dimensionless.
- **Threshold.** When $r_c = a$ the logarithm vanishes and $M = 1$. This happens at $V = aE_\text{min}\ln(b/a) = 719\unit{V}$ for the example: below that voltage the tube is an ionization chamber.
- **Low rate.** For $m\tau \ll 1$ the dead-time formula gives $n \approx m$.

## Common mistakes

- **Reading energy from a Geiger counter.** Its pulses are all alike. A dose rate shown on its display rests on a calibration with one particular radiation.
- **Thinking the electrons make most of the pulse.** The avalanche ends so close to the wire that its electrons fall through little of the voltage before being collected. Most of the signal is induced by the ions as they move outwards through the rest of it.
- **Using $W$ as the ionization energy.** $W$ is an average that includes all the energy that does not ionize.
- **Trusting the gain formula everywhere.** It assumes $\alpha \propto E$ and no space charge, so it fails at large gain. Because $M$ grows exponentially with $V$, a proportional counter also needs a well stabilized supply.

## Connections

The number of pairs follows from the [energy loss](../../nuclear-physics/radiation-matter-interaction/energy-loss-bethe-bloch.md) of the particle, and the counts obey [Poisson statistics](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md). Many parallel wires in one gas volume make a multiwire proportional chamber, developed by Georges Charpak at CERN in 1968, which records where a particle passed as well. *Scintillation detectors* and *semiconductor detectors* replace the gas with a dense material, which stops gamma rays far better; in a semiconductor each charge pair also costs about ten times less energy, so the statistical fluctuations are smaller.
