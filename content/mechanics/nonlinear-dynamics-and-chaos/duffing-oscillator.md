---
id: mechanics/nonlinear-dynamics-and-chaos/duffing-oscillator
title: "Duffing oscillator"
summary: "The driven oscillator with a cubic restoring force: hysteresis, jumps and chaos."
prerequisites: [mechanics/oscillations/anharmonic-oscillations, mechanics/oscillations/driven-oscillator, mechanics/nonlinear-dynamics-and-chaos/poincare-sections]
tags: [chaos, oscillations, nonlinear]
aliases: [oscillatore di Duffing]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Push a child's swing gently and the response is simple: tune the pushes to the natural rhythm and the amplitude peaks. A real spring or pendulum is not quite so simple, because its stiffness changes as it is stretched, so its natural rhythm depends on how far it is already swinging. The **Duffing oscillator is a driven, damped oscillator whose restoring force has a cubic term**, the smallest addition that captures this. It is enough to make the resonance curve lean over, to give two different steady responses to the same push, and, when the force has two wells, to produce chaos. The picture to keep in mind is a resonance peak bent by the wind until it folds over itself.

## The equation

$$
\ddot x + \gamma\dot x + \alpha x + \beta x^3 = F\cos\omega t
$$

Here $x$ is the displacement in metres, $\gamma$ the damping rate in $\mathrm{s^{-1}}$, $\alpha$ the linear stiffness per unit mass in $\mathrm{s^{-2}}$, $\beta$ the cubic stiffness per unit mass in $\mathrm{m^{-2}\,s^{-2}}$, $F$ the driving force per unit mass in $\mathrm{m/s^2}$ and $\omega$ its angular frequency. The potential energy per unit mass is $U = \tfrac12\alpha x^2 + \tfrac14\beta x^4$. Three cases matter:

- $\alpha > 0$, $\beta > 0$: a **hardening** spring, stiffer at large amplitude;
- $\alpha > 0$, $\beta < 0$: a **softening** spring, such as a [pendulum](../oscillations/large-amplitude-pendulum.md);
- $\alpha < 0$, $\beta > 0$: a **double well**. The origin is a hilltop, and there are two stable equilibria at $x = \pm\sqrt{-\alpha/\beta}$.

The state needs three numbers, $x$, $\dot x$ and the phase of the drive, so the [phase space](phase-space.md) is three-dimensional. That is the minimum for chaos in a flow.

## The steady response

Take $\alpha = \omega_0^2 > 0$, weak damping and a weak drive, and look for a motion at the driving frequency, $x = A\cos\theta$ with $\theta = \omega t - \delta$. The cube contains two frequencies,

$$
\cos^3\theta = \tfrac34\cos\theta + \tfrac14\cos3\theta .
$$

Keep only the part at $\omega$; the third harmonic is far from resonance and stays small. This is the method of **harmonic balance**. Write the drive as $F\cos(\theta + \delta) = F\cos\delta\cos\theta - F\sin\delta\sin\theta$ and compare coefficients:

$$
\left(\omega_0^2 - \omega^2 + \tfrac34\beta A^2\right)A = F\cos\delta, \qquad \gamma\omega A = F\sin\delta .
$$

Squaring and adding removes the phase:

$$
A^2\left[\left(\omega_0^2 - \omega^2 + \tfrac34\beta A^2\right)^2 + \gamma^2\omega^2\right] = F^2 .
$$

With $\beta = 0$ this is the ordinary curve of the [driven oscillator](../oscillations/driven-oscillator.md). With $F = \gamma = 0$ it gives the free oscillations, $\omega^2 = \omega_0^2 + \tfrac34\beta A^2$, or for small amplitude

$$
\omega(A)\approx\omega_0 + \frac{3\beta A^2}{8\omega_0},
$$

as found for [anharmonic oscillations](../oscillations/anharmonic-oscillations.md), where the cubic coefficient is called $\alpha$. This line is the backbone of the resonance curve. The curve is built around it, so it leans to higher frequencies when $\beta > 0$ and to lower ones when $\beta < 0$.

## The fold, jumps and hysteresis

For a given $\omega$ the response equation is a cubic in $A^2$, so it can have one or three positive solutions. When there are three, the middle one is unstable and never seen.

![Amplitude of a hardening Duffing oscillator against driving frequency, for $\gamma = 0.08$, $\beta = 0.12$ and $\omega_0 = 1$. The lower curve, for the weak drive $F = 0.05$, is an ordinary peak. The upper one, for $F = 0.3$, leans over so far that three amplitudes are possible between 1.17 and 1.32.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/duffing-resonance.svg)

Sweep the frequency slowly upwards along the upper curve. The amplitude climbs along the ridge until the ridge ends, and then **jumps down**. Sweep back and it stays low, passes below the place where it fell, and jumps up only where the lower branch ends. The state depends on history: this is **hysteresis**, and each jump is a saddle-node [bifurcation](bifurcations.md).

