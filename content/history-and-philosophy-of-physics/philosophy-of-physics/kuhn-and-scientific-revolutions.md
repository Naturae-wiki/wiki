---
id: history-and-philosophy-of-physics/philosophy-of-physics/kuhn-and-scientific-revolutions
title: "Kuhn and scientific revolutions"
summary: "Thomas Kuhn's account of normal science, paradigms and paradigm shifts."
prerequisites: [history-and-philosophy-of-physics/philosophy-of-physics/popper-and-falsifiability]
tags: [philosophy-of-physics, kuhn, paradigm, scientific-revolutions, incommensurability]
aliases: [Kuhn e le rivoluzioni scientifiche, paradigma scientifico]
references:
  - title: "Are Physical Theories Incommensurable?"
    author: "Kharanshu Solanki"
    url: "https://arxiv.org/abs/2205.10551"
    license: "CC-BY-4.0"
    note: "Checked Kuhn's 1962 scheme, the three kinds of incommensurability, his later list of shared values, and the Brahe-Kepler example."
  - title: "Einstein and the problem of confirmation by previously known evidence"
    author: "Galina Weinstein"
    url: "https://arxiv.org/abs/2201.00807"
    license: "CC-BY-4.0"
    note: "Checked the date of Einstein's paper on the perihelion of Mercury, 18 November 1915, its result of 43 seconds of arc per century, and his hope of 1907 to explain Mercury."
  - title: "Vulcan (hypothetical planet)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Vulcan_(hypothetical_planet)"
    license: "CC-BY-SA-4.0"
    note: "Checked Le Verrier's work on Neptune (1846) and Mercury (1859), the proposal of Vulcan and the failure of the searches for it."
  - title: "Paradigm shift"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Paradigm_shift"
    license: "CC-BY-SA-4.0"
    note: "Checked Kuhn's sequence of normal science, anomalies, crisis and revolution, the two senses of paradigm, and his reply on relativism."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The page on [Popper and falsifiability](popper-and-falsifiability.md) described how theories ought to be tested. Thomas Kuhn asked a different question: what do scientists actually do? His answer, in *The Structure of Scientific Revolutions* (1962), was that most of the time they do not test their basic theory at all. They use it. The picture to keep in mind is a jigsaw puzzle. If a piece does not fit, you suspect your own skill, not the picture on the box. Only when too many pieces refuse to fit do some people begin to wonder whether the box holds a different puzzle. This page sets out Kuhn's scheme and then follows one misfitting piece, the orbit of Mercury, with numbers.

## The idea in words

Kuhn divided the life of a science into phases that repeat.

1. **Normal science.** A community shares a *paradigm* and works on the puzzles it sets.
2. **Anomalies.** Some puzzles resist. At first they are put aside, or blamed on the workers or the instruments.
3. **Crisis.** The anomalies become too many or too important. Confidence fades, the rules loosen, and rival proposals multiply.
4. **Revolution.** One rival wins the community over and becomes the new paradigm. Normal science starts again with new puzzles.

