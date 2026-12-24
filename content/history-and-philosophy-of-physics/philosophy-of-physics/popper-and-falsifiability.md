---
id: history-and-philosophy-of-physics/philosophy-of-physics/popper-and-falsifiability
title: "Popper and falsifiability"
summary: "Karl Popper's view that scientific theories are distinguished by being open to empirical refutation."
prerequisites: []
tags: [philosophy-of-physics, popper, falsifiability, scientific-method, induction]
aliases: [Popper e la falsificabilità, falsificazionismo, criterio di demarcazione]
references:
  - title: "Falsification or Confirmation: From Logic to Psychology"
    author: "Roman Lukyanenko"
    url: "https://arxiv.org/abs/1511.01059"
    license: "CC0-1.0"
    note: "Checked Popper's rejection of induction, the deductive logic of testing, and the terms corroborated and falsified, against Hempel's confirmation."
  - title: "Einstein and the problem of confirmation by previously known evidence"
    author: "Galina Weinstein"
    url: "https://arxiv.org/abs/2201.00807"
    license: "CC-BY-4.0"
    note: "Checked the date and the value, 43 seconds of arc per century, of Einstein's 1915 result for Mercury."
  - title: "Falsifiability"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Falsifiability"
    license: "CC-BY-SA-4.0"
    note: "Checked Popper's view of demarcation, meaning, Marx and Freud, the Duhem-Quine problem, the place he gave to dogmatism, and the 1934 and 1959 editions."
  - title: "Eddington experiment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Eddington_experiment"
    license: "CC-BY-SA-4.0"
    note: "Checked the date and sites of the 1919 eclipse expeditions, the three telescopes, the rejected astrographic plates, and the dates of the earlier predictions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

What separates a physical theory from a story that merely sounds scientific? Karl Popper (1902-1994) gave an answer that many physicists still repeat: a scientific theory takes a risk. It says that certain things will *not* happen, and so it can be caught out. The picture to keep in mind is a fence. A theory encloses the results it permits, and everything outside is forbidden. A fence so wide that every conceivable result lies inside protects nothing and tells us nothing. This page explains the idea, applies it with numbers to the eclipse of 1919, and then shows where the simple version breaks down.

## The idea in words

Popper presented the view in *Logik der Forschung* (1934), published in English in 1959 as *The Logic of Scientific Discovery*. He was working near the philosophers of the Vienna Circle, the logical positivists, who looked for a logic by which observations could verify statements. Popper rejected that aim. Two problems led him to do so.

- **The problem of induction.** We observe a thousand black crows and conclude that all crows are black. No logical rule guarantees the step, because the conclusion says more than the evidence. David Hume had already made the point.
- **The problem of demarcation.** We want a criterion that separates empirical science from other kinds of statement. Popper contrasted the theories of Newton and Einstein with Freud's psychology, which in his judgement could absorb whatever a patient did. Marx's theory of history had made testable claims, he thought, but its followers reinterpreted it when they failed.

His single answer to both was **falsifiability**: a theory belongs to empirical science if some possible observation would contradict it. We do not climb from observations to theories. We guess a theory, deduce what it forbids, and look for exactly that.

## The precise statement

Write $T$ for a theory and $P$ for a prediction deduced from it, so that "if $T$, then $P$" holds. There are two possible outcomes, and they are not symmetric.

| Observation | Inference | Valid? |
|---|---|---|
| $P$ is false | $T$ is false | yes, a deduction called *modus tollens* |
| $P$ is true | $T$ is true | no, the fallacy of affirming the consequent |

The second row fails because other theories may imply the same $P$. For a universal law the asymmetry is complete. No finite number of agreeing cases proves "all crows are black", while one white crow refutes it.

Two terms need care. A theory is *falsifiable* if a refuting observation is conceivable, whether or not it has occurred. It is *falsified* if such an observation has been made and accepted. A theory that has survived serious attempts to refute it is called *corroborated*. For Popper that is a report on its past performance, not a proof and not a probability of being true.

