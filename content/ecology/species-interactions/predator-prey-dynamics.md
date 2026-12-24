---
id: ecology/species-interactions/predator-prey-dynamics
title: "Predator–prey dynamics"
summary: "The Lotka–Volterra predator–prey equations, why they cycle, and what a functional response and prey limits change."
prerequisites: [ecology/populations/logistic-population-growth, differential-equations/ordinary-differential-equations/linear-systems-of-odes]
tags: [ecology, predation, population-dynamics, lotka-volterra, functional-response]
aliases: [modello preda-predatore, equazioni di Lotka-Volterra, risposta funzionale]
references:
  - title: "Biology 2e, Community Ecology"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66698/index.cnxml"
    license: "CC-BY-4.0"
    note: "Checked: lynx and hare cycle of about 10 years, predator lag of 1 to 2 years, doubts that predation alone drives it. The equations are derived here, not taken from it."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Predators eat prey, so many predators make prey scarce. Prey feed predators, so scarce prey make predators scarce. Each population acts on the other, but with a delay: a predator population does not vanish the day its food runs short; it declines over months or years. A loop of this kind, with one positive and one negative link and a delay, tends to oscillate.

The simplest equations that contain the loop do oscillate. They are also fragile: small additions of realism turn their cycles into a steady state, or into cycles of a different kind. This page builds the model, then makes those additions one at a time.

## The Lotka–Volterra equations

Let $N$ be the density of prey and $P$ that of predators, here in individuals per $100\unit{km^2}$, and $t$ time in years. Four assumptions are made:

1. without predators, the prey grow exponentially at rate $r$;
2. each predator kills $aN$ prey per year, in proportion to prey density, where $a$ is the *attack rate*;
3. each prey eaten is converted into $e$ new predators;
4. without prey, predators die off at rate $m$ per individual.

They give

$$\frac{\dd N}{\dd t} = rN - aNP, \qquad \frac{\dd P}{\dd t} = eaNP - mP .$$

The rates $r$ and $m$ are in $\mathrm{year^{-1}}$. The number $e$ is dimensionless, and $a$ is an area searched per predator per year, so $aN$ is again a number per year.

Both populations are constant when $r = aP$ and $eaN = m$, that is at

$$N^* = \frac{m}{ea}, \qquad P^* = \frac{r}{a}.$$

The result is odd at first sight. The prey equilibrium contains only predator parameters, and the predator equilibrium depends on how fast the prey grow. The reason is that each equation sets the density of the *other* species: predators hold steady only at the prey density that just feeds them.

## Why the populations cycle

The lines $N = N^*$ and $P = P^*$ divide the plane into four regions. With few predators the prey increase; when prey exceed $N^*$ the predators increase too; when predators exceed $P^*$ the prey fall; when prey drop below $N^*$ the predators fall. The point $(N, P)$ circles anticlockwise.

Circling alone does not say whether the orbit closes. Two calculations do.

**Near equilibrium.** Put $N = N^* + x$ and $P = P^* + y$ with $x, y$ small, and drop the products $xy$:

$$\dot x = -aN^*\,y = -\frac{m}{e}\,y, \qquad \dot y = eaP^*\,x = er\,x .$$

Differentiating the first and inserting the second gives $\ddot x = -rm\,x$, a harmonic oscillation. The eigenvalues are $\pm i\sqrt{rm}$ and the period is

$$T_0 = \frac{2\pi}{\sqrt{rm}} .$$

The predator curve follows the prey curve by a quarter of a period.

**Far from equilibrium.** Purely imaginary eigenvalues do not settle the nonlinear case, but a conserved quantity does. Take

$$V = eaN - m\ln N + aP - r\ln P .$$

Along a solution,

$$\frac{\dd V}{\dd t} = \left(ea - \frac{m}{N}\right)N(r - aP) + \left(a - \frac{r}{P}\right)P(eaN - m) = (eaN - m)(r - aP) - (r - aP)(eaN - m) = 0 .$$

$V$ has a single minimum, at the equilibrium, and grows without bound towards the axes and towards infinity. Its level curves are therefore closed loops, and every solution with both species present stays on the loop where it started.

## A worked example

Take $r = 0.8\unit{year^{-1}}$, $a = 0.04$, $e = 0.1$ and $m = 0.4\unit{year^{-1}}$, values invented for the example. Then

$$N^* = \frac{0.4}{0.1\times 0.04} = 100, \qquad P^* = \frac{0.8}{0.04} = 20, \qquad T_0 = \frac{2\pi}{\sqrt{0.32}} = 11.1\unit{years}.$$

Integrating the full equations from $N = 130$, $P = 20$ gives a loop on which prey range from 75 to 130 and predators from 16.4 to 24.1, with a period of 11.2 years. Starting from $N = 200$, prey range from 41 to 200, predators from 10.9 to 33.2, and the period is 11.5 years. The small-oscillation formula remains good even for this large swing.