![Left: a cycle of four boxes joined by arrows, normal science, anomalies, crisis, revolution, and back. Right: bars of extra perihelion advance in arcseconds per century. General relativity gives 43.0 for Mercury, 8.6 for Venus and 3.8 for the Earth; Hall's law, tuned to Mercury, gives 43.0, 16.8 and 10.4](../../../figures/history-and-philosophy-of-physics/philosophy-of-physics/kuhn-cycle-and-perihelion.svg)

## The terms, stated precisely

**Paradigm.** The word has two main uses. In the broad sense it is everything that a scientific community shares: laws, methods, standards and a view of what the world contains. In the narrow sense it is an *exemplar*, a solved problem that students learn to imitate. Kepler's orbits derived from an inverse-square force are an exemplar of Newtonian mechanics. Much of what physicists know about using a theory is learned by working through such cases, not from written rules.

**Normal science.** Research that extends and refines the paradigm. Kuhn did not use the term as an insult. A shared framework lets people attempt detailed and expensive work that nobody would begin if the foundations were in dispute every day. That work also brings real anomalies to light, because only precise expectations can be precisely violated.

**Incommensurability.** Kuhn, and at the same time Paul Feyerabend, argued that rival paradigms lack a common measure. Three claims are usually distinguished.

- *Standards* differ: the two sides disagree about what counts as a problem and as a solution.
- *Observation* depends on theory: an example due to Norwood Russell Hanson has Tycho Brahe and Johannes Kepler watching the same dawn, one seeing the Sun rise, the other the horizon turn.
- *Meanings* shift: the same word, such as *mass*, plays a different role in the two theories.

## The argument at work: one anomaly, three responses

In 1846 a new planet, Neptune, was found after Urbain Le Verrier had computed where a body must be to explain irregularities in the motion of Uranus. This is normal science at its best: the puzzle was solved inside the paradigm, with Newton's law untouched.

In 1859 Le Verrier reported a second irregularity. The point of Mercury's orbit closest to the Sun, the *perihelion*, moves forward slightly faster than the pull of the other planets explains. The unexplained part, as Simon Newcomb refined it in 1882, is 43 seconds of arc per century. Three responses followed.

**Response 1: add a body.** Le Verrier repeated the winning move and supposed a planet inside Mercury's orbit, which was called Vulcan. It was never found.

**Response 2: adjust the law.** In 1894 the astronomer Asaph Hall proposed changing the exponent of Newton's law a little, from $2$ to $2+\delta$. We can compute what this needs.

Use the angle $\phi$ around the Sun as the variable and $u = 1/r$, the inverse of the distance. For a body of unit mass with angular momentum $\ell$, attracted by a force $f(u)$, the orbit obeys

$$
\frac{\dd^2u}{\dd\phi^2}+u = \frac{f(u)}{\ell^2u^2}
$$

With $f = Ku^{2+\delta}$ the right side is $(K/\ell^2)\,u^\delta$. A circular orbit has constant $u_0 = (K/\ell^2)\,u_0^\delta$. Now let $u = u_0+\eta$ with $\eta$ small. The right side changes by $\delta\,(K/\ell^2)\,u_0^{\delta-1}\eta = \delta\,\eta$, so

$$
\frac{\dd^2\eta}{\dd\phi^2}+(1-\delta)\,\eta = 0
$$

The distance oscillates, and it returns to its minimum after an angle $2\pi/\sqrt{1-\delta}\approx2\pi+\pi\delta$. The perihelion advances in each orbit by

$$
\Delta\phi_\text{H} = \pi\delta
$$

**Response 3: replace the theory.** In Einstein's general relativity, derived in 1915 from quite different considerations, the equation for the orbit gains one term. We quote it without proof:

$$
\frac{\dd^2u}{\dd\phi^2}+u = \frac{GM}{\ell^2}+\frac{3GM}{c^2}\,u^2
$$

Here $G$ is the gravitational constant, $M$ the mass of the Sun and $c$ the speed of light. The same method applies. The right side changes by $(6GM u_0/c^2)\,\eta$, so $\delta$ is replaced by $6GMu_0/c^2$ and the advance is $6\pi GMu_0/c^2$. For an ellipse with semi-major axis $a$ and eccentricity $e$, the length $1/u_0$ becomes $a(1-e^2)$:

$$
\Delta\phi_\text{E} = \frac{6\pi GM}{c^2a(1-e^2)}
$$

Nothing in this formula can be adjusted.

## Worked example: 43 arcseconds twice

**Einstein.** For Mercury $a = 5.791\times10^{10}\unit{m}$, $e = 0.2056$, and the period is $87.969$ days. For the Sun $GM/c^2 = 1.4766\times10^3\unit{m}$. Then

$$
\Delta\phi_\text{E} = \frac{6\pi\times1476.6}{5.791\times10^{10}\times0.9577} = 5.02\times10^{-7}\unit{rad} = 0.1035''
$$

A century of $36\,525$ days contains $415.2$ orbits, so the total is $0.1035''\times415.2 = 43.0''$. Einstein presented this result on 18 November 1915.

**Hall.** To obtain the same advance he needs $\pi\delta = 5.02\times10^{-7}$, that is

$$
\delta = 1.60\times10^{-7}
$$

and an exponent of $2.00000016$. This also gives $43.0''$, by construction.

For Mercury alone the two proposals are equally good. They differ in what they say next. Hall's advance per orbit is the same for every body, while Einstein's falls off with distance.

| Planet | orbits per century | Hall, $0.1035''$ per orbit | Einstein |
|---|---|---|---|
| Mercury | 415.2 | $43.0''$ | $43.0''$ |
| Venus | 162.6 | $16.8''$ | $8.6''$ |
| Earth | 100.0 | $10.4''$ | $3.8''$ |

If the same exponent governs the Earth's attraction, the Moon, with $1337$ orbits per century, would show an extra advance of $138''$ per century. So the choice between the two was not a matter of taste. It could be made with further observations, and with the question of whether a number was put in by hand or came out of the theory.

## What the example shows, for and against Kuhn

**For.** The anomaly was known for more than fifty years, and Newton's theory was not abandoned because of it. The first two responses try to save the framework, as Kuhn would expect. The new theory also changed the meaning of the terms: gravitation is no longer a force between bodies but a property of spacetime.

**Against.** The rivals did share a standard, the $43''$, and astronomers of every persuasion could compute it. Nor did a widespread crisis over Mercury prepare the change. Einstein was led to his theory mainly by the principle of relativity and the equality of inertial and gravitational mass, although he had hoped since 1907 that it would also explain Mercury's orbit.

Imre Lakatos proposed a middle way. A *research programme* has a hard core that its supporters protect and a belt of auxiliary hypotheses that they adjust. The programme progresses if the adjustments predict new facts and some of these are confirmed, as with Neptune. It degenerates if they only patch old failures. Vulcan was a real prediction too, but it was never confirmed, and a change of exponent fitted to Mercury alone is close to a mere patch.

## Checks and limits

**Dimensions.** $GM/c^2$ is a length and so is $a$, so the advance is a pure number, in radians.

**Limiting case.** As $c\to\infty$ or $a\to\infty$, $\Delta\phi_\text{E}\to0$ and Newton's closed ellipse returns. The new theory therefore explains why the old one had worked. Many physicists take this as proof that knowledge accumulates across a revolution. The reply on Kuhn's side is that recovering the old *numbers* is not the same as recovering the old *concepts*.

**Approximation.** The derivation assumes a nearly circular orbit. Solving Hall's equation numerically for Mercury's eccentricity changes his advance by 1%, which alters none of the conclusions.

**Limits of the scheme.** Kuhn's pattern fits some episodes better than others. Fields can hold several competing frameworks for a long time, and many great changes, such as the discovery of the electron, added to physics without a clear overthrow.

## Common mistakes

- **"A paradigm shift is any new idea."** Kuhn meant a change in the shared framework of a whole community, with its standards and exemplars.
- **"Normal science is dull or bad science."** It includes the discovery of Neptune and most of the physics ever done.
- **"Kuhn said that science is irrational."** He likened a change of paradigm to a sudden switch in how a picture is seen, and critics read him so. He denied it, and in later work he listed values that all scientists share: accuracy, consistency, scope, simplicity and fruitfulness. They guide the choice, but they can be weighed differently.
- **"Incommensurable means impossible to compare."** It means without a common measure. The two orbit theories above can be compared in detail, although not in a neutral vocabulary that settles every question.
- **"Popper and Kuhn contradict each other on every point."** Popper mainly prescribes and Kuhn mainly describes. They clash on whether loyalty to a theory under pressure is a vice or a condition of progress.

## Connections

The page builds on [Popper and falsifiability](popper-and-falsifiability.md), whose problem of auxiliary assumptions is the hinge between the two views. Historical material to test Kuhn's scheme is on the pages on [ancient and medieval physics](../history-of-physics/ancient-and-medieval-physics.md), *Scientific revolution*, *Nineteenth-century classical physics* and *Birth of modern physics*. The change of concepts behind Einstein's formula is discussed in [philosophy of spacetime](philosophy-of-spacetime.md), and its physical starting point in the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md).