Falsifiability also comes in degrees. A theory that predicts "starlight bends near the Sun" forbids only one outcome, no bending. A theory that predicts "it bends by $1.75$ arcseconds" forbids nearly everything. The more a theory excludes, the more it says, and the more a success counts.

## The argument at work: two predictions for the same light

In 1919 two theories gave definite and different answers to one question: by what angle does the Sun deflect a ray of starlight that grazes its edge?

**Newtonian answer.** Treat light as particles of speed $c$, in $\mathrm{m/s}$, that fall like everything else. A ray passes the Sun, of mass $M$, at least distance $b$. The bending is tiny, so we compute the sideways pull along the undisturbed straight line. At distance $x$ along the line from the closest point, the Sun is at distance $\sqrt{b^2+x^2}$, and the sideways component of the acceleration is

$$
a_\perp = \frac{GM}{b^2+x^2}\,\frac{b}{\sqrt{b^2+x^2}} = \frac{GMb}{(b^2+x^2)^{3/2}}
$$

where $G$ is the gravitational constant. The light covers $\dd x$ in the time $\dd x/c$. The sideways speed it gains is

$$
v_\perp = \frac{GMb}{c}\int_{-\infty}^{\infty}\frac{\dd x}{(b^2+x^2)^{3/2}} = \frac{GMb}{c}\,\frac{2}{b^2} = \frac{2GM}{bc}
$$

The integral equals $2/b^2$ because $x/(b^2\sqrt{b^2+x^2})$ is an antiderivative of the integrand and tends to $\pm1/b^2$ at the two ends. The deflection angle, in radians, is

$$
\theta_\text{N} = \frac{v_\perp}{c} = \frac{2GM}{bc^2}
$$

Johann von Soldner had published this kind of calculation in the first years of the nineteenth century, and Einstein reached the same formula in 1911 from an incomplete version of his theory.

**Einstein's answer of 1915.** In the finished general theory space itself is curved near the Sun, which contributes an equal amount again: $\theta_\text{E} = 4GM/(bc^2)$. We quote this result without deriving it.

With $GM = 1.327\times10^{20}\unit{m^3/s^2}$, the solar radius $b = 6.957\times10^8\unit{m}$ and $c = 2.998\times10^8\unit{m/s}$,

$$
\theta_\text{N} = \frac{2\times1.327\times10^{20}}{6.957\times10^8\times(2.998\times10^8)^2} = 4.245\times10^{-6}\unit{rad} = 0.88''
$$

where $1\unit{rad} = 206\,265''$, and $\theta_\text{E} = 1.75''$. Each theory forbids the other's value.

## Worked example: the eclipse of 29 May 1919

British expeditions photographed the stars around the eclipsed Sun from Sobral in Brazil and from the island of Principe. The published results, scaled to the edge of the Sun, were $1.98''\pm0.12''$ from one telescope at Sobral and $1.61''\pm0.30''$ from Principe. The errors are *probable errors*, the convention of the time: half of all results should fall within them. For a Gaussian distribution the standard deviation $\sigma$ is $1.483$ times larger, so $\sigma = 0.18''$ and $0.44''$.

The table gives the distance of each result from each prediction, in units of $\sigma$.

| Prediction | Sobral | Principe |
|---|---|---|
| no deflection, $0''$ | 11.1 | 3.6 |
| Newtonian, $0.88''$ | 6.2 | 1.7 |
| Einstein, $1.75''$ | 1.3 | $-0.3$ |

![Three measured deflections against the predictions 0, 0.88 and 1.75 arcseconds. The Sobral 4-inch value 1.98 and the Principe value 1.61, with one standard deviation bars, lie close to the Einstein line and away from zero. The Sobral astrographic value 0.93, an open circle, lies close to the Newtonian line and was set aside as out of focus](../../../figures/history-and-philosophy-of-physics/philosophy-of-physics/eclipse-1919-test.svg)

