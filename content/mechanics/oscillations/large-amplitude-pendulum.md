---
id: mechanics/oscillations/large-amplitude-pendulum
title: "Large-amplitude pendulum"
summary: "Exact period of the pendulum via elliptic integrals and its expansion in the amplitude."
prerequisites: [mechanics/oscillations/simple-pendulum, differential-equations/special-functions/elliptic-integrals-and-functions]
tags: [oscillations, pendulum, nonlinear, elliptic-integrals]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Period is approximately independent of amplitude, if the amplitude is small.\"."
aliases: [pendolo a grandi oscillazioni, pendolo semplice a grandi ampiezze]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The period of a [simple pendulum](simple-pendulum.md) is said not to depend on how wide it swings. That is true only for small swings. The pull of gravity along the arc grows as $\sin\theta$, more slowly than the angle itself, so at large angles the restoring force is weaker than a spring's would be and the bob takes longer to come back. At $90^\circ$ the period is already $18\,\%$ longer. Near $180^\circ$ the pendulum almost balances upside down and the period grows without limit. This is one of the few nonlinear oscillators that can be solved exactly, which makes it the standard test for approximate methods.

## The period from energy conservation

A mass $m$ on a rigid light rod of length $L$ obeys $\ddot\theta = -\omega_0^2\sin\theta$, where $\theta$ is the angle from the downward vertical, in radians, and $\omega_0 = \sqrt{g/L}$, in $\mathrm{rad/s}$, is the angular frequency of small swings. (A string would go slack above $90^\circ$.) Release it from rest at the amplitude $\theta_0$. Its speed is $L\dot\theta$ and it has fallen by $L(\cos\theta - \cos\theta_0)$, so

$$
\tfrac12L^2\dot\theta^2 = gL(\cos\theta - \cos\theta_0) \quad\Longrightarrow\quad \dot\theta = \pm\,\omega_0\sqrt{2(\cos\theta - \cos\theta_0)} .
$$

The time to cross a small interval $\dd\theta$ is $\dd\theta/\dot\theta$. By symmetry the whole period is four times the passage from $0$ to $\theta_0$:

$$
T = \frac4{\omega_0}\int_0^{\theta_0}\frac{\dd\theta}{\sqrt{2(\cos\theta - \cos\theta_0)}} .
$$

The integrand becomes infinite at $\theta_0$, where the pendulum stops, although the integral is finite. A change of variable removes the difficulty.

## Reduction to an elliptic integral

Use $\cos\theta = 1 - 2\sin^2(\theta/2)$ and define $k = \sin(\theta_0/2)$, a number between $0$ and $1$. Then

$$
2(\cos\theta - \cos\theta_0) = 4\left(k^2 - \sin^2\tfrac\theta2\right) .
$$

As $\theta$ goes from $0$ to $\theta_0$, $\sin(\theta/2)$ goes from $0$ to $k$, so define $\psi$ by $\sin(\theta/2) = k\sin\psi$, with $\psi$ running from $0$ to $\pi/2$. The square root becomes $2k\cos\psi$. Differentiating the substitution,

$$
\tfrac12\cos\tfrac\theta2\,\dd\theta = k\cos\psi\,\dd\psi \quad\Longrightarrow\quad \dd\theta = \frac{2k\cos\psi\,\dd\psi}{\sqrt{1 - k^2\sin^2\psi}} .
$$

The factors $2k\cos\psi$ cancel, and the infinity with them:

$$
T = \frac4{\omega_0}\int_0^{\pi/2}\frac{\dd\psi}{\sqrt{1 - k^2\sin^2\psi}} = \frac4{\omega_0}K(k) = \frac2\pi K\!\left(\sin\frac{\theta_0}2\right)T_0 ,
$$

where $T_0 = 2\pi/\omega_0$ is the small-swing period and $K$ the complete [elliptic integral of the first kind](../../differential-equations/special-functions/elliptic-integrals-and-functions.md). There is a fast way to compute it by hand: $T = T_0/M(1, \cos\frac{\theta_0}2)$, where $M$ is the *arithmetic–geometric mean*, found by repeatedly replacing two numbers by their arithmetic and geometric means until they agree.

## Series for moderate swings

For small $u = k^2\sin^2\psi$, $(1 - u)^{-1/2} = 1 + \tfrac12u + \tfrac38u^2 + \dots$ The averages of $\sin^2\psi$ and $\sin^4\psi$ over the quarter cycle are $\tfrac12$ and $\tfrac38$, so

$$
\frac T{T_0} = 1 + \frac{k^2}4 + \frac{9k^4}{64} + \dots
$$

Now insert $k^2 = \sin^2(\theta_0/2) = \theta_0^2/4 - \theta_0^4/48 + \dots$ The terms in $\theta_0^4$ are $-\frac1{192} + \frac9{1024} = \frac{11}{3072}$, and

$$
\frac T{T_0} = 1 + \frac{\theta_0^2}{16} + \frac{11\,\theta_0^4}{3072} + \dots
$$

| $\theta_0$ | exact $T/T_0$ | $1 + \theta_0^2/16$ |
|---|---|---|
| $10^\circ$ | $1.0019$ | $1.0019$ |
| $30^\circ$ | $1.0174$ | $1.0171$ |
| $60^\circ$ | $1.0732$ | $1.0685$ |
| $90^\circ$ | $1.1803$ | $1.1542$ |
| $150^\circ$ | $1.7622$ | $1.4284$ |
| $179^\circ$ | $3.9011$ | $1.6100$ |

