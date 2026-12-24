---
id: biophysics/biophysics/hodgkin-huxley-model
title: "Hodgkin-Huxley model"
summary: "Model of the nerve action potential based on voltage-dependent sodium and potassium conductances."
prerequisites: [biophysics/biophysics/ion-channels]
tags: [biophysics, hodgkin-huxley, action-potential, gating-variables, voltage-clamp, cable-equation]
aliases: [modello di Hodgkin-Huxley, equazioni di Hodgkin-Huxley]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Neuronal excitability and parameter variability in the Hodgkin-Huxley model"
    author: "A. Korngreen"
    url: "https://doi.org/10.1371/journal.pcbi.1014458"
    license: "CC-BY-4.0"
    note: "The six rate functions of the 1952 paper shifted to a rest of -65 mV, maximal conductances 120, 36 and 0.3 mS/cm2, and the spread of the original data."
  - title: "Thermal block of action potentials is primarily due to voltage-dependent potassium currents: a modeling study"
    author: "M. Ganguly, M. W. Jenkins, E. D. Jansen, H. J. Chiel"
    url: "https://doi.org/10.1088/1741-2552/ab131b"
    license: "CC-BY-3.0"
    note: "Base temperature 6.3 degrees C and Q10 of 3 for all rate constants in the original model; thermal block; later refinements."
  - title: "Improved Hodgkin & Huxley-type model for action potentials in squid"
    author: "P. J. Stiles, C. G. Gray"
    url: "https://arxiv.org/abs/1908.05086"
    license: "CC-BY-4.0"
    note: "Axon radius 0.238 mm, axial resistivity 35.4 ohm cm and measured speed 21.2 m/s at 18.5 degrees C, quoted from Hodgkin and Huxley; failure of the model for maintained currents."
  - title: "The What and Where of Adding Channel Noise to the Hodgkin-Huxley Equations"
    author: "J. H. Goldwyn, E. Shea-Brown"
    url: "https://doi.org/10.1371/journal.pcbi.1002247"
    license: "CC-BY-4.0"
    note: "Gating variables as fractions of open subunits, deterministic equations as the limit of many random channels, later sodium schemes that are not products of independent gates."
---
In 1952 Alan Hodgkin and Andrew Huxley wrote down four equations that turn measurements on a squid nerve fibre into a nerve impulse. The idea is to treat a patch of membrane as an electrical circuit whose resistors change with voltage. The voltage sets how the resistors move; the resistors set how the voltage moves. Nothing in the circuit "knows" what an impulse is. It emerges, with its threshold, its fixed height and its refractory period, when the two halves are joined. The [ion channels](ion-channels.md) behind the resistors were still unseen; the model described what they had to do.

## The circuit

The lipid bilayer separates two conducting solutions, so it is a capacitor, of capacitance $C$ per unit area. Charge is conserved: a current density $I$ injected into the cell either charges the capacitor or leaks out through channels,

$$
C\,\frac{\dd V}{\dd t} = I - g_\text{Na}(V - E_\text{Na}) - g_\text{K}(V - E_\text{K}) - g_\text{L}(V - E_\text{L}) .
$$

$V$ is the potential inside minus outside. Each ionic current is a conductance per area times the distance from its reversal potential $E$, and is positive outwards. The leak $g_\text{L}$ gathers everything that does not depend on voltage.

*Dimensions.* In the customary units $C$ is in $\mathrm{\mu F/cm^2}$, $g$ in $\mathrm{mS/cm^2}$, $V$ in $\mathrm{mV}$ and $t$ in $\mathrm{ms}$. Then $\mathrm{\mu F\,mV/ms}$ and $\mathrm{mS\,mV}$ are both $\mathrm{\mu A}$, and every term is in $\mathrm{\mu A/cm^2}$.

*Limit of frozen conductances.* If the $g$'s were constant, $V$ would relax exponentially to their weighted average

$$
V_\infty = \frac{g_\text{Na}E_\text{Na} + g_\text{K}E_\text{K} + g_\text{L}E_\text{L}}{g_\text{Na} + g_\text{K} + g_\text{L}}, \qquad
\tau_V = \frac{C}{g_\text{Na} + g_\text{K} + g_\text{L}} .
$$

So $V$ always chases a target between $E_\text{K}$ and $E_\text{Na}$, and the ion with the largest conductance pulls the target towards itself. An impulse is the target jumping to sodium and then back to potassium.

## Measuring the conductances: the voltage clamp

In a free membrane everything changes at once. The **voltage clamp** cuts the loop: an amplifier injects whatever current holds $V$ at a chosen value. Then $\dd V/\dd t = 0$, no current charges the capacitor, and the injected current equals the ionic current. Repeating the experiment with most of the external sodium replaced separates the sodium part from the potassium part, and dividing by $V - E$ gives each conductance as a function of time.

