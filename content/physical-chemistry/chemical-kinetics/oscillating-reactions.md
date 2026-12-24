---
id: physical-chemistry/chemical-kinetics/oscillating-reactions
title: "Oscillating reactions"
summary: "Autocatalysis and feedback in reactions far from equilibrium, the Lotka-Volterra and Brusselator models and the Belousov-Zhabotinsky reaction."
prerequisites: [physical-chemistry/chemical-kinetics/steady-state-approximation]
tags: [chemical-kinetics, oscillating-reactions, autocatalysis, nonlinear-dynamics, far-from-equilibrium]
aliases: [reazioni oscillanti, reazione di Belousov-Zhabotinskij]
references:
  - title: "Belousov–Zhabotinsky reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Belousov%E2%80%93Zhabotinsky_reaction"
    license: "CC-BY-SA-4.0"
    note: "Belousov 1951, publication in 1959, Zhabotinsky 1961, Prague 1968; Ce(IV)/Ce(III) colour change, overall equation, about 18 steps, rings and spirals, excitability."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most reactions run one way and stop. Reactants fall, products rise, intermediates come and go once. A few mixtures behave otherwise: a stirred solution turns yellow, then colourless, then yellow again, every minute or so, with the regularity of a clock. When Boris Belousov found such a mixture in 1951, two journals refused his report, because he could not explain it to the satisfaction of the editors. A reaction that goes back and forth seemed to break the second law.

It does not. Think of water dripping from a tap: the water always goes down, yet the drops come in a rhythm. In an oscillating reaction the reactants are always turned into products, and the Gibbs energy always falls. What oscillates is the concentration of *intermediates*, driven by the downhill reaction. The rhythm needs an intermediate that speeds up its own formation, and a second process that, with a delay, shuts it down.

## What is needed

**Distance from equilibrium.** Near equilibrium a mixture relaxes without oscillating around the equilibrium composition. In a closed vessel oscillations are therefore a passing phase, which lasts while enough reactants remain. They continue indefinitely only in an open system, such as a stirred tank with inflow and outflow.

**Feedback that is not linear.** In **autocatalysis** a species promotes its own formation, as in $\mathrm{A + X \rightarrow 2X}$, whose rate $k[\mathrm{A}][\mathrm{X}]$ grows with the product. By itself this gives an explosive start and then exhaustion of $\mathrm{A}$.

**At least two variables.** If all but one concentration were fixed, its equation would be $\dd[\mathrm{X}]/\dd t = F([\mathrm{X}])$, with one definite direction of change at each value of $[\mathrm{X}]$. To oscillate, $[\mathrm{X}]$ must pass the same value going up and going down, so another variable must tell the two apart.

The [steady-state approximation](steady-state-approximation.md) assumes that intermediates settle to a slowly moving value. Here a steady state exists too, but the system leaves it.

## The Lotka-Volterra model

Alfred Lotka studied this scheme as an imagined chemical reaction; Vito Volterra used the same equations for predators and prey:

$$
\mathrm{A + X} \overset{k_1}{\longrightarrow} \mathrm{2X},\qquad \mathrm{X + Y} \overset{k_2}{\longrightarrow} \mathrm{2Y},\qquad \mathrm{Y} \overset{k_3}{\longrightarrow} \mathrm{P}
$$

With $[\mathrm{A}]$ held constant, and $X$, $Y$ for the concentrations of the intermediates,

$$
\frac{\dd X}{\dd t} = X(k_1[\mathrm{A}]-k_2Y),\qquad \frac{\dd Y}{\dd t} = Y(k_2X-k_3)
$$

$X$ multiplies until $Y$, which feeds on it, becomes abundant; then $X$ collapses, $Y$ starves, and $X$ recovers. The two concentrations oscillate out of step. The quantity

$$
V = k_2X-k_3\ln X+k_2Y-k_1[\mathrm{A}]\ln Y
$$

(with $X$ and $Y$ in units of $1\unit{mol/L}$ inside the logarithms) stays constant. Differentiating,

