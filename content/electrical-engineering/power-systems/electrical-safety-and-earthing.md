---
id: electrical-engineering/power-systems/electrical-safety-and-earthing
title: "Electrical safety and earthing"
summary: "What current through the body depends on, earthing systems, protective conductors, and how fuses and residual-current devices disconnect a fault."
prerequisites: [electromagnetism/circuits/kirchhoffs-laws, electromagnetism/electric-current/ohms-law]
tags: [electrical-safety, earthing, residual-current-device, protection]
aliases: ["sicurezza elettrica", "impianto di terra", "interruttore differenziale"]
references:
  - title: "Residual-current device"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Residual-current_device
    license: CC-BY-SA-4.0
    note: "Checked: comparison of line and neutral currents, 30 mA rating, danger above 20 mA, no protection for line-to-neutral contact or overload, high loop impedance in TT systems."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Inside a washing machine a wire works loose and touches the metal case. Nothing visible happens, but the case may now be at mains voltage, and the next person to touch it completes a circuit through their body to the ground. Electrical safety rests on two ideas. First, give the fault current an easy path of metal, so that the case stays at a lower voltage and the current is large enough to be noticed. Second, use a device that notices it and cuts the supply in a fraction of a second. The metal path is the **protective conductor** with the **earthing** of the installation. The devices are fuses, circuit breakers and residual-current devices.

This page explains principles. Real installations follow national codes, whose values differ, and are the work of qualified people.

## What the current through the body depends on

Harm depends mainly on the *current* through the body and on its *duration*. Mains current at $50$ or $60\unit{Hz}$ interferes with the electrical signals of nerves and muscles. It can cause contractions that prevent a person from letting go, disturb breathing, or make the heart muscle contract without coordination (**ventricular fibrillation**), which stops the circulation. Alternating current above about $20\unit{mA}$ through the body is potentially dangerous if it lasts more than a small fraction of a second. The danger grows with both current and time.

