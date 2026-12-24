---
id: relativity/special-relativity/time-dilation
title: Time dilation
summary: "Moving clocks tick slower: proper time versus coordinate time."
prerequisites: [relativity/special-relativity/lorentz-transformations]
tags: [relativity, special-relativity, proper-time, twin-paradox, atomic-clocks]
aliases: [dilatazione dei tempi, tempo proprio, paradosso dei gemelli]
references:
  - title: Hafele–Keating experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hafele%E2%80%93Keating_experiment
    license: CC-BY-SA-4.0
    note: Checked the date (1971), the four caesium clocks, the predicted kinematic and gravitational shifts and the measured totals, and why the direction of flight matters.
  - title: Experimental testing of time dilation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Experimental_testing_of_time_dilation
    license: CC-BY-SA-4.0
    note: Checked the CERN storage-ring test with muons of both signs (Bailey et al. 1977), with accelerations up to about 1e18 g and ordinary time dilation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Carry a good clock on a fast journey, bring it back, and set it beside an identical clock that stayed at rest in one inertial frame. The travelling clock is behind. It was not damaged, and it never ran badly by the standards of anyone travelling with it. Less time has passed along its path. Time dilation is the rule which says how much less.

## The idea in words

A clock is an instrument that travels. What it records is the time elapsed along its own path through space and time, called **proper time**, just as a car's odometer records the length of its own road. Two roads between the same two towns may have different lengths, and nobody finds that odd. In relativity, two paths between the same two events may have different durations.

To compare a moving clock with a frame in which it moves, one clock of that frame is not enough, because the moving clock leaves it behind. We need a row of synchronized clocks at rest in the frame. The moving clock passes one after another, and at each meeting the two readings are compared on the spot. The moving clock falls steadily behind the row. This comparison of *one* clock with *many* is what the phrase "moving clocks run slow" means.

## Statement

Let two events happen at the same place in some inertial frame, for instance two ticks of a clock at rest there. The time between them in that frame is the **proper time** $\Delta\tau$. In a frame in which the clock moves at constant speed $v$, the time between the same events is

$$
\Delta t = \gamma\,\Delta\tau,\qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}} \ge 1 .
$$

Both times are in seconds, $v$ and $c = 299\,792\,458\unit{m/s}$ in metres per second. The **coordinate time** $\Delta t$ is never shorter than the proper time.

If the speed $v(t)$ varies, the proper time that a clock records between $t_1$ and $t_2$ is

$$
\Delta\tau = \int_{t_1}^{t_2}\sqrt{1 - \frac{v(t)^2}{c^2}}\;\dd t .
$$

## Derivation

**Uniform motion.** Let the clock rest at a fixed point of the frame $S'$, which moves at $v$ along the $x$ axis of $S$. For two ticks, $\Delta x' = 0$ and $\Delta t' = \Delta\tau$. The inverse [Lorentz transformation](lorentz-transformations.md) for differences is

$$
\Delta t = \gamma\left(\Delta t' + \frac{v\,\Delta x'}{c^2}\right),
$$

and the second term vanishes, so $\Delta t = \gamma\,\Delta\tau$. The derivation uses $\Delta x' = 0$: the formula belongs to events at one place in $S'$, not to any pair of events.

**The invariant view.** The spacetime interval between the ticks is the same in every inertial frame. In the clock's frame it is $c^2\Delta\tau^2$. In $S$ the clock has moved by $\Delta x = v\,\Delta t$. Therefore

$$
c^2\Delta\tau^2 = c^2\Delta t^2 - v^2\Delta t^2\quad\Rightarrow\quad \Delta\tau = \Delta t\,\sqrt{1 - \frac{v^2}{c^2}} .
$$

Proper time is $\sqrt{s^2}/c$, where $s^2$ is the interval, so all observers agree on its value, whatever they say about $\Delta t$.

**Changing velocity.** Divide the journey into steps $\dd t$ so short that the velocity is nearly constant in each. In every step $\dd\tau = \dd t\sqrt{1 - v^2/c^2}$, and adding the steps gives the integral. One physical assumption enters here: at each instant the clock ticks at the same rate as an unaccelerated clock with the same velocity, so that acceleration has no effect of its own. This **clock hypothesis** has been tested. In 1977, muons kept on a circular orbit at CERN, with accelerations of up to about $10^{18}$ times $g$, were found to have the lifetime expected from their speed alone.

## Each clock is slow for the other

The relation is symmetric. A clock at rest in $S$ has $\Delta x = 0$, and the direct transformation gives $\Delta t' = \gamma\,\Delta t$: seen from $S'$, it is the clock of $S$ that runs slow. This looks contradictory until one asks *which events are compared*.

![Left: two clocks that separate at 0.6 c. When the moving clock shows 4, the frame S says that its own clock shows 5 (dotted line), while the moving frame says that the clock of S shows 3.2 (dashed line); each finds a ratio of 0.8. Right: a traveller goes to a star 4 light years away at 0.8 c and returns. Ten years pass at home, six on board](../../../figures/relativity/special-relativity/proper-time-on-worldlines.svg)

