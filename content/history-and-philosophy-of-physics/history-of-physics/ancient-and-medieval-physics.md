---
id: history-and-philosophy-of-physics/history-of-physics/ancient-and-medieval-physics
title: "Ancient and medieval physics"
summary: "Natural philosophy from Aristotle through Archimedes to the medieval impetus and Islamic and Latin traditions."
prerequisites: []
tags: [history-of-physics, aristotle, archimedes, impetus, mean-speed-theorem, natural-philosophy]
aliases: [fisica antica e medievale]
references:
  - title: "Theory of impetus"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Theory_of_impetus"
    license: "CC-BY-SA-4.0"
    note: "Aristotle on forced motion, Philoponus (6th century), Ibn Sina's mayl, Buridan's impetus and its relation to momentum and inertia."
  - title: "Mean speed theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mean_speed_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement of the theorem, the Oxford calculators of Merton College, Oresme's geometric proof, credit usually given to Galileo."
  - title: "Domingo de Soto"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Domingo_de_Soto"
    license: "CC-BY-SA-4.0"
    note: "First to state, in 1551, that a body in free fall accelerates uniformly."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For roughly two thousand years before Galileo and Newton, people thought hard and carefully about motion, weight, light and the heavens. They did not have the modern idea of a force producing acceleration, and much of what they concluded turned out to be wrong. But they asked many of the right questions, invented ways of reasoning about change that physics still uses, and left behind a few results that are exactly correct. This page follows that long tradition, called **natural philosophy**, from ancient Greece through the scholars of the Islamic world to the universities of medieval Europe. The picture to keep in mind is a relay: ideas were passed on, criticised and improved, so that by the fourteenth century the pieces of a new science of motion were already on the table.

## Aristotle: a physics of natures

Aristotle (fourth century BC) built the first comprehensive physics. In his view everything below the Moon is made of four elements, earth, water, air and fire, each with a natural place. Heavy things move *naturally* towards the centre of the universe, which is the centre of the Earth, and light things move up. Any other motion is *violent* and lasts only while a mover pushes. The heavens, made of a fifth element, turn forever in perfect circles.

Aristotle's account of motion through a medium can be put in modern symbols as a rule of thumb: the speed $v$ of a body grows with the push $F$ and falls with the resistance $R$ of the medium,

$$
v \propto \frac{F}{R}
$$

Two consequences follow. A heavier body, with a larger natural push downwards, should fall proportionally faster. And motion through an empty space, with $R = 0$, would have infinite speed, which Aristotle took as proof that a vacuum cannot exist. Projectiles were a famous difficulty: once a stone leaves the hand, what keeps pushing it? Aristotle's answer was that the surrounding air carries the push along, layer by layer, weakening until it dies out.

## Archimedes: mathematics applied to nature

Archimedes of Syracuse (third century BC) took a different path. Instead of explaining why things move, he proved exact results about bodies in balance, in the style of geometry. His law of the lever states that two weights balance when they are inversely proportional to their distances from the pivot:

$$
W_1\,d_1 = W_2\,d_2
$$

which today we read as the balance of [torques](../../mechanics/angular-momentum/torque.md) in [static equilibrium](../../mechanics/angular-momentum/static-equilibrium.md). He also found the principle of buoyancy: a body in a fluid is pushed up by a force equal to the weight of the fluid it displaces. These results are still taught unchanged, which makes Archimedes the clearest ancient model of mathematical physics. In the same spirit, Ptolemy's *Almagest* (second century AD) described the motions of the planets with geometry, using an Earth-centred model of circles on circles that was accurate enough to stay in use for some fourteen centuries.

**Worked example.** A weight of $6\unit{N}$ hangs $0.50\unit{m}$ from the pivot of a balance. Where must a $3\unit{N}$ weight hang to balance it? From $W_1 d_1 = W_2 d_2$, $d_2 = 6 \times 0.50 / 3 = 1.0\unit{m}$. The smaller weight needs twice the distance. Units check: newtons times metres on both sides.

## The Islamic and late ancient traditions

Greek learning survived and grew in the Byzantine Empire and, from the eighth century, in the Islamic world, where many Greek works were translated into Arabic and extended. In the sixth century John Philoponus of Alexandria attacked Aristotle's account of projectiles. He argued that the thrower gives the projectile an internal power of its own, which slowly wears away. He also reported that two bodies of very different weight dropped together reach the ground at almost the same time, against Aristotle's rule.