$$
\frac{\dd V}{\dd t} = (k_2X-k_3)(k_1[\mathrm{A}]-k_2Y)+(k_2Y-k_1[\mathrm{A}])(k_2X-k_3) = 0
$$

So each starting point has its own closed orbit in the $X$, $Y$ plane, and this is the weakness of the model. Any disturbance moves the system to another orbit, with another amplitude, for good. A real chemical oscillator returns to its own amplitude after being disturbed.

## The Brusselator

Ilya Prigogine and his group in Brussels proposed a scheme that has this property:

$$
\mathrm{A} \overset{k_1}{\longrightarrow} \mathrm{X},\qquad
\mathrm{B + X} \overset{k_2}{\longrightarrow} \mathrm{Y + D},\qquad
\mathrm{2X + Y} \overset{k_3}{\longrightarrow} \mathrm{3X},\qquad
\mathrm{X} \overset{k_4}{\longrightarrow} \mathrm{E}
$$

$\mathrm{A}$ and $\mathrm{B}$ are kept constant, $\mathrm{D}$ and $\mathrm{E}$ are removed. The third step is autocatalytic. The rate equations are

$$
\frac{\dd X}{\dd t} = k_1[\mathrm{A}]-k_2[\mathrm{B}]X+k_3X^2Y-k_4X,\qquad
\frac{\dd Y}{\dd t} = k_2[\mathrm{B}]X-k_3X^2Y
$$

Measure time in units of $1/k_4$ and concentrations in units of $\sqrt{k_4/k_3}$: $\tau = k_4t$, $x = X\sqrt{k_3/k_4}$, $y = Y\sqrt{k_3/k_4}$. Only two pure numbers are left,

$$
a = \frac{k_1[\mathrm{A}]}{k_4}\sqrt{\frac{k_3}{k_4}},\qquad b = \frac{k_2[\mathrm{B}]}{k_4}
$$

$$
\frac{\dd x}{\dd\tau} = a-(b+1)x+x^2y,\qquad \frac{\dd y}{\dd\tau} = bx-x^2y
$$

(Units: $k_3$ is third order, $\mathrm{L^2\,mol^{-2}\,s^{-1}}$, so $\sqrt{k_4/k_3}$ is in $\mathrm{mol/L}$.)

**Steady state.** The second equation gives $xy = b$; adding the two gives $a-x = 0$. So $x_0 = a$ and $y_0 = b/a$.

**Is it stable?** Put $x = a+\xi$ and $y = b/a+\eta$ and keep terms of first order in the small deviations. The product $x^2y$ becomes $ab+2b\xi+a^2\eta$, and

$$
\frac{\dd\xi}{\dd\tau} = (b-1)\xi+a^2\eta,\qquad \frac{\dd\eta}{\dd\tau} = -b\xi-a^2\eta
$$

Solutions proportional to $e^{\lambda\tau}$ require $(b-1-\lambda)(-a^2-\lambda)+a^2b = 0$, that is

$$
\lambda^2-(b-1-a^2)\lambda+a^2 = 0
$$

The product of the roots, $a^2$, is positive, so the two real parts have the same sign, that of the sum $b-1-a^2$. The steady state is stable if

$$
b < 1+a^2
$$

and unstable above. At the threshold $\lambda = \pm ia$: small oscillations with period $2\pi/a$ in units of $\tau$. The change from a steady state to an oscillation when a parameter crosses such a value is a *Hopf* [bifurcation](../../mechanics/nonlinear-dynamics-and-chaos/bifurcations.md).

![Brusselator with a = 1 and b = 3, from numerical integration. Left: x (solid) rises in sharp spikes and y (dashed) builds up slowly and collapses at each spike. Right: in the plane of x and y, a start near the steady state (open circle, dashed) spirals outwards and a distant start (dotted) moves inwards; both reach the same closed curve, the limit cycle.](../../../figures/physical-chemistry/chemical-kinetics/brusselator-limit-cycle.svg)

## Worked example

Take $a = 1$, so the threshold is $b = 2$. The equations, integrated numerically until the transient had died out, give:

| $b$ | behaviour | range of $x$ | period in $\tau$ |
|---|---|---|---|
| $1.5$ | steady | $1$ | – |
| $2.1$ | small oscillation | $0.71$ to $1.47$ | $6.32$ |
| $3.0$ | sharp spikes | $0.37$ to $3.75$ | $7.16$ |

Just above the threshold the period is close to the predicted $2\pi = 6.28$. For $b = 3$, starts at $(0.5, 0.5)$, $(4, 1)$ and $(1.01, 3)$ all end with the same range and period: the oscillation has forgotten how it began. Such an isolated attracting orbit is a [limit cycle](../../mechanics/nonlinear-dynamics-and-chaos/limit-cycles.md). To return to seconds, divide by $k_4$: with $k_4 = 0.10\unit{s^{-1}}$ the period is $7.16/0.10 = 72\unit{s}$.

The figure shows the mechanism. While $x$ is low, $y$ accumulates. When there is enough of it, the autocatalytic step runs away: $x$ shoots up and consumes $y$. With $y$ gone, $x$ decays, and the wait begins again.

## The Belousov-Zhabotinsky reaction

In the classic version, malonic acid is oxidised by bromate in acid solution with a cerium salt as catalyst. The overall change goes one way:

$$
\mathrm{3CH_2(COOH)_2 + 4BrO_3^- \rightarrow 4Br^- + 9CO_2 + 6H_2O}
$$

The colour follows the catalyst, which alternates between yellow $\mathrm{Ce^{4+}}$ and colourless $\mathrm{Ce^{3+}}$. The full mechanism has about 18 steps, but its logic is that of the models.

1. **Waiting.** Bromide ion is present and removes bromous acid, $\mathrm{HBrO_2}$, as fast as it forms. Cerium stays as $\mathrm{Ce^{3+}}$. Bromide is slowly used up.
2. **Ignition.** Below a critical concentration of bromide, $\mathrm{HBrO_2}$ reacts mostly with bromate, and one molecule gives two:

$$
\mathrm{BrO_3^- + HBrO_2 + 2Ce^{3+} + 3H^+ \rightarrow 2HBrO_2 + 2Ce^{4+} + H_2O}
$$

3. **Reset.** The $\mathrm{Ce^{4+}}$ oxidises malonic acid and its brominated products, returns to $\mathrm{Ce^{3+}}$ and sets bromide free, which stops the autocatalysis.

The autocatalytic species is $\mathrm{HBrO_2}$; the delayed brake is bromide. A reduced model of this mechanism with three variables is called the **Oregonator**.

Without stirring, a local ignition sets off its neighbours by diffusion, and coloured rings and spirals travel through a thin layer. A ring leaves behind a zone that must recover before it can fire again, so two colliding waves cancel instead of passing through each other. The behaviour resembles that of waves in nerve and heart tissue, which are excitable in the same sense.

## Common mistakes and limits

- **"The reaction goes back and forth."** The overall reaction never reverses. Intermediates and the state of the catalyst oscillate.
- **"It passes through equilibrium at each cycle."** A chemical equilibrium is approached, not crossed; equilibrium comes only when the reactants are spent.
- **Taking the Brusselator as a real mechanism.** Its termolecular step is a mathematical device. The model shows what is sufficient, not what happens in the flask.
- **"Every autocatalytic reaction oscillates."** For $b<1+a^2$ the Brusselator is autocatalytic and perfectly steady.
- **Ignoring depletion.** The models keep $[\mathrm{A}]$ and $[\mathrm{B}]$ fixed. In a closed vessel these drift, the period changes slowly, and the oscillations end when a threshold is crossed again.

## Connections

The page uses the kinetics of [reactive intermediates](steady-state-approximation.md) and shows how their steady state can lose stability; the mathematical tools are those of [phase space](../../mechanics/nonlinear-dynamics-and-chaos/phase-space.md) and limit cycles. Growth through self-reproduction is the milder relative of the branching in *chain reactions*. Biology makes wide use of the same principle, from the pulses of *glycolysis* to the daily clock of cells, and more variables allow chemical *chaos*.