How strong must the drive be? Near resonance put $\omega = \omega_0 + \Delta$, $y = A^2$ and $\kappa = 3\beta/(8\omega_0)$. The response equation becomes $F^2 = y\,\omega_0^2\left[4(\Delta - \kappa y)^2 + \gamma^2\right]$. A fold needs $\partial(F^2)/\partial y = 0$ at fixed $\Delta$, that is

$$
3\kappa^2y^2 - 4\Delta\kappa y + \Delta^2 + \tfrac14\gamma^2 = 0 .
$$

Real roots require $\Delta^2\ge\tfrac34\gamma^2$. At the threshold $\Delta = \tfrac{\sqrt3}{2}\gamma$ and $\kappa y = \tfrac23\Delta = \gamma/\sqrt3$. Inserting these into the expression for $F^2$ gives the critical drive

$$
F_\text{c}^2 = \frac{32\,\gamma^3\omega_0^3}{9\sqrt3\,\beta} \qquad (\beta > 0).
$$

## Worked example: predicting the jumps

Use the values of the figure, in units where $\omega_0 = 1$: $\gamma = 0.08$ and $\beta = 0.12$.

**Threshold.** $F_\text{c}^2 = 32\times0.08^3/(9\sqrt3\times0.12) = 0.00876$, so $F_\text{c} = 0.094$. The drive $F = 0.05$ lies below it and gives a single-valued peak; $F = 0.3$ lies well above and gives a fold. (Solving the full cubic without the near-resonance approximation puts the threshold at $0.104$: the formula is good to about ten per cent here.)

**Three states.** For $F = 0.3$ and $\omega = 1.25$ the cubic has the solutions $A = 0.55$, $2.31$ and $2.62$. The first and last are stable.

**Jumps.** Three solutions exist for $1.167 < \omega < 1.317$, so the amplitude should fall near $1.317$ on the way up and rise near $1.167$ on the way down.

**Test.** Integrating the full equation and changing $\omega$ in small steps, the amplitude was $2.88$ at $\omega = 1.31$ and $0.41$ at $1.32$. Coming back, it was $1.06$ at $1.17$ and $2.24$ at $1.16$. Harmonic balance gets both jumps right.

## Two wells and chaos

Now let $\alpha = -1$, $\beta = 1$, $\gamma = 0.3$, $\omega = 1.2$, so that the wells lie at $x = \pm1$. A weak drive makes the particle oscillate in one of them. As $F$ grows, the motion repeats only after two drive periods (seen at $F = 0.28$), then after four ($F = 0.29$), a period-doubling cascade like that of the [logistic map](logistic-map.md). At $F = 0.5$ the particle crosses the central hill again and again, and the sequence of wells it visits has no pattern.

![Double-well Duffing oscillator. Left: at $F = 0.2$ the motion is periodic within one well; at $F = 0.5$ it hops between the wells (dotted lines) without repeating. Right: position and velocity recorded once per drive period. The chaotic motion builds up a folded, layered set, while the periodic one always returns to the same point, the diamond.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/duffing-double-well.svg)

Recording the state once per drive period gives a [Poincaré section](poincare-sections.md). The chaotic motion fills a fractal set, a [strange attractor](strange-attractors.md). A numerical estimate of its largest [Lyapunov exponent](lyapunov-exponents.md) is about $0.1$ per unit time, positive as chaos demands. More drive does not always mean more disorder: at $F = 0.37$ a motion of period five appears, and at $F = 0.65$ one of period two.

Melnikov's method, quoted here without derivation, estimates when trajectories near the hilltop first become tangled: $F > \dfrac{4\gamma\cosh(\pi\omega/2)}{3\sqrt2\,\pi\omega}$ for $\alpha = -1$, $\beta = 1$. This gives $0.25$ here. It is a warning rather than a guarantee, since the final motion may still be periodic just above it.

## Checks and common mistakes

- **Dimensions.** $\beta A^2$ has units $\mathrm{s^{-2}}$, like $\omega^2$. In $F_\text{c}^2$, $\gamma^3\omega_0^3/\beta$ has units $\mathrm{s^{-6}}\,\mathrm{m^2\,s^2} = (\mathrm{m/s^2})^2$, as it should.
- **Limit.** As $\beta\to0$, $F_\text{c}\to\infty$: a linear oscillator never folds.
- **Superposition fails.** Doubling $F$ does not double $A$, and one cannot add the responses to two drives.
- **Using the amplitude formula in the double well.** It assumes small oscillations about $x = 0$, which is a hilltop when $\alpha < 0$.
- **Expecting the unstable branch in a sweep.** It separates the two outcomes but is not an outcome itself.

## Connections

The equation joins the [driven oscillator](../oscillations/driven-oscillator.md) to [anharmonic motion](../oscillations/anharmonic-oscillations.md). Its best-known laboratory version is the flexible steel beam above two magnets studied by Moon and Holmes in 1979, a double well that can be shaken into chaos. Micromechanical resonators driven hard show the bent peak and its jumps directly. The [Lorenz system](lorenz-system.md) reaches chaos with no periodic drive at all.