![Period of the pendulum relative to the small-amplitude value, as a function of the amplitude: exact result and the first correction $1 + \theta_0^2/16$.](../../../figures/mechanics/oscillations/pendulum-period.svg)

The first correction has a simple reading. The restoring force falls short of the linear one by a fraction $\theta^2/6$, and a weaker force means a slower oscillator; averaged over a swing, this lengthens the period by $\theta_0^2/16$. The sign is therefore no surprise, and the size can be compared with the table.

One correction term is good to $0.5\,\%$ up to $60^\circ$. No number of terms in powers of $\theta_0$ works well near $180^\circ$, where the period diverges.

## Worked example

Take $L = 1.00\unit{m}$, $g = 9.81\unit{m/s^2}$ and $\theta_0 = 120^\circ$. The small-swing period is $T_0 = 2.006\unit{s}$. Start the mean from $1$ and $\cos60^\circ = 0.5$:

$$
(1,\ 0.5) \to (0.75,\ 0.70711) \to (0.72855,\ 0.72824) \to (0.72840,\ 0.72840) .
$$

So $T = 2.006/0.72840 = 2.754\unit{s}$, longer by $37\,\%$. The first correction would give only $1.274\,T_0 = 2.556\unit{s}$.

The largest angular velocity, at the bottom, is $\dot\theta = 2k\omega_0 = 2(0.8660)(3.132) = 5.42\unit{rad/s}$, a speed of $5.42\unit{m/s}$. Directly from the energy, $v = \sqrt{2gL(1 - \cos120^\circ)} = \sqrt{29.43} = 5.42\unit{m/s}$.

The two routes to the speed agree because $k^2 = \sin^2(\theta_0/2) = (1 - \cos\theta_0)/2$: the modulus squared is the energy of the swing as a fraction of $2mgL$, the energy needed to reach the top.

**Clocks.** Even small swings matter over a day. An amplitude of $5^\circ$ lengthens the period by $0.048\,\%$, or $41\unit{s}$ per day. A constant error can be removed by adjusting the length, but if the amplitude then drops to $4^\circ$, the clock gains $15\unit{s}$ per day. This is why precision clocks use very small and very steady swings.

## Waveform and phase portrait

![Left: angle divided by amplitude over one full period. For a small swing the curve is a cosine (dashed); at 170 degrees it is flattened, because the pendulum lingers near the turning points. Right: curves of constant energy in the plane of angle and angular velocity. Closed curves are oscillations, the dashed separatrix passes through the upright position, and dotted curves are rotations.](../../../figures/mechanics/oscillations/large-amplitude-pendulum-waveform-phase.svg)

At large amplitude the motion is periodic but not sinusoidal. For a pendulum passing through $\theta = 0$ at $t = 0$ the exact solution is $\sin(\theta/2) = k\,\mathrm{sn}(\omega_0t, k)$, where $\mathrm{sn}$ is a Jacobi elliptic function. The pendulum spends $29\,\%$ of its time beyond nine tenths of the amplitude in a small swing, but $43\,\%$ at $\theta_0 = 170^\circ$. As a Fourier series the motion contains only odd multiples of the fundamental frequency, because each half-swing mirrors the other. The third harmonic is $1.5\,\%$ of the fundamental at $90^\circ$ and $11\,\%$ at $170^\circ$.

In [phase space](../nonlinear-dynamics-and-chaos/phase-space.md), oscillations are closed curves around the origin. With more energy than $2mgL$ above the lowest point, the pendulum goes over the top and *rotates*. The curve between the two regimes is the **separatrix**. On it the energy is exactly $2mgL$, $k = 1$, and the energy equation reduces to $\dot\theta = 2\omega_0\cos(\theta/2)$. Starting from $\theta = 0$, integration gives

$$
\omega_0t = \ln\tan\left(\frac\theta4 + \frac\pi4\right) .
$$

As $\theta \to \pi$ the logarithm goes to infinity: the pendulum approaches the upright position but never arrives. For an amplitude just short of it, $\theta_0 = \pi - \delta$, the period grows only logarithmically, $T \approx (4/\omega_0)\ln(8/\delta)$. At $179^\circ$ this gives $3.901\,T_0$, equal to the exact value to four digits.

## Checks and common mistakes

- **Small swings.** For $\theta_0 \to 0$, $K \to \pi/2$ and $T \to T_0$.
- **Dimensions.** $K$ is a pure number and $1/\omega_0 = \sqrt{L/g}$ a time. The mass cancels at every amplitude, not only for small ones.
- **Degrees in the series.** $\theta_0$ must be in radians: $30^\circ$ is $0.5236$.
- **Modulus or parameter.** Tables and programs often take $m = k^2$ as the argument of $K$ instead of $k$. For $120^\circ$, $k = 0.866$ but $m = 0.75$.
- **"A larger swing is slower because the path is longer."** A spring's path is longer too, and its period does not change. The cause is the weakening of the force relative to $\theta$.

## Limits and connections

The model ignores friction, which slowly reduces the amplitude, so that a real pendulum speeds up slightly as it dies away. For an extended body, replace $L$ by the equivalent length of the [physical pendulum](physical-pendulum.md).

The dependence of frequency on amplitude is the general mark of [anharmonic oscillations](anharmonic-oscillations.md), and the first correction here can be obtained by those approximate methods too. Close to the separatrix a tiny push decides between swinging back and going over the top. When the pendulum is also driven, this is where chaotic motion first appears ([Hamiltonian chaos](../nonlinear-dynamics-and-chaos/hamiltonian-chaos.md)).