Combining the two results with weights $1/\sigma^2$ gives $1.93''\pm0.17''$. That is $6.4\sigma$ from the Newtonian value and $1.1\sigma$ from Einstein's. In Popper's language the data contradict the first prediction and corroborate the second. They do not prove general relativity, since any theory that gives about $1.75''$ would have passed.

## Where the simple version breaks: auxiliary assumptions

The figure contains a third point. Another telescope at Sobral, the astrographic one, gave about $0.93''$, close to the Newtonian value. The astronomers set it aside, arguing that heating had changed its focus and with it the scale of the plates. Was that legitimate, or was a refutation being explained away?

Logic alone cannot say. The prediction never follows from the theory $T$ alone. It follows from $T$ together with auxiliary assumptions $A$: the optics are stable, the plates are measured correctly, the solar atmosphere does not bend the light. What holds is "if $T$ and $A$, then $P$". When $P$ fails, *modus tollens* gives only

$$
\text{not }P \;\Rightarrow\; \text{not }(T\text{ and }A)
$$

At least one of the two is wrong, and the experiment does not say which. Pierre Duhem made this point in 1906, and it is known as the **Duhem-Quine problem**. In this case an independent check was possible. When the plates were measured again with modern equipment in 1979, the astrographic set gave $1.55''\pm0.34''$, in agreement with Einstein's value. The original reduction of those plates, not the theory, seems to have been at fault.

Popper knew the difficulty. He agreed that hypotheses are tested in groups, and asked for a rule of conduct: a change made to save a theory is acceptable if it can itself be tested, and unacceptable if it only removes the conflict. Astronomy supplies both endings. The planet Uranus did not follow its computed path. Urbain Le Verrier kept Newton's law and assumed an unseen planet, and Neptune was found in 1846. Mercury's orbit turned by 43 seconds of arc per century more than it should. A hidden planet was proposed again and never found, and in 1915 Einstein's new theory of gravitation accounted for the number.

## Checks and limits

**Dimensions.** $GM$ has units $\mathrm{m^3/s^2}$, and $bc^2$ also has $\mathrm{m^3/s^2}$, so $\theta$ is a pure number, an angle in radians.

**Limiting cases.** The deflection vanishes for $M\to0$ and for $b\to\infty$. A star far from the Sun in the sky should not shift, and such stars served as the reference for the others.

**Probabilistic predictions.** Strictly, a measurement with Gaussian errors forbids nothing, because every value has some probability. We must decide in advance how improbable a result has to be before we call it a contradiction. That rule is a decision about method, not a piece of logic.

**Existence claims.** "There is a particle of such a kind somewhere" cannot be refuted by any finite search, although it can be verified. Such statements become testable only when a theory adds where and how often to look.

## Common mistakes

- **"Falsifiable means false."** It means that the theory could be shown false if it were. Good theories are falsifiable and not falsified.
- **"Unfalsifiable means meaningless or worthless."** Popper offered a boundary for empirical science, not a test of meaning. He noted that a metaphysical idea may later become a testable theory.
- **"One contrary result kills a theory."** The result itself may be wrong, or an auxiliary assumption may be. Popper even allowed a limited place for stubbornness, since a theory abandoned too soon never shows what it can do.
- **"Surviving tests makes a theory probable."** That is a view of confirmation which Popper opposed. Many philosophers and physicists disagree with him here and use probability to weigh evidence.
- **"Physicists work this way."** The criterion says how theories ought to be tested. Whether scientists behave so is a historical question, and the answer is often no.

## Connections

The strongest objection from history is the subject of *Kuhn and scientific revolutions*, which argues that scientists normally do not try to refute their basic theory at all. The bending of light rests on the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md), and what curved space means is discussed in [philosophy of spacetime](philosophy-of-spacetime.md). The page on the [philosophy of quantum mechanics](philosophy-of-quantum-mechanics.md) offers a hard case for the criterion: interpretations that make the same predictions cannot be separated by any experiment. The treatment of errors uses the [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md).
