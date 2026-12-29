---
id: electrical-engineering/analog-electronics/transistor-biasing
title: "Transistor biasing"
summary: "How a load line and a bias network set the quiescent point of a bipolar or field-effect transistor and keep it stable against spread and temperature."
prerequisites: [electromagnetism/electronics/transistors, electromagnetism/circuits/network-theorems]
tags: [transistor, biasing, load-line, quiescent-point, analog-electronics]
aliases: ["polarizzazione del transistor", "punto di lavoro", "retta di carico"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Bipolar transistor biasing"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bipolar_transistor_biasing
    license: CC-BY-SA-4.0
    note: "Checked: collector current proportional to beta in fixed bias; large RE or small R1||R2 removes it; VBE falls 2 mV per degree at constant current; thermal runaway."
---

A [transistor](../../electromagnetism/electronics/transistors.md) used as an amplifier needs a steady current before any signal arrives. A microphone signal swings both ways around zero, but the collector current of a transistor cannot go negative. So the circuit first sets a direct current somewhere in the middle of the available range, and the signal then moves the current up and down around it. Setting this resting state is called **biasing**, and the resting state is the **quiescent point** or **operating point**, written $Q$. A good bias circuit does two jobs: it places $Q$ where there is room to swing, and it keeps it there when the transistor is replaced by another or becomes warm.

## The load line

Take an npn bipolar transistor with a collector resistor $R_C$ to a supply $V_{CC}$ and an emitter resistor $R_E$ to ground. All currents are in $\mathrm{A}$, voltages in $\mathrm{V}$ and resistances in $\Omega$, and capital letters denote direct (quiescent) values. In the **active region** the base current $I_B$ controls the collector current $I_C$ through the current gain $\beta$, and Kirchhoff's current law gives the emitter current $I_E$:

$$
I_C = \beta I_B, \qquad I_E = I_C + I_B = (\beta + 1)\,I_B .
$$

Kirchhoff's voltage law from the supply through $R_C$, the transistor and $R_E$ to ground reads $V_{CC} = R_CI_C + V_{CE} + R_EI_E$. For large $\beta$, $I_E \approx I_C$, and

$$
I_C \approx \frac{V_{CC} - V_{CE}}{R_C + R_E} .
$$

In the plane of $V_{CE}$ and $I_C$ this is a straight line, the **load line**. It contains only the external circuit. The transistor contributes its own curve, nearly horizontal in the active region at the height $\beta I_B$. The operating point must satisfy both, so $Q$ is their intersection.

The two ends of the line are the limits of the swing. At the right end the transistor is **cut off**: $I_C = 0$ and $V_{CE} = V_{CC}$. At the left end it is **saturated**: $V_{CE}$ is about $0.2\unit{V}$ and $I_C$ no longer follows $\beta I_B$. A signal that pushes the point to either end is clipped. A $Q$ near the middle therefore allows the largest symmetrical swing.

## Why a fixed base current is a poor choice

The simplest bias is one resistor $R_B$ from $V_{CC}$ to the base, with the emitter grounded. The base-emitter junction drops $V_{BE} \approx 0.7\unit{V}$ in silicon, so

$$
I_B = \frac{V_{CC} - V_{BE}}{R_B}, \qquad I_C = \beta\,\frac{V_{CC} - V_{BE}}{R_B} .
$$

The collector current is proportional to $\beta$, and $\beta$ is the least reliable number of a transistor. Two samples of the same type can easily differ by a factor of two or more, and $\beta$ also changes with temperature and current. A circuit tuned for one sample can saturate the next, as the middle panel of the figure shows.

![Left: the voltage-divider bias circuit, with resistances in ohms. Middle: with a fixed base current and the same collector resistor but no emitter resistor, doubling the current gain sends the operating point into saturation. Right: with the divider and an emitter resistor the three points almost coincide. The shape of the curves near zero voltage is schematic.](../../../figures/electrical-engineering/analog-electronics/bias-circuit-and-load-lines.svg)

## Voltage-divider bias

The remedy is to fix the emitter *voltage* instead of the base current. A divider $R_1$, $R_2$ holds the base at a nearly constant voltage; $R_E$ then turns the emitter voltage into a current. By [Thévenin's theorem](../../electromagnetism/circuits/network-theorems.md), the divider seen from the base is a source $V_\text{th}$ behind a resistance $R_\text{th}$:

$$
V_\text{th} = V_{CC}\,\frac{R_2}{R_1 + R_2}, \qquad R_\text{th} = \frac{R_1R_2}{R_1 + R_2} .
$$

The voltage law around the loop from this source through the base-emitter junction to ground is

$$
V_\text{th} = R_\text{th}I_B + V_{BE} + R_E(\beta + 1)I_B .
$$

Solve for $I_B$ and multiply by $\beta$:

$$
I_C = \frac{\beta\,(V_\text{th} - V_{BE})}{R_\text{th} + (\beta + 1)R_E} .
$$

If $(\beta + 1)R_E \gg R_\text{th}$ and $\beta \gg 1$, the gain cancels:

$$
I_C \approx \frac{V_\text{th} - V_{BE}}{R_E} .
$$

The physical reason is **negative feedback**. Suppose $I_C$ rises for any cause. The voltage across $R_E$ rises with it, the base is held by the divider, so $V_{BE}$ shrinks and the transistor conducts less. Most of the original rise is cancelled.

The choice of values is a compromise. A smaller $R_\text{th}$ improves stability but wastes current in the divider and loads the signal source. A larger $V_\text{th}$ makes changes of $V_{BE}$ less important but leaves less voltage for the swing.

## Worked example

Let $V_{CC} = 12\unit{V}$, $R_1 = 47\unit{k\Omega}$, $R_2 = 10\unit{k\Omega}$, $R_C = 4.7\unit{k\Omega}$, $R_E = 1.0\unit{k\Omega}$ and $V_{BE} = 0.7\unit{V}$. Then $V_\text{th} = 12\cdot10/57 = 2.105\unit{V}$ and $R_\text{th} = 470/57 = 8.25\unit{k\Omega}$. For $\beta = 100$,

$$
I_C = \frac{100\cdot(2.105 - 0.7)}{8.25 + 101}\unit{mA} = 1.29\unit{mA}, \qquad I_E = \tfrac{101}{100}\,I_C = 1.30\unit{mA},
$$

$$
V_{CE} = 12 - 4.7\cdot1.286 - 1.0\cdot1.299 = 4.66\unit{V} .
$$

This is well above $0.2\unit{V}$, so the assumption of the active region is confirmed. For comparison, a fixed-base circuit with the same $R_C$, no $R_E$ and $R_B = 878\unit{k\Omega}$ gives the same current at $\beta = 100$. Now change the transistor:

| $\beta$ | divider: $I_C$ | divider: $V_{CE}$ | fixed base: $\beta I_B$ | fixed base: state |
|---|---|---|---|---|
| $100$ | $1.29\unit{mA}$ | $4.66\unit{V}$ | $1.29\unit{mA}$ | active |
| $200$ | $1.34\unit{mA}$ | $4.34\unit{V}$ | $2.57\unit{mA}$ | saturated |
| $300$ | $1.36\unit{mA}$ | $4.22\unit{V}$ | $3.86\unit{mA}$ | saturated |

In the fixed-base circuit the collector resistor cannot carry more than $(12 - 0.2)/4.7 = 2.51\unit{mA}$, so the last two entries are never reached. With the divider, tripling $\beta$ raises the current by $6\%$.

**Temperature.** At constant current $V_{BE}$ falls by about $2\unit{mV}$ per kelvin. A junction $40\unit{K}$ warmer has $V_{BE}$ lower by $0.08\unit{V}$, and with $\beta = 100$ unchanged $I_C$ grows by $100\cdot0.08/109.2 = 0.073\unit{mA}$, or $5.7\%$. Had the base-emitter voltage itself been held fixed, the current would have risen many times over, since it depends exponentially on $V_{BE}$. More current can mean more heat, which raises the current again: this loop is **thermal runaway**, a real danger in power transistors, and $R_E$ counteracts it.

## Field-effect transistors

An insulated gate draws practically no direct current, so the divider of a MOSFET sets the gate voltage $V_G$ exactly and can use resistors of the order of megohms. What spreads here is the threshold voltage $V_\text{t}$. In saturation, the *active* region of a MOSFET, the drain current is $I_D = \tfrac12k(V_{GS} - V_\text{t})^2$, with $k$ in $\mathrm{A/V^2}$. A source resistor $R_S$ adds the bias line

$$
V_{GS} = V_G - R_SI_D ,
$$

and $Q$ is the intersection of line and parabola with $V_{GS} > V_\text{t}$. Take $k = 2\unit{mA/V^2}$, $V_G = 5\unit{V}$ and $R_S = 2\unit{k\Omega}$. For $V_\text{t} = 1.0$, $1.5$ and $2.0\unit{V}$ the currents are $1.41$, $1.20$ and $1.00\unit{mA}$. With $V_{GS}$ fixed at the middle value, $2.60\unit{V}$, they would be about $2.5$, $1.2$ and $0.36\unit{mA}$. The feedback works as in the bipolar case.

## Checks, mistakes and connections

- **Dimensions.** In the formula for $I_C$, a voltage is divided by a resistance; $\beta$ is a pure number.
- **Limiting case.** With $R_E = 0$ the divider formula becomes $\beta(V_\text{th} - V_{BE})/R_\text{th}$, again proportional to $\beta$. The divider alone does not stabilise the current; the emitter resistor is essential.
- **Forgetting to check the region.** The formulas assume the active region. If they give $V_{CE}$ below about $0.2\unit{V}$, or negative, the transistor is saturated and $I_C$ must be found from the load line.
- **Multiplying a data-sheet $\beta$ into the design.** Design so that the result hardly depends on it, then check with the smallest and largest values.
- **Confusing the two load lines.** Capacitors that couple a load or bypass $R_E$ change the resistance seen by the signal. The signal then moves along a steeper line through the same $Q$.

The constant $V_{BE}$ and the flat output curves are approximations: $V_{BE}$ varies by about $18\unit{mV}$ when the current doubles at room temperature, and real curves slope slightly upwards.

The value of $I_C$ at $Q$ fixes the transconductance and the resistances of the [small-signal models](small-signal-models.md), and through them the gain of [single-stage amplifiers](single-stage-amplifiers.md). Integrated circuits, where large resistors are costly, usually bias transistors with the current mirrors of [differential amplifiers](differential-amplifiers.md).
