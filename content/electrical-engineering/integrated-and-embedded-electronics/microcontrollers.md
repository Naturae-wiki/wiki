---
id: electrical-engineering/integrated-and-embedded-electronics/microcontrollers
title: "Microcontrollers and embedded systems"
summary: "Processor, memory, timers, converters and serial buses on one chip, interrupts, and how a program meets real-time deadlines."
prerequisites: [computer-architecture/processors/von-neumann-architecture, electromagnetism/electronics/adc-and-dac]
tags: [microcontroller, embedded-systems, interrupts, real-time, timers]
aliases: [microcontrollori, sistemi embedded, sistemi a microcontrollore]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Rate-monotonic scheduling"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rate-monotonic_scheduling
    license: CC-BY-SA-4.0
    note: "Checked: shorter period gets higher priority, assumptions of the model, optimality among static priorities, and the utilisation bound as sufficient but not necessary."
---

A washing machine must read a water level, drive a motor, watch a door switch and answer a button, all at once and for years. It needs a computer, but not a fast one with a screen: it needs one that is connected to the physical world and never late. A **microcontroller** is such a computer on one chip. Next to the processor it carries its own memory and a set of **peripherals**, small circuits that count time, measure voltages and exchange bits without occupying the processor. A machine that contains a computer dedicated to its own task is an **embedded system**. The art of using a microcontroller is mostly to let the peripherals do what must be exact in time, and to arrange the program so that the rest is done before its deadline.

## What is on the chip

The processor fetches and executes instructions as in the [von Neumann architecture](../../computer-architecture/processors/von-neumann-architecture.md). Many microcontrollers have separate paths for instructions and data, so that both can be read in the same cycle. The program is stored in **flash** memory, which keeps its contents without power. Variables live in a smaller RAM.

![Main blocks of a microcontroller. The processor reads and writes the registers of the peripherals through the bus. A peripheral that needs attention sends a request to the interrupt controller, which interrupts the processor.](../../../figures/electrical-engineering/integrated-and-embedded-electronics/microcontroller-blocks.svg)

The program controls a peripheral by writing to its **registers**, which usually have addresses like memory. The most common peripherals are:

- **GPIO** (general-purpose input and output): pins that the program reads or sets as 0 or 1.
- **Timers**: counters driven by the clock, which measure intervals and generate waveforms.
- **ADC**: an [analog-to-digital converter](../../electromagnetism/electronics/adc-and-dac.md), usually with a selector for several pins.
- **Serial interfaces**: UART sends characters over a wire with no clock line. SPI has a clock line and one selection wire for each device. I²C connects many devices, each with an address, on two wires.
- **DMA** (direct memory access): copies data between peripherals and memory without the processor.
- **Watchdog**: a counter that resets the chip unless the program clears it regularly, so that a program stuck in a loop restarts.

## Timers and serial lines: exact timing in hardware

**Pulse-width modulation.** A timer counts from 0 to $M - 1$ at the clock frequency $f_\text{clk}$, in hertz, and starts again. A compare register holds a number $c$, and the output pin is high while the count is below $c$. One period lasts $M$ clock cycles, so the output frequency and the duty cycle (the fraction of time spent high) are

$$
f_\text{PWM} = \frac{f_\text{clk}}{M}, \qquad D = \frac{c}{M} .
$$

The smallest change of $D$ is $1/M = f_\text{PWM}/f_\text{clk}$. At a given clock, a higher frequency costs resolution. The mean voltage of the pin is $D$ times the supply, which is how a digital chip sets the speed of a [motor](../electrical-machines/dc-motors.md) or the output of a [buck converter](../power-electronics/buck-converter.md).

**UART clock error.** A UART frame has a start bit, 8 data bits and a stop bit, 10 bits in all. There is no shared clock. The receiver starts its own bit counter at the edge of the start bit and samples each bit at its centre. The centre of the stop bit is $9.5$ bit periods after the edge. If the two clocks differ by a relative error $\varepsilon$, the sampling point has moved by $9.5\,|\varepsilon|$ bit periods by then. It must stay inside the bit, so

$$
9.5\,|\varepsilon| < 0.5 \quad\Rightarrow\quad |\varepsilon| < 5.3\% .
$$

This is an upper limit. The receiver finds the start edge only to within one step of its own sampling clock, often $1/16$ of a bit, which lowers the limit to $(0.5 - 0.0625)/9.5 = 4.6\%$. The error is that between the two ends, so each end should stay well below it.

## Interrupts and deadlines

How does the program learn that something happened? By **polling**, it asks each peripheral in turn, for ever. With an [interrupt](../../computer-architecture/processors/interrupts-and-input-output.md), the peripheral raises a signal; the processor finishes or abandons the current instruction, saves its state, runs a short **handler**, and resumes. An urgent handler can interrupt a less urgent one: this is **preemption**.