The current follows from [Ohm's law](../../electromagnetism/electric-current/ohms-law.md):

$$
I_b = \frac{U_t}{R_b + R_x} .
$$

Here $U_t$ is the voltage driving the current, $R_b$ is the resistance of the body and $R_x$ that of everything in series, such as shoes and floor, in ohms. The body is not a fixed resistor. Most of the opposition is in the skin, and it falls when the skin is wet, when the contact area is large, and when the voltage is high. The path matters too, since a path through the chest includes the heart.

As a round value for calculation, take $R_b = 1500\unit{\Omega}$. With $230\unit{V}$ and a floor connection of $5\unit{\Omega}$, the current is $230/1505 = 153\unit{mA}$, far above $20\unit{mA}$. Such a current would not trip a $16\unit{A}$ breaker, which carries about a hundred times more in normal use. A breaker alone does not protect a person who touches a live wire.

## Earthing systems

One point of the supply transformer, normally the neutral, is joined to the ground. Two letters describe the system. The first is the connection of the source, the second that of the metal cases.

- **TN**: source earthed, cases joined to that same point by a conductor (PE, *protective earth*). A fault from line to case is nearly a short circuit, closed through metal.
- **TT**: source earthed, cases joined to a separate local electrode. The fault current returns through the ground.
- **IT**: source isolated from earth, or connected through a high impedance; cases earthed. A first fault to a case drives only a small current, so the supply can continue while the fault is found. A second fault on another conductor makes a large current.

In all three, metal pipes and structural metal are also joined to the earthing terminal. This **bonding** reduces the voltage between things a person can touch at the same time.

![A line-to-case fault, with the numbers of the examples. The thick path is the fault current. In the TN system it returns through the protective conductor PE; in the TT system it returns through two electrodes and the ground. In both, the return path passes outside the residual-current device (dashed ring), which encloses line and neutral together.](../../../figures/electrical-engineering/power-systems/earth-fault-loops-tn-and-tt.svg)

## Fault in a TN system

[Kirchhoff's voltage law](../../electromagnetism/circuits/kirchhoffs-laws.md) around the fault loop gives, for a contact of negligible resistance and treating the impedances as resistances,

$$
U_0 = I_F\,(R_s + R_L + R_{PE}) \quad\Rightarrow\quad I_F = \frac{U_0}{R_s + R_L + R_{PE}}, \qquad U_t = R_{PE}\,I_F .
$$

$U_0$ is the rms voltage from line to earth, $R_s$ the resistance of the supply up to the installation, and $R_L$ and $R_{PE}$ those of the line and protective conductors of the circuit. The voltage $U_t$ of the case is taken relative to the main earthing terminal, neglecting any voltage drop on the supply side of the protective conductor.

*Example.* A circuit of $30\unit{m}$ has copper conductors of $2.5\unit{mm^2}$. At $70\ ^\circ\mathrm C$ the [resistivity](../../electromagnetism/electric-current/resistivity.md) of copper is about $0.0206\unit{\Omega\,mm^2/m}$, so $R_L = R_{PE} = 0.0206\cdot30/2.5 = 0.247\unit{\Omega}$. Take $R_s = 0.35\unit{\Omega}$. Then

$$
I_F = \frac{230}{0.844} = 272\unit{A}, \qquad U_t = 0.247\cdot272 = 67\unit{V} .
$$

The case is at $67\unit{V}$, not $230\unit{V}$, but this could still drive $67/1500 = 45\unit{mA}$ through a person. The conductor lowers the voltage; **disconnection** removes it. A household breaker of type B rated $16\unit{A}$ has a magnetic release that acts at no more than five times its rating, $80\unit{A}$. The fault current exceeds this, so the breaker opens almost at once. The condition to check is that the loop resistance is small enough: here $230/80 = 2.87\unit{\Omega}$ at most.

The conductor must also survive. If the heat has no time to escape, a cross-section $A$ tolerates $I_F^2t \le k^2A^2$, with $k \approx 115\unit{A\,s^{1/2}/mm^2}$ for copper with PVC insulation. For $2.5\unit{mm^2}$ the limit is $8.3\times10^4\unit{A^2\,s}$. In $0.1\unit{s}$ the fault delivers $7.4\times10^3\unit{A^2\,s}$, about a tenth of it.

## Fault in a TT system, and the residual-current device

Now let the case have its own electrode of $R_A = 50\unit{\Omega}$ and the source one of $R_B = 5\unit{\Omega}$. These dominate the loop:

$$
I_F = \frac{230}{50 + 5} = 4.2\unit{A}, \qquad U_t = 50\cdot4.2 = 209\unit{V} .
$$

The breaker sees $4.2\unit{A}$ and never opens. The case stays at $209\unit{V}$. Earthing alone has achieved very little.

A **residual-current device** (RCD) solves this by measuring a different quantity. Line and neutral pass together through a ring of iron. Apply the current law to a closed surface around the whole appliance: with currents counted towards the appliance,

$$
i_L + i_N = i_\Delta ,
$$

where $i_\Delta$ is the current that leaves by any other route, whether the protective conductor, a pipe or a person. In a healthy circuit $i_\Delta \approx 0$ and the two magnetic effects in the ring cancel. A leakage leaves a net alternating flux, which induces a voltage in a sensing coil and opens the contacts.

An RCD for the protection of people is commonly rated at $I_{\Delta n} = 30\unit{mA}$ and opens within a few tens of milliseconds at sufficiently large leakage. The fault above is about $140$ times this rating. To keep the case below a chosen voltage $U_\text{lim}$, for example $50\unit{V}$, even for a fault just too small to trip the device, one needs

$$
R_A\,I_{\Delta n} \le U_\text{lim} \quad\Rightarrow\quad R_A \le \frac{50}{0.030} = 1.7\unit{k\Omega} ,
$$

which is much easier to achieve than the $50/80 = 0.6\unit{\Omega}$ that the $16\unit{A}$ breaker would require by the same rule.

## Checks, mistakes and limits

- **Limiting case.** As $R_{PE} \to 0$, $U_t \to 0$. If the protective conductor breaks, $R_{PE} \to \infty$ and $U_t \to U_0$: the case takes the full voltage and nothing trips until somebody touches it.
- **"An RCD limits the current to 30 mA."** It limits the *time*. Until it opens, the current is set by voltage and resistance, and the shock is still felt.
- **"With an RCD nothing can happen."** A person touching line and neutral at once, while insulated from earth, is an ordinary load to the RCD. It also does not detect overload or a short circuit from line to neutral. Fuses or breakers remain necessary.
- **"The breaker protects people."** Its rating protects the cable from [overheating](../../electromagnetism/electric-current/joule-heating.md). It protects people from a live case only when the fault loop has a low resistance.
- **"Current takes only the path of least resistance."** It divides among all paths. A person beside a good protective conductor still carries some current, set by $U_t$.
- **Swapping neutral and PE.** The neutral carries the load current in normal operation; PE should not. Joining them after an RCD can make it trip without a fault or miss a real one.

Some appliances avoid the problem with double insulation and need no protective conductor. Very low supply voltages reduce $I_b$ directly. The large currents of faults on the public network, and the relays that find them, are treated in [faults and protection](faults-and-protection.md). The neutral and phase voltages used here come from [three-phase circuits](../circuit-analysis/three-phase-circuits.md).
