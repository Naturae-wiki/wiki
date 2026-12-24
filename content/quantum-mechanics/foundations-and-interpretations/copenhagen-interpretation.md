---
id: quantum-mechanics/foundations-and-interpretations/copenhagen-interpretation
title: Copenhagen interpretation
summary: The standard view that the wave function encodes knowledge and measurement yields probabilistic outcomes.
prerequisites:
  - quantum-mechanics/foundations-and-interpretations/measurement-problem
tags: [quantum-mechanics, foundations, interpretations, complementarity, heisenberg-cut]
aliases: [interpretazione di Copenaghen]
references:
  - title: "The Evolution of the Bell Notion of Beable: from Bohr to Primitive Ontology"
    author: Federico Laudisa
    url: https://arxiv.org/abs/2305.16194
    license: CC-BY-4.0
    note: "Checked the section on Bell and Bohr: results expressed in classical terms, the cut between system and apparatus, its partly arbitrary position, and the debate on universality."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Copenhagen interpretation is the name given to a family of views that grew out of the work of Niels Bohr, Werner Heisenberg and their colleagues in the late 1920s. Its central advice is to be careful about what a quantum state is for. The state is not a picture of an object with hidden details. It is the means by which we predict, with probabilities, what will be found in a specified experiment. Much of the language of textbooks comes from this tradition, although no single text defines it.

## The idea in words

An experiment must be described in ordinary language: this screen was here, that counter clicked. Bohr insisted that such reports use the concepts of classical physics, because only then can we tell others what we did and what we found. An atom, on the other hand, cannot be given a complete classical description. One arrangement lets us speak of its path, another of its wave-like interference, and the two arrangements exclude each other. Bohr called such descriptions **complementary**. Each is needed, and they cannot be combined into one picture.

On this view the question "what was the atom doing when nobody measured it?" has no answer within physics, because it leaves out the experimental arrangement that would give the words a meaning. Supporters see this as a lesson learned from nature, not as a refusal to think.

## The main points

Different authors stress different points. These are widely shared.

1. **The state gives probabilities.** For the result $a$ with projector $P_a$, the Born rule $p(a) = \langle\psi|P_a|\psi\rangle$ gives a dimensionless probability. The probabilities are not due to ignorance of deeper variables.
2. **Classical description of the apparatus.** Preparations and results are stated in classical terms. The dividing line between what is treated with a quantum state and what is treated classically is the **Heisenberg cut**.
3. **Complementarity.** Quantities such as position and momentum are defined by mutually exclusive arrangements.
4. **Update on measurement.** After the result $a$ the state is replaced by $P_a|\psi\rangle/\sqrt{p(a)}$. Many supporters read this as a change in our information, not as a physical process spreading through space.

In terms of the [measurement problem](measurement-problem.md), this position denies that the state is a complete picture of reality of the kind assumed there. On this view the linear law and the update do not compete, because the first governs predictions between experiments and the second takes a result into account.

**Bohr and Heisenberg differed.** Heisenberg held that the cut can be moved, within limits, towards the observer. Bohr preferred to think that the experiment itself fixes it. The phrase "Copenhagen interpretation" and the idea of a unified doctrine spread only in the 1950s, partly through Heisenberg's own writings. The picture of a single creed is therefore a simplification.

## Why the cut can be moved

A movable cut would be useless if predictions changed with it. We show that they do not, as long as the cut stays beyond a reliable record.

Let the system be in $\sum_ac_a|a\rangle$. We then measure on it an observable with orthonormal eigenstates $|b\rangle$.

*Cut A, after the system.* (In the figure, the system is the object together with its marker.) The rules apply directly to the system. The result $a$ has probability $|c_a|^2$ and leaves $|a\rangle$. The probability of $a$ and then $b$ is $|c_a|^2\,|\langle b|a\rangle|^2$.

*Cut B, after the apparatus.* Treat the apparatus with a quantum state too. The interaction gives $\sum_ac_a|a\rangle|A_a\rangle$, with orthonormal pointer states $|A_a\rangle$. Now look at the pointer. The projector $\mathbb 1\otimes|A_a\rangle\langle A_a|$ selects $c_a|a\rangle|A_a\rangle$, whose squared norm is $|c_a|^2$. The updated state is $|a\rangle|A_a\rangle$, and the second measurement gives $|\langle b|a\rangle|^2$. The product is the same as before. $\blacksquare$

The argument can be repeated for a camera that films the pointer, and so on along the chain. It needs one condition: the states $|A_a\rangle$ must be orthogonal, so that the record is unambiguous. If they are not, putting the cut too close to the system gives wrong answers, as the next example shows.

## Worked example: complementarity in numbers

A particle can take two paths, $|0\rangle$ and $|1\rangle$, with equal amplitudes. On the way it meets a single atom, the *marker*. The atom is left in the state $|m_0\rangle$ or $|m_1\rangle$, with a real overlap $s = \langle m_0|m_1\rangle$ between 0 and 1. The state is