Consider $n$ periodic jobs on one processor. Job $i$ is requested every $T_i$ seconds, needs at most $C_i$ seconds of processor time and must finish before its next request. Let $R_i$ be its worst **response time**, from request to completion.

*Polling loop.* Each pass runs the jobs that are waiting. In the worst case a request arrives just after its check. It then waits for all the other jobs and runs last:

$$
R_i^\text{loop} = C_1 + C_2 + \cdots + C_n .
$$

This is the same for every job, urgent or not. It assumes that each job has at most one request waiting.

*Preemption by priority.* Give the shortest period the highest priority. In a window of length $R_i$, a more urgent job $j$ is requested at most $\lceil R_i/T_j\rceil$ times, where the brackets mean rounding up. Each request takes $C_j$. In addition, a less urgent job may have disabled interrupts for a moment to protect shared data. Let $B_i$ be the longest such interval. Adding the contributions,

$$
R_i = C_i + B_i + \sum_{j\ \text{more urgent}}\left\lceil\frac{R_i}{T_j}\right\rceil C_j .
$$

$R_i$ appears on both sides, so start from $C_i + B_i$ and repeat until the value stops changing. The equation is explained further under [real-time systems](../../operating-systems/protection/real-time-systems.md). The deadlines hold if $R_i \le T_i$ for every job.

## Worked example: a motor controller

A chip with $f_\text{clk} = 64\unit{MHz}$ drives a motor with $20\unit{kHz}$ PWM. The timer needs $M = 64\times10^6/(20\times10^3) = 3200$ counts, and the duty cycle has steps of $0.031\%$.

It sends reports at $115\,200$ bits per second. The clock divided by this is $555.6$, and the divider must be a whole number, 556. The true rate is $115\,108$, an error of $-0.08\%$, far below the limit. One byte lasts $10/115\,200 = 86.8\unit{\mu s}$. A receiver that holds a single byte must be served within about that time or it loses data.

The program has three jobs:

| Job | $C$ | $T$ | $C/T$ |
|---|---|---|---|
| control | $0.5\unit{ms}$ | $2\unit{ms}$ | $0.25$ |
| filter | $1.5\unit{ms}$ | $5\unit{ms}$ | $0.30$ |
| report | $3.0\unit{ms}$ | $10\unit{ms}$ | $0.30$ |

The processor is busy for a fraction $0.85$ of the time, so capacity is not the problem.

*Polling.* The worst response is $0.5 + 1.5 + 3.0 = 5.0\unit{ms}$. The control job has a deadline of $2\unit{ms}$ and misses it. In the figure its request at $4\unit{ms}$ is lost, because the previous one is still waiting.

*Preemption.* Let the report job disable interrupts for up to $B = 0.2\unit{ms}$. Then control has $R = 0.5 + 0.2 = 0.7\unit{ms}$. For the filter, the iteration is $1.7 \to 1.7 + 0.5 = 2.2 \to 1.7 + 2\cdot0.5 = 2.7 \to 2.7\unit{ms}$, within $5\unit{ms}$. For the report, which nothing less urgent can block,

$$
3.0 \to 5.5 \to 7.5 \to 8.0 \to 8.0\unit{ms} ,
$$

where the last value is $3.0 + 4\cdot0.5 + 2\cdot1.5$. It is within $10\unit{ms}$. All deadlines hold on the same processor with the same jobs.

![The three jobs of the example, all requested at time zero; tall ticks mark the requests, and blocking is not included. Above, a polling loop: the control job waits for the long report, and one of its requests is lost. Below, preemption: the control job always runs at once, and the report finishes at 8 ms.](../../../figures/electrical-engineering/integrated-and-embedded-electronics/polling-and-preemption-schedule.svg)

## Checks, mistakes and limits

- **Limiting case.** With a single job and no blocking, both formulas give $R = C$.
- **A quick test may be silent.** Deadlines are guaranteed for three jobs if the busy fraction is at most $0.779$, under the assumptions of the model and without blocking. Here it is $0.85$, and the exact calculation still succeeds.
- **Long handlers.** A handler should store the data and leave; slow work belongs to a less urgent job. Otherwise every other response time grows.
- **Shared variables.** If a handler changes a variable while the main program is halfway through reading it, the program can see a mixture of old and new bytes. Reads of such data need a short protected section, and that section is the $B$ above.
- **"A faster clock guarantees the deadline."** It reduces every $C_i$, but a blocking loop that waits for an external event is as long as before. Average times prove nothing either: $C_i$ must be the worst case.
- **Clearing the watchdog in a timer interrupt.** The interrupt can go on working while the main program is stuck, and the protection is lost.

The model leaves out the time to enter and leave a handler. It is short, but it must be added to $C_i$ when handlers run very often. Pins also carry fast edges and little power: loads need a driver, and the wiring must respect [electromagnetic compatibility](electromagnetic-compatibility.md). When the program itself closes a control loop, the sampling period becomes part of the design, as in [digital control](../../control-engineering/digital-and-nonlinear-control/digital-control.md).
