---
id: electrical-engineering/electrical-machines/power-transformers
title: Power transformers
summary: "From the ideal transformer to its equivalent circuit, with open-circuit and short-circuit tests, voltage regulation and efficiency."
prerequisites: [electrical-engineering/electrical-machines/magnetic-circuits, electromagnetism/induction/self-and-mutual-inductance, electromagnetism/circuits/impedance]
tags: [transformers, equivalent-circuit, voltage-regulation, efficiency]
aliases: [trasformatore di potenza, trasformatore monofase, circuito equivalente del trasformatore]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Transformer
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Transformer
    license: CC-BY-SA-4.0
    note: "Checked: ideal turns ratio, elements of the equivalent circuit, referring by the turns ratio squared, hysteresis and eddy-current core losses."
---

Two coils share an iron core. An alternating voltage on the first makes an alternating flux, and the same flux induces a voltage in the second. If the second coil has a tenth of the turns, it gives about a tenth of the voltage and can supply about ten times the current. A **transformer** thus exchanges voltage for current at nearly constant power, with no moving parts and no electrical contact between the two sides. Grids use it to carry power at high voltage, where a given power needs less current and so loses less in the lines. A real transformer is close to ideal, and the engineering lies in describing the small difference.

## The ideal transformer

Let the primary have $N_1$ turns and the secondary $N_2$. Suppose for now that the windings have no resistance, that all the flux $\Phi$ links every turn, and that the core has zero reluctance and no losses. [Faraday's law](../../electromagnetism/induction/faradays-law.md) gives, with suitable reference directions, $v_1 = N_1\,\dd\Phi/\dd t$ and $v_2 = N_2\,\dd\Phi/\dd t$. Dividing,

$$
\frac{v_1}{v_2} = \frac{N_1}{N_2} \equiv a ,
$$

where $a$ is the **turns ratio**. Take $i_1$ entering the primary and $i_2$ leaving the secondary towards the load. The secondary then opposes the primary around the [magnetic circuit](magnetic-circuits.md). With zero reluctance the net magnetomotive force must vanish:

$$
N_1i_1 - N_2i_2 = 0 \quad\Rightarrow\quad i_1 = \frac{i_2}{a} .
$$

Hence $v_1i_1 = v_2i_2$: power in equals power out at every instant. A load [impedance](../../electromagnetism/circuits/impedance.md) $Z = V_2/I_2$ on the secondary is seen from the primary as

$$
\frac{V_1}{I_1} = \frac{aV_2}{I_2/a} = a^2Z .
$$

Moving an impedance across the transformer in this way is called **referring** it to the other side.

The flux is set by the voltage. For $\Phi = \hat\Phi\sin\omega t$ the induced voltage has peak $\omega N\hat\Phi$. Its root-mean-square value, with $\omega = 2\pi f$, is

$$
E = \frac{2\pi f N\hat\Phi}{\sqrt2} = 4.44\,f N\hat\Phi .
$$

From here on capital $V$, $I$ and $E$ are rms values or phasors, and $\mathrm j$ is the imaginary unit. The formula explains why a transformer must not be fed at rated voltage and a much lower frequency: the flux would rise and the core would saturate.

## From ideal to real: the equivalent circuit

Remove the ideal assumptions one at a time.

1. **Winding resistance.** The copper adds $R_1$ and $R_2$ in series.
2. **Leakage flux.** A little of the flux of each winding closes through the air without linking the other. It induces a voltage proportional to that winding's own current, which is a series reactance: $X_1$ and $X_2$.
3. **Finite reluctance.** The core needs a net magnetomotive force $N_1i_1 - N_2i_2 = \mathcal R\,\Phi$. Dividing by $N_1$ gives $i_1 = i_2/a + i_m$, with $i_m = \mathcal R\Phi/N_1$. The **magnetising current** $i_m$ is proportional to the flux, so it lags the induced voltage by $90^\circ$. It is the current in a reactance $X_m = \omega N_1^2/\mathcal R$ across the primary voltage $E_1$.
4. **Iron losses.** Hysteresis and eddy currents take a power that depends mainly on the flux, hence on $E_1$. A resistance $R_c$ in parallel with $X_m$ represents it.

An ideal transformer remains between $E_1$ and $E_2 = E_1/a$. To remove it, write the secondary equation $E_2 = V_2 + (R_2 + \mathrm jX_2)I_2$ and multiply by $a$:

$$
E_1 = aV_2 + a^2(R_2 + \mathrm jX_2)\,\frac{I_2}{a} .
$$

The secondary has become a branch in the primary circuit, with voltage $aV_2$, current $I_2/a$ and impedance $a^2(R_2 + \mathrm jX_2)$.

![Equivalent circuit referred to the primary. The secondary series elements carry the load current $I_2/a$, and the primary ones carry $I_1 = I_2/a + I_0$. The parallel branch carries $I_0$, close to the no-load current, which magnetises the core and supplies its losses.](../../../figures/electrical-engineering/electrical-machines/transformer-equivalent-circuit.svg)

In a power transformer $I_0$ is a small fraction of the rated current. The parallel branch can then be moved to the input terminals with little error, and the series elements merge into $R_\text{eq} = R_1 + a^2R_2$ and $X_\text{eq} = X_1 + a^2X_2$.

## Two tests that give the parameters

The four parameters of the simplified circuit come from two measurements of voltage, current and active power. Neither needs a load of rated power.

Take a single-phase transformer rated $20\unit{kVA}$, $2400/240\unit{V}$, $50\unit{Hz}$, so $a = 10$. The rated currents are $8.33\unit{A}$ and $83.3\unit{A}$.

**Open-circuit test.** One winding is left open and the other is fed at rated voltage. Only $I_0$ flows, so copper losses are negligible and the wattmeter reads the iron loss. Measured from the low-voltage side: $240\unit{V}$, $1.50\unit{A}$, $120\unit{W}$. Then

$$
R_c = \frac{240^2}{120} = 480\unit{\Omega}, \qquad I_c = \frac{240}{480} = 0.50\unit{A},
$$

$$
I_m = \sqrt{1.50^2 - 0.50^2} = 1.41\unit{A}, \qquad X_m = \frac{240}{1.414} = 170\unit{\Omega} .
$$

Referred to the high-voltage side, both are multiplied by $a^2 = 100$: $48\unit{k\Omega}$ and $17\unit{k\Omega}$.

**Short-circuit test.** One winding is shorted and the other is fed at a low voltage, raised until rated current flows. The flux is so small that iron losses are negligible, and the wattmeter reads the copper loss. Measured from the high-voltage side: $96\unit{V}$, $8.33\unit{A}$, $300\unit{W}$. Then

$$
|Z_\text{eq}| = \frac{96}{8.333} = 11.52\unit{\Omega}, \qquad R_\text{eq} = \frac{300}{8.333^2} = 4.32\unit{\Omega},
$$

$$
X_\text{eq} = \sqrt{11.52^2 - 4.32^2} = 10.68\unit{\Omega} .
$$

The test voltage is 4% of the rated $2400\unit{V}$. This percentage is the **short-circuit impedance** of the transformer. It also says that a short circuit at full voltage would drive $1/0.04 = 25$ times the rated current.

## Voltage regulation

The load current causes a voltage drop in $R_\text{eq} + \mathrm jX_\text{eq}$, so the secondary voltage changes with load. **Voltage regulation** is defined here as the change from full load to no load, with the input adjusted to give rated voltage at full load and then held fixed, divided by the full-load voltage.

Work on the primary side. Let $V = aV_2$ be the phase reference and let the load current $I = I_2/a$ lag it by $\varphi$, so $I(\cos\varphi - \mathrm j\sin\varphi)$. The input voltage is

$$
V_1 = V + I(R_\text{eq}\cos\varphi + X_\text{eq}\sin\varphi) + \mathrm jI(X_\text{eq}\cos\varphi - R_\text{eq}\sin\varphi) .
$$

When the drops are small, the imaginary part, at right angles to $V$, hardly changes the length. Therefore

$$
\frac{|V_1| - V}{V} \approx \frac{I(R_\text{eq}\cos\varphi + X_\text{eq}\sin\varphi)}{V} .
$$

At rated current and $\cos\varphi = 0.8$ lagging, the bracket gives $8.333\,(4.32\cdot0.8 + 10.68\cdot0.6) = 82.2\unit{V}$, a regulation of 3.42%. Keeping the imaginary part, $49.6\unit{V}$, gives $|V_1| = 2482.7\unit{V}$ and 3.45%. With $\cos\varphi = 0.8$ *leading*, $\sin\varphi$ is negative and the exact result is $-0.95\%$: the output voltage is higher at full load than at no load.

## Efficiency

Let $x$ be the load as a fraction of rated current, $S$ the rated apparent power, $P_0$ the iron loss and $P_\text{sc}$ the copper loss at rated current. At nearly constant voltage the iron loss is fixed, while the copper loss grows as $x^2$:

$$
\eta = \frac{xS\cos\varphi}{xS\cos\varphi + P_0 + x^2P_\text{sc}} .
$$

Divide top and bottom by $x$. The efficiency is greatest when $P_0/x + xP_\text{sc}$ is least, where its derivative $-P_0/x^2 + P_\text{sc}$ is zero. That is, $x^2P_\text{sc} = P_0$: **copper loss equals iron loss**. In the example $x = \sqrt{120/300} = 0.63$. At full load with $\cos\varphi = 0.8$ the output is $16\unit{kW}$, the losses are $420\unit{W}$, and $\eta = 97.4\%$. At a tenth of the load it is 92.9%, because the iron loss is still there.

![Example transformer. Left: iron (core) loss is constant and copper loss grows with the square of the load; they are equal at 0.63 of rated current. Right: efficiency for two power factors; both peaks, marked by dots, lie at that load.](../../../figures/electrical-engineering/electrical-machines/transformer-losses-and-efficiency.svg)

## Checks, limits and common mistakes

- **Limiting case.** With $R_1, R_2, X_1, X_2 \to 0$ and $R_c, X_m \to \infty$ the circuit reduces to $V_1 = aV_2$ and $I_1 = I_2/a$, the ideal transformer.
- **Dimensions.** The product $f\hat\Phi$ has units $\mathrm{Wb/s} = \mathrm{V}$.
- **Direct current.** A steady voltage gives no steady flux change and no steady secondary voltage. The primary current is then limited only by the resistances in its circuit, and can be destructive.
- **Referring the wrong way.** Impedances grow by $a^2$ towards the side with more turns and shrink towards the other. A quick check is that power, such as $I^2R$, must not change.
- **Load and flux.** The flux does not grow in proportion to the load current. The extra primary current cancels the secondary magnetomotive force, and the flux stays close to the value set by the voltage.
- **Limits of the model.** $X_m$ is treated as constant, though iron saturates and the real magnetising current is not sinusoidal. The circuit describes steady state near rated frequency. It does not cover the inrush current at switch-on or fast surges, where winding capacitance matters.

## Connections

The coupled-coil description in [self and mutual inductance](../../electromagnetism/induction/self-and-mutual-inductance.md) is equivalent to this circuit without iron losses. Three-phase units serve the systems of [three-phase circuits](../circuit-analysis/three-phase-circuits.md). The series impedance limits the currents studied in [faults and protection](../power-systems/faults-and-protection.md), and an [induction motor](induction-motors.md) has a very similar equivalent circuit, with a rotating secondary.