In the eleventh century Ibn Sina (Avicenna) developed this idea as *mayl*, an inclination given by the mover to the moved body, which would last for ever without air resistance to use it up. His contemporary Ibn al-Haytham (Alhazen) wrote a *Book of Optics* that explained vision by light entering the eye and tested claims with controlled observations, an approach that later writers in Europe read in Latin translation.

## The Latin tradition: impetus and the mean speed theorem

From the twelfth century, translations from Arabic and Greek reached the new universities of Europe. In fourteenth-century Paris, Jean Buridan gave the inner moving power its lasting name, **impetus**, and described it as growing with both the quantity of matter in a body and its speed. Impetus kept a thrown stone moving until air resistance and weight wore it down, and an unresisted impetus would keep the heavens turning without angels to push them. Impetus is not modern momentum, since it was thought of as a cause of motion, but it moved thinking towards the idea that motion persists by itself.

At the same time, scholars at Merton College, Oxford, known as the Oxford calculators, studied change quantitatively and proved the **mean speed theorem**: a body that accelerates uniformly from rest for a time $t$, reaching speed $v$, covers the same distance as a body moving the whole time at the constant speed $v/2$. Nicole Oresme in Paris gave a geometric proof by drawing speed against time.

![Left: the mean speed theorem as Oresme drew it. Uniform acceleration from rest to speed $v$ (triangle) covers the same distance as constant speed $v/2$ (rectangle), since the shaded and hatched pieces have equal areas. Right: approximate dates of the figures on this page.](../../../figures/history-and-philosophy-of-physics/history-of-physics/oresme-mean-speed.svg)

In the figure the distance is the area under each line. The triangle has area $\tfrac12\,t\,v$; the rectangle has area $t \times \tfrac{v}{2}$, the same. In modern terms, with $v = at$ for acceleration $a$,

$$
d = \frac{v}{2}\,t = \frac12 a t^2
$$

which is exactly the distance law of [uniformly accelerated motion](../../mechanics/kinematics/uniformly-accelerated-motion.md).

**Worked example.** A cart starts from rest and speeds up steadily to $10\unit{m/s}$ in $4.0\unit{s}$. By the mean speed theorem it travels $(10/2)\times4.0 = 20\unit{m}$. With $a = 10/4.0 = 2.5\unit{m/s^2}$, the modern formula gives $\tfrac12\times2.5\times4.0^2 = 20\unit{m}$, the same.

## Checks

The mean speed theorem passes two easy checks. As the time shrinks to zero the distance $\tfrac12 at^2$ goes to zero faster than the time does, as it should for a body that starts from rest, and doubling the time quadruples the distance, which Galileo later confirmed with balls rolling down a ramp. And dimensionally $(v/2)\,t$ is a speed times a time, a length. Aristotle's rule fails a check of its own: it predicts that a $10\unit{kg}$ stone falls ten times faster than a $1\unit{kg}$ stone, while a simple drop shows they land almost together. Philoponus already pointed this out; Galileo made it decisive.

## Common mistakes

- **Thinking the Middle Ages had no science.** Medieval scholars in the Islamic world and in Europe did careful, quantitative work, and several results were passed on to the seventeenth century.
- **Believing medieval scholars thought the Earth was flat.** Educated people since antiquity knew it was a sphere.
- **Treating impetus as momentum.** Impetus was a cause inside the body that kept it moving; momentum is a measure of motion that needs no cause to persist.
- **Assuming the Merton scholars applied their theorem to falling bodies.** They treated it as a result about uniform change in general. The link to free fall came later: Domingo de Soto stated in 1551 that falling bodies accelerate uniformly, and Galileo tested the law by experiment.
- **Dismissing Aristotle as careless.** His physics fits everyday experience in air and water, where friction stops things; its failure shows how hard it is to see past friction to the simpler laws beneath.

## Connections

This page needs no prerequisites. The ideas it traces, Aristotle's natural motion, Archimedes' mathematical statics, impetus and the mean speed theorem, are the starting point of the *scientific revolution*, where Galileo, Kepler and Newton turned them into modern mechanics. The modern versions appear in the wiki under [uniformly accelerated motion](../../mechanics/kinematics/uniformly-accelerated-motion.md), [momentum](../../mechanics/newtonian-dynamics/momentum.md) and [torque](../../mechanics/angular-momentum/torque.md).