![Left: phase plane of the Lotka–Volterra equations with the numbers of the example. The dashed vertical line is where predators are constant, the dashed horizontal line where prey are constant; two starting points give two separate closed loops around the equilibrium. Right: prey density when prey have a limit K and predators a type II response. With K = 400 (dashed) the oscillation dies away; with K = 900 (solid) it grows into a sustained cycle.](../../../figures/ecology/species-interactions/predator-prey-cycles.svg)

The average of $N$ over either loop is 100 and that of $P$ is 20. This is exact: $\dot N/N = r - aP$ is the derivative of $\ln N$, which returns to its starting value after one period, so the mean of $r - aP$ is zero. The same holds for the predators.

One consequence is surprising. Suppose an indiscriminate cause, such as a pesticide, kills both species at an extra rate $d = 0.1\unit{year^{-1}}$. Then $r$ becomes $0.7$ and $m$ becomes $0.5$, so the mean prey density *rises* from 100 to 125 while predators fall from 20 to 17.5. Killing both species can help the prey.

## Prey with a limit

The loops have a weakness. A disturbance moves the system to another loop and nothing brings it back: the amplitude records only the starting point. Such cycles are *neutrally stable*.

Now replace exponential growth of the prey by [logistic growth](../populations/logistic-population-growth.md) with carrying capacity $K$:

$$\frac{\dd N}{\dd t} = rN\left(1 - \frac{N}{K}\right) - aNP .$$

The prey equilibrium is still $m/(ea)$, and $P^* = (r/a)(1 - N^*/K)$, positive only if $K > N^*$. Linearising as before adds a term $-(rN^*/K)\,x$ to $\dot x$. This is friction in the oscillator, so the trace of the matrix is negative, the determinant positive, and the populations settle to the equilibrium. However weak, self-limitation of the prey destroys the closed loops.

## Predators that need time to eat

The assumption that a predator kills $aN$ prey per year also fails at high density, because catching, eating and digesting take time. Let each prey cost a *handling time* $h$. If a predator eats $f$ prey per year, a fraction $hf$ of its time is occupied and only $1 - hf$ is left for searching, so $f = aN(1 - hf)$, and

$$f(N) = \frac{aN}{1 + ahN} .$$

The intake per predator against prey density is the **functional response**. The straight line $aN$ is called type I. This saturating curve, with ceiling $1/h$, is type II. A type III response is S-shaped: predators largely neglect rare prey, for instance because they switch to another species.

Saturation destabilises. When prey are abundant, each additional prey dilutes the risk for the others, so a growing prey population partly escapes control. With logistic prey and a type II response, prey are constant along

$$P = \frac{r}{a}\left(1 - \frac{N}{K}\right)(1 + ahN),$$

a hump with its top at $N = \tfrac12\left(K - \tfrac{1}{ah}\right)$. The equilibrium $N^* = m/[a(e - mh)]$ is stable to the right of the top, where the curve falls, and unstable to its left.

With $h = 0.1\unit{year}$ in the example, $N^* = 0.4/(0.04 \times 0.06) = 167$ and $1/(ah) = 250$. The top reaches $N^*$ when $K = 2\times 166.7 + 250 = 583$. For $K = 400$ the system settles at 167 prey and 19.4 predators. For $K = 900$ it is driven on to a *limit cycle*, with prey between about 9 and 730. Unlike the Lotka–Volterra loops, this cycle attracts nearby solutions and its size is set by the parameters.

Enriching the prey's environment, which raises $K$, can therefore turn a steady state into violent cycles. This is the *paradox of enrichment*. In a real, finite population, a trough of 9 individuals per $100\unit{km^2}$ also carries a risk of extinction by chance if the area is small.

## Comparison with lynx and hare

The best-known data are the fur-trapping records of the snowshoe hare (*Lepus americanus*) and the Canada lynx (*Lynx canadensis*). Both rise and fall with a period of about ten years, and the lynx lag one to two years behind the hares. The order of the peaks is the one the models predict. The lag is shorter than the quarter period, about 2.5 years, of the small Lotka–Volterra oscillation.

The agreement does not prove the mechanism. Density-dependent effects within the hare population, such as lower fecundity under crowding, have been proposed as part of the cause, with the lynx partly following a cycle that they do not drive alone. Trapping records also reflect trapping effort, not abundance alone.

## Common mistakes and limits

- **"Predators and prey always cycle."** With prey limitation and a modest $K$ the same interaction gives a steady state.
- **"The predator peak coincides with the prey peak."** At the prey peak predators are still increasing; they peak later, when prey have fallen back to $N^*$.
- **"The Lotka–Volterra cycle is a limit cycle."** It is one of a continuous family of loops, none of which attracts the others.
- **Missing biology.** The equations ignore age, space, refuges, other prey and chance. Refuges and a type III response often stabilise; delays often do the opposite.

## Connections

The prey equation extends [logistic growth](../populations/logistic-population-growth.md), and the stability tests are those of [linear systems of differential equations](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md). *Interspecific competition* uses the same phase-plane method for two species that harm each other. Predators that hold down a strong prey can also change which other species persist, the starting point for *keystone species* and trophic cascades.