After a step from rest to a less negative voltage, two things are seen. Potassium conductance rises along an S-shaped curve and stays high. Sodium conductance rises much faster and then falls by itself, although the voltage is held constant.

## Gating variables

Hodgkin and Huxley explained the curves with imaginary particles, each either in a permissive position or not. Let $n$ be the probability that one is permissive. It switches on at rate $\alpha_n(V)$ and off at rate $\beta_n(V)$, both in $\mathrm{ms^{-1}}$:

$$
\frac{\dd n}{\dd t} = \alpha_n(1-n) - \beta_n n = \frac{n_\infty - n}{\tau_n}, \qquad
n_\infty = \frac{\alpha_n}{\alpha_n + \beta_n}, \quad \tau_n = \frac{1}{\alpha_n + \beta_n}.
$$

The second form follows by collecting the terms in $n$. During a clamp step the rates are constant, and the solution is

$$
n(t) = n_\infty - (n_\infty - n_0)\,e^{-t/\tau_n}.
$$

A single exponential rises at once, without the S-shape. If a channel conducts only when four independent particles are all permissive, its open probability is $n^4$. Starting from $n_0 = 0$ this grows at first as $(\alpha_n t)^4$: flat, then steep, as observed. For sodium, three fast particles $m$ open the channel and one slow particle $h$ closes it, with the opposite voltage dependence:

$$
g_\text{K} = \bar g_\text{K}\,n^4, \qquad g_\text{Na} = \bar g_\text{Na}\,m^3h ,
$$

where $\bar g$ is the conductance with every channel open. The variables $m$ and $h$ obey the same kind of equation as $n$, each with its own rates.

The rates were fitted to the squid data. With the voltage in millivolts and rest at $-65\unit{mV}$, they are, in $\mathrm{ms^{-1}}$ at $6.3\unit{^\circ C}$:

| | $\alpha$ | $\beta$ |
|---|---|---|
| $n$ | $\dfrac{0.01\,(V+55)}{1-e^{-(V+55)/10}}$ | $0.125\,e^{-(V+65)/80}$ |
| $m$ | $\dfrac{0.1\,(V+40)}{1-e^{-(V+40)/10}}$ | $4\,e^{-(V+65)/18}$ |
| $h$ | $0.07\,e^{-(V+65)/20}$ | $\dfrac{1}{1+e^{-(V+35)/10}}$ |

The constants are $\bar g_\text{Na} = 120$, $\bar g_\text{K} = 36$ and $g_\text{L} = 0.3\unit{mS/cm^2}$; $E_\text{Na} = +50$, $E_\text{K} = -77$ and $E_\text{L} = -54.4\unit{mV}$; $C = 1\unit{\mu F/cm^2}$. The original paper counted $V$ from rest and with the opposite sign, so its formulas look different.

*Check at the singular points.* At $V = -40$ the rate $\alpha_m$ is $0/0$. Expanding the exponential, $1-e^{-x}\approx x$, gives the finite value $1\unit{ms^{-1}}$.

![Four panels. Top left, membrane as a circuit: a capacitor in parallel with a variable sodium conductance, a variable potassium conductance and a fixed leak, each in series with its battery. Top right, steady values against voltage: m and n rise with depolarisation, h falls. Bottom left, time constants against voltage: m is below 0.6 milliseconds everywhere, h and n peak at about 8.6 and 6 milliseconds. Bottom right, conductances after a voltage-clamp step from -65 to 0 mV: sodium peaks at 29 millisiemens per square centimetre after 0.6 milliseconds and falls, potassium rises later and stays near 24](../../../figures/biophysics/biophysics/hodgkin-huxley.svg)

## Worked example: rest, and a clamp step

**Rest.** At $-65\unit{mV}$ the table gives $\alpha_n = 0.0582$ and $\beta_n = 0.125$, so $n_\infty = 0.0582/0.1832 = 0.318$. In the same way $m_\infty = 0.053$ and $h_\infty = 0.596$. Hence

$$
g_\text{K} = 36(0.318)^4 = 0.367, \qquad g_\text{Na} = 120(0.0529)^3(0.596) = 0.0106\unit{mS/cm^2}.
$$

Only $1\,\%$ of the potassium channels and fewer than one sodium channel in ten thousand are open. The currents are $0.367\times12 = +4.40$ for potassium, $0.0106\times(-115) = -1.22$ for sodium and, to balance them, $-3.18\unit{\mu A/cm^2}$ for the leak. This fixes $E_\text{L} = -65 + 3.18/0.3 = -54.4\unit{mV}$: the leak potential is not an independent measurement but the value that makes $-65\unit{mV}$ a true resting state.

**Clamp to $0\unit{mV}$, after $1\unit{ms}$.** Here $\tau_m = 0.239$, $\tau_h = 1.03$, $\tau_n = 1.65\unit{ms}$, with $m_\infty = 0.974$, $h_\infty = 0.003$, $n_\infty = 0.909$. The exponential formula gives $m = 0.960$, $h = 0.227$, $n = 0.587$, so