Take $v = 0.6\,c$, so $\gamma = 1.25$, and look at the tick 4 of the moving clock. In $S$ it happens at $t = 1.25\times4 = 5$, so in $S$ the moving clock has recorded $4/5 = 0.8$ of the time. In $S'$, the tick 4 is simultaneous with a different event on the clock of $S$. That clock too runs slow by the factor $0.8$ as judged from $S'$, so it reads $0.8\times4 = 3.2$. The two statements refer to two different pairs of events, joined in the figure by two different lines. There is no conflict, because the clocks met only once, at the start.

## The return journey

If the clocks are to meet again, at least one must change its velocity, and the symmetry is broken. Suppose a traveller goes at $0.8\,c$ to a star $4$ light years away, turns quickly, and comes back at the same speed. At home the trip lasts

$$
T = \frac{2\times4\unit{ly}}{0.8\,c} = 10\unit{yr}.
$$

On board, since $\sqrt{1 - 0.8^2} = 0.6$, each leg takes $0.6\times5 = 3$ years and the total is $6$ years. At the reunion both twins stand at one place and can compare their clocks directly: $10$ years against $6$. This is a fact on which all frames agree.

Why can the traveller not claim that it was the *home* clock that moved? Because the home twin stayed in a single inertial frame and the traveller did not. On each leg the traveller does find the home clock slow: it advances by $0.6\times3 = 1.8$ years per leg, $3.6$ in all. The missing $6.4$ years belong to the turn. Changing frame changes which event at home counts as "now", by $v\,\Delta x/c^2 = 0.8\times4 = 3.2$ years for each of the two frames.

In general, between two given events the straight path, at constant velocity, has the *longest* proper time. In the frame in which the straight path is at rest, any other path has $v \neq 0$ somewhere, and the square root in the integral is then smaller than one.

## Worked example: clocks around the world

At everyday speeds, $\sqrt{1 - v^2/c^2} \approx 1 - v^2/2c^2$, and a moving clock loses a fraction $v^2/2c^2$. An aircraft at $u = 250\unit{m/s}$ would lose $3.5\times10^{-13}$ of the elapsed time, about $11\unit{\mu s}$ in a year, against a clock in an inertial frame.

The ground, however, is not at rest in an inertial frame. Consider an idealized flight along the equator, and use the non-rotating frame of the Earth's centre. The ground clock moves east at $V = 465\unit{m/s}$, the aircraft at $V \pm u$ (plus for eastward flight). One circuit of $4.008\times10^7\unit{m}$ takes $T = 1.603\times10^5\unit{s}$, about $44.5$ hours. The aircraft clock gains on the ground clock

$$
\Delta\tau_\text{air} - \Delta\tau_\text{ground} = -\frac{(V \pm u)^2 - V^2}{2c^2}\,T = -\frac{u^2 \pm 2Vu}{2c^2}\,T ,
$$

which is $-263\unit{ns}$ eastward and $+152\unit{ns}$ westward. The westbound clock gains because, in the non-rotating frame, it is the ground clock that moves faster.

In October 1971 Hafele and Keating carried four caesium clocks around the world on commercial flights. For their real routes, which were not along the equator, the predicted effect of motion was $-184\pm18\unit{ns}$ eastward and $+96\pm10\unit{ns}$ westward. Gravity adds a gain of $144\pm14$ and $179\pm18\unit{ns}$, because clocks higher up run faster, an effect of general relativity. The predicted totals were $-40\pm23$ and $+275\pm21\unit{ns}$. The clocks showed $-59\pm10$ and $+273\pm7\unit{ns}$.

## Checks and limiting cases

- **Dimensions.** $v^2/c^2$ is a pure number, so $\Delta t$ and $\Delta\tau$ are both times.
- **Slow motion.** For $v \to 0$, or $c \to \infty$, $\gamma \to 1$ and time is common to all.
- **Towards light speed.** As $v \to c$, $\Delta\tau \to 0$ for any fixed $\Delta t$. No clock can reach this limit, and a light signal has no rest frame and no proper time to serve as a clock.
- **Light clock.** The formula agrees with the light-clock argument given with the [postulates](postulates-of-special-relativity.md), where muons from the upper atmosphere are also worked out.

## Common mistakes

- **Putting $\gamma$ on the wrong side.** Ask which clock was present at *both* events. Its reading is the proper time, and it is the smaller one.
- **Calling it an effect of the travel time of light.** What is seen through a telescope also contains the changing distance of the clock: an approaching clock even *looks* fast. That is the *relativistic Doppler effect*. Time dilation is what remains after correcting for it.
- **Thinking that something is wrong with the moving clock.** Every process in the moving frame, chemical, biological or nuclear, keeps step with it, so nothing on board reveals the slowing.
- **Blaming the acceleration.** The turn is what makes the twins different, but the size of the effect depends on the speeds and on the length of the trip. Doubling the distance doubles the difference with exactly the same turn.
- **Using the formula where gravity matters.** Special relativity gives only the part due to motion.

## Connections

Time dilation is the Lorentz transformation applied to events at one place; events at one *time* lead to the *relativity of simultaneity* and to *length contraction*. Proper time is the natural parameter along the path of a particle, and derivatives with respect to it define the *four-velocity*. The gravitational part of the shift is *gravitational time dilation*, which starts from the [equivalence principle](../foundations-of-general-relativity/equivalence-principle.md).
