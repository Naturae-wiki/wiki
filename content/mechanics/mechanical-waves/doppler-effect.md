---
id: mechanics/mechanical-waves/doppler-effect
title: "Doppler effect"
summary: "Frequency shift for moving sources and observers, and the Mach cone."
prerequisites: [mechanics/mechanical-waves/harmonic-waves]
tags: [waves, sound, doppler]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The Doppler Effect\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 14.3 \"Doppler Effect and Sonic Booms\"."
aliases: [effetto Doppler]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The siren of an ambulance sounds higher while it approaches and drops as it goes past. The siren itself does not change; what changes is how often the crests of the sound reach your ear. If the source moves towards you, each crest starts from a little closer than the one before and has less distance to cover, so the crests arrive closer together in time. If you move towards the source, you meet the crests sooner than if you had waited for them. This change of frequency due to motion is the **Doppler effect**. This page derives it for both cases, for motion at an angle, and for a source faster than its own waves.

## Moving source

Let waves travel at speed $v$ through a medium at rest, for instance sound in still air. A source emits crests at frequency $f$, one every period $P = 1/f$, and moves at speed $v_s < v$ straight towards an observer at rest. All speeds are measured relative to the medium, in $\mathrm{m/s}$.

Between one crest and the next, the first crest advances by $vP$ and the source follows it by $v_sP$. The distance between crests ahead of the source is therefore

$$
\lambda' = (v - v_s)\,P = \frac{v - v_s}{f} .
$$

Once emitted, a crest travels at $v$ whatever the source was doing: the speed belongs to the medium. The observer receives crests at the rate

$$
f' = \frac{v}{\lambda'} = \frac{v}{v - v_s}\,f .
$$

If the source moves away, $v_s$ is replaced by $-v_s$ and the frequency is lower.

![Wavefronts from a moving source: crowded ahead (higher frequency), spread out behind (lower frequency).](../../../figures/mechanics/mechanical-waves/doppler-wavefronts.svg)

## Moving observer

Now let the source be at rest and the observer move towards it at speed $v_o$. The wavelength in the air is unchanged, $\lambda = v/f$. But the crests approach the observer at relative speed $v + v_o$, so they are met at the rate

$$
f' = \frac{v + v_o}{\lambda} = \frac{v + v_o}{v}\,f .
$$

The two cases have different causes. A moving source really changes the wavelength in the medium. A moving observer changes only the rate at which unchanged waves are counted.

If both move, combine the two steps: the source sets the wavelength $(v - v_s)/f$, and the observer meets it at $v + v_o$. With both speeds taken as positive for motion *towards* the other,

$$
f' = \frac{v + v_o}{v - v_s}\,f .
$$

**Checks.** With no motion, $f' = f$. An observer running away at the speed of the waves, $v_o = -v$, hears nothing: no crest ever catches up. If source and observer move together, one behind the other at the same speed, then $v_o = -v_s$ and $f' = f$.

**Slow motion.** For speeds much smaller than $v$, $1/(1 - v_s/v) \approx 1 + v_s/v$, and to first order only the speed of approach $v_\text{rel} = v_s + v_o$ matters:

$$
\frac{f' - f}{f} \approx \frac{v_\text{rel}}{v} .
$$

## Worked example: a siren

A car with a $700\unit{Hz}$ siren drives at $25\unit{m/s}$ ($90\unit{km/h}$) past a bystander. Take $v = 343\unit{m/s}$.

- Approaching: $\lambda' = (343 - 25)/700 = 0.454\unit{m}$ instead of $0.490\unit{m}$, and $f' = 343/0.454 = 755\unit{Hz}$.
- Receding: $f' = 700\times343/368 = 652\unit{Hz}$.

The ratio is $755/652 = 1.157$, a fall of about two and a half semitones. The slow-motion formula gives $700\,(1 \pm 25/343)$, that is $751$ and $649\unit{Hz}$, within $5\unit{Hz}$ of the exact values.

If instead the siren stands still and the *listener* drives at $25\unit{m/s}$, the frequencies are exactly $751$ and $649\unit{Hz}$. The difference from the first case is small, but in principle it reveals who is moving relative to the air.

## Motion at an angle

A real ambulance does not drive through the listener. Only the part of the velocity along the line joining source and observer changes the distance between successive crests. If the source's velocity makes an angle $\theta$ with the direction towards a distant observer,

$$
f' = \frac{f}{1 - (v_s/v)\cos\theta} ,
$$

where $\theta$ is the angle at the moment the sound *left* the source. For $\theta = 0$ and $180^\circ$ this gives back the two head-on results, and at $\theta = 90^\circ$ there is no shift.

![Left: frequency heard by a bystander as the siren of the example passes at $5\unit{m}$ (solid) or $50\unit{m}$ (dashed). The pitch never rises: it starts near its highest value and falls, quickly for a close passage and slowly for a distant one. Right: a source moving at twice the wave speed, from left to right. Its circular wavefronts all touch the Mach cone, of half-angle $\theta$.](../../../figures/mechanics/mechanical-waves/doppler-pass-by.svg)

The left graph corrects a common impression. As the siren comes nearer the sound gets *louder*, not higher. Its pitch is highest at the start and falls all the time.

## Faster than the wave: the Mach cone

At $v_s = v$ the formula for the approaching source diverges: the crests ahead pile up on one another. For $v_s > v$ the source leaves its waves behind. In a time $t$ a wavefront grows to the radius $vt$ while the source advances $v_st$. As the right side of the figure shows, all the circles touch two lines through the source, a cone in space. In the right triangle formed by the radius $vt$, perpendicular to the cone, and the path $v_st$ as hypotenuse,

$$
\sin\theta = \frac{vt}{v_st} = \frac{v}{v_s} = \frac{1}{\mathrm{Ma}} ,
$$

where $\mathrm{Ma} = v_s/v$ is the **Mach number**. Here $\theta$ is the half-angle of the cone. The cone carries a sudden jump of pressure, heard as a **sonic boom** when it sweeps over the listener. An aircraft at $\mathrm{Ma} = 1.4$ has $\theta = 45.6^\circ$. If it flies at a height of $10\unit{km}$ and the speed of sound is taken as uniform, the cone reaches a point on the ground when the aircraft is already $9.8\unit{km}$ past it.

The boom is not made only at the moment when the aircraft "breaks the sound barrier": the cone follows it for as long as it is supersonic. The light emitted by charged particles that cross water faster than light travels in water (Cherenkov radiation) forms a similar cone. The wake of a boat looks alike but is not a true Mach cone, because water waves are [dispersive](phase-and-group-velocity.md).

## Limits and common mistakes

- **Wind.** The speeds in the formula are relative to the air. A steady wind changes the speed of the waves along the ground, but if source and observer are both at rest it does not change the frequency.
- **Echoes shift twice.** A wave reflected by a target moving at $u \ll v$ is shifted once on arrival and once on return, by $2u/v$ in total. Police radar and Doppler ultrasound use this shift.
- **Signs.** Decide first whether the motion raises or lowers the frequency, then choose the signs.
- **Light is different.** It needs no medium, so only the relative velocity of source and observer can matter ([postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md)). The exact formula also includes time dilation. At low speeds it agrees with $v_\text{rel}/c$.

## Connections

This page builds on [harmonic waves](harmonic-waves.md) and the relation $v = \lambda f$. Shifts of spectral lines measure the motion of stars and reveal planets that make them wobble. The redshift of distant galaxies has a further cause, the expansion of space itself.