$$
g_\text{Na} = 120(0.960)^3(0.227) = 24.1, \qquad g_\text{K} = 36(0.587)^4 = 4.3\unit{mS/cm^2}.
$$

The sodium current is $24.1\times(0-50) = -1200\unit{\mu A/cm^2}$, inwards; the potassium current is $4.3\times77 = +330$, outwards. A few milliseconds later the sign of the total has reversed. The impulse is contained in this reversal.

## Releasing the clamp

With $V$ free, the time constants decide the order of events. Near rest $\tau_m \approx 0.24\unit{ms}$, against $5.5$ for $n$ and $8.5$ for $h$. A push that depolarises the membrane therefore moves $m$ first. More sodium enters and depolarises further: positive feedback. Then $h$ falls and $n$ rises, and both bring the voltage back.

No formula gives $V(t)$; the four equations must be [integrated numerically](../../numerical-analysis/differential-equations/numerical-integration-of-odes.md). For a $0.5\unit{ms}$ pulse the threshold is $13.3\unit{\mu A/cm^2}$. Above it, a pulse $1.5$ times as strong produces a peak of $+39\unit{mV}$, an undershoot to $-76\unit{mV}$, just above $E_\text{K}$, and peak conductances of about $32$ for sodium and $12.6\unit{mS/cm^2}$ for potassium. The page on the *Action potential* shows these curves, with the threshold and the refractory periods.

A steady current gives something new. Below about $6.3\unit{\mu A/cm^2}$ the computed membrane fires at most a few impulses and falls silent. Above it, it fires for as long as the current lasts, and starts at once at about $54$ impulses per second. It cannot fire arbitrarily slowly.

## Propagation: a test with nothing left to adjust

Along an axon of radius $a$ filled with cytoplasm of resistivity $R$, current also flows lengthwise. The axial current is $-(\pi a^2/R)\,\partial V/\partial x$. What is lost per unit length crosses the membrane, whose area per unit length is $2\pi a$. Dividing by it,

$$
\frac{a}{2R}\,\frac{\partial^2V}{\partial x^2} = C\,\frac{\partial V}{\partial t} + I_\text{ion}(V, m, h, n).
$$

An impulse of constant shape and speed $\theta$ has $V = V(x - \theta t)$, so $\partial^2V/\partial x^2 = \theta^{-2}\,\partial^2V/\partial t^2$, and

$$
\frac{a}{2R\theta^2}\,\frac{\dd^2V}{\dd t^2} = C\,\frac{\dd V}{\dd t} + I_\text{ion}.
$$

The size of the axon enters only through the combination $a/(2R\theta^2)$. For a given membrane this must take one definite value, so $\theta \propto \sqrt{a/R}$: **an unmyelinated axon four times as thick conducts twice as fast.** This is an advantage of a giant axon.

Take $a = 0.238\unit{mm}$, $R = 35.4\unit{\Omega\,cm}$ and $18.5\unit{^\circ C}$. Temperature enters by multiplying all rates by $\phi = 3^{(T-6.3)/10} = 3.82$, a factor of three per ten degrees. Solving the equation on a computer for this page gives $\theta = 18.8\unit{m/s}$. The speed quoted from the experiment is $21.2\unit{m/s}$. Every constant came from clamped, motionless patches, and the model predicts the speed of a travelling impulse to within about $11\,\%$. With a quarter of the radius the same program gives $9.4\unit{m/s}$, half as much, as the scaling law demands.

## Common mistakes and limits

- **"The model explains how channels open."** It describes it. The particles were a guess that fitted the curves. Potassium channels do have four subunits, but later sodium schemes, in which inactivation is coupled to opening, cannot be written as a product of independent gates.
- **"$m^3h$ is the conductance of a channel."** It is the *fraction* of channels open. One channel is open or shut; the smooth equations are the limit of very many.
- **"The sodium that enters just charges the membrane."** The computed inflow at $6.3\unit{^\circ C}$ is $1.4\unit{\mu C/cm^2}$, some $13$ times the minimum $C\,\Delta V$, because potassium leaves at the same time. At $18.5\unit{^\circ C}$ the overlap is shorter and the ratio is $4$.
- **"The parameters are constants of nature."** They are fits to scattered data from a few axons, and values differ slightly between texts (for example $C = 0.91$).
- **It is a model of one axon.** Real squid axons under a maintained current often do not fire repeatedly as the equations do. Other neurons need further channels, though usually in the same mathematical form.
- **Concentrations are fixed.** There is no pump and no accumulation of ions, so the model cannot describe long activity or lack of energy.

## Where this leads

The *Action potential* uses the solutions to explain threshold and refractoriness, and *Axonal conduction and myelination* asks how evolution gained speed without giant axons. The same recipe, a capacitor with voltage-dependent conductances, describes the heart's pacemaker in *Cardiac conduction and pacemaking*.