$$
|\Psi\rangle = \tfrac1{\sqrt2}\big(|0\rangle|m_0\rangle+e^{\mathrm i\varphi}|1\rangle|m_1\rangle\big)
$$

where $\varphi$ is a phase difference that we can adjust.

**Fringes.** Recombine the paths and ask for the state $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$. The part of $|\Psi\rangle$ along $|+\rangle$ leaves the marker in $\frac12(|m_0\rangle+e^{\mathrm i\varphi}|m_1\rangle)$. Its squared norm is

$$
p_+ = \tfrac14\big(2+2s\cos\varphi\big) = \tfrac12\big(1+s\cos\varphi\big)
$$

The contrast of the fringes, called the **visibility**, is $V = s$.

**Path.** We can instead try to learn the path from the marker. The two real unit vectors $|m_0\rangle$ and $|m_1\rangle$ form an angle $\gamma$ with $\cos\gamma = s$. The best measurement uses two perpendicular axes placed symmetrically around them. Each vector then makes an angle $45^\circ-\gamma/2$ with its own axis, and the guess is correct with probability

$$
\cos^2\!\Big(45^\circ-\frac\gamma2\Big) = \tfrac12(1+\sin\gamma) = \tfrac12\big(1+\sqrt{1-s^2}\big)
$$

Pure guessing gives $\frac12$. The excess is measured by the **distinguishability** $D = \sqrt{1-s^2}$, and

$$
V^2+D^2 = 1
$$

For $s = 0.6$ we find $V = 0.6$ and $D = 0.8$. The path can be guessed correctly in $90\%$ of the runs, and fringes with $60\%$ contrast are still seen. Partial knowledge of both kinds is allowed, but more of one costs some of the other.

**The cut in the wrong place.** Suppose we declared that the marker atom had already "measured" the path and collapsed the state. We would predict $p_+ = 0.5$ for every phase. The correct value at $\varphi = 0$ is $\frac12(1+0.6) = 0.8$. A single atom with overlapping states does not make a record. If instead fifty atoms each react with overlap $0.6$, the total overlap is $0.6^{50} = 8\times10^{-12}$, and from there on the cut is harmless.

![Left: chain from the object to the record; a cut before the marker gives wrong predictions if s is not zero, while cuts A and B agree. Right: visibility V rises and distinguishability D falls with the overlap s; at s = 0.6 they are 0.6 and 0.8](../../../figures/quantum-mechanics/foundations-and-interpretations/copenhagen-cut-and-complementarity.svg)

**Checks.** For $s = 1$ the marker learns nothing, and $V = 1$, $D = 0$. For $s = 0$ the marker allows the path to be known with certainty, and the fringes vanish. All these quantities are pure numbers between 0 and 1.

## Objections and replies

**"The cut is vague."** John Bell objected that a fundamental theory should not contain words such as "measurement" or "apparatus" without a definition. *Reply:* the cut belongs to the description, not to nature. Its position does not affect predictions once a record exists, and [decoherence](../open-systems/decoherence.md) shows quantitatively when that is the case. Critics answer that agreement in practice is not a statement of principle.

**"Apparatus is made of atoms."** If quantum mechanics is universal, a classical domain should follow from it and not be assumed. *Reply:* any object may be treated with a quantum state, but not everything at once. Something must remain outside to give meaning to the results.

**"What about the universe?"** Cosmology applies quantum theory to a system with no outside. *Reply:* supporters say that we always describe selected features from within, or that the state of the whole universe is not a meaningful notion. Many cosmologists find this too restrictive.

**"It is incomplete."** Einstein, Podolsky and Rosen argued in 1935 that a complete theory would contain more than the wave function. *Reply:* Bohr answered that their argument combined results from arrangements that exclude each other. *Bell's theorem* later showed that any completion reproducing the quantum predictions must give up an assumption such as locality.

**"Two observers can disagree."** In Eugene Wigner's thought experiment, a friend inside a closed laboratory sees a result, while Wigner outside assigns a superposition. *Reply:* a state is relative to the information and the cut chosen by its user, so two states are not a contradiction. Critics ask what is then objectively the case inside.

## Common mistakes

- **"Consciousness collapses the wave function."** This is not part of Bohr's view. A photographic plate can hold the record.
- **"Nothing exists until we look."** The claim is about which statements are meaningful, not about the existence of atoms.
- **"The interpretation makes special predictions."** With the cut beyond a reliable record it uses the standard rules, and experiments cannot distinguish it from other interpretations of the same formalism.
- **"Complementarity means a particle or a wave, nothing between."** The example shows a continuous trade-off.

## Connections

The rules used here are those of [quantum measurement](../postulates-and-formalism/quantum-measurement.md). The *many-worlds interpretation* removes the cut by treating everything with one state, and *QBism* takes the idea of the state as information further, to personal degrees of belief. In a small poll of 33 conference participants in 2011, $42\%$ named Copenhagen as their favourite interpretation, the largest share, but not a majority.
