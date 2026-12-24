---
id: anatomy/musculoskeletal-system/muscle-attachments-and-actions
title: "Muscle attachments and actions"
summary: "How muscles attach to bones through tendons, act across joints as levers, and work in agonist and antagonist groups."
prerequisites: [anatomy/musculoskeletal-system/skeletal-muscle-structure, anatomy/musculoskeletal-system/joint-classification]
tags: [anatomy, muscles, tendons, enthesis, levers, moment-arm, agonist-antagonist]
aliases: [inserzioni e azioni muscolari, muscoli agonisti e antagonisti, leve muscolari]
references:
  - title: "Biomechanical implications of skeletal muscle hypertrophy and atrophy: a musculoskeletal model"
    author: "A. D. Vigotsky, B. Contreras, C. Beardsley"
    url: "https://doi.org/10.7717/peerj.1462"
    license: "CC-BY-4.0"
    note: "Moment arm and joint moment, pennation, attachment distances, cross-sections and specific tension of the elbow flexors, speed against force."
  - title: "Zero and Ultra-Short Echo Time Sequences at 3-Tesla Can Accurately Depicts the Normal Anatomy of the Human Achilles Tendon Enthesis Organ In Vivo"
    author: "A. Crombé, B. Dallaudière, M.-C. Bohand, C. Fournier, P. Spinnato, N. Poursac, M. Carl, J. Poujol, O. Hauger"
    url: "https://doi.org/10.3390/jcm14155251"
    license: "CC-BY-4.0"
    note: "Parts of the Achilles enthesis: fibrocartilages, bursa and fat pad, and their role in spreading stress where tendon meets bone."
  - title: "Voluntary muscle coactivation in quiet standing elicits reciprocal rather than coactive agonist-antagonist control of reactive balance"
    author: "G. Martino, O. N. Beck, L. H. Ting"
    url: "https://doi.org/10.1152/jn.00458.2022"
    license: "CC-BY-4.0"
    note: "Agonist and antagonist activity at the ankle, coactivation, its expected link with joint stiffness and its uncertain effect on balance."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A muscle can do one thing: pull. It cannot push, turn or choose a direction. Yet the arm reaches, lifts, screws and throws. The variety comes from where each muscle is attached. A rope tied to one side of a door closes it, and the same rope tied to the other side opens it. In the same way, the action of a muscle follows from three facts: which joint it crosses, on which side of the axis it passes, and how far from the axis.

This page starts from the attachment, moves to the lever, and ends with muscles working in teams.

## Tendon and attachment

The [sheaths of connective tissue](skeletal-muscle-structure.md) inside a muscle run together at its ends into a **tendon**, a cord of parallel collagen fibres. A broad, flat tendon is an **aponeurosis**. Tendons take much less space than muscle, so the bulky fibres of the forearm can sit near the elbow and work the fingers through thin cords.

The place where a tendon meets bone is an **enthesis**. It joins a flexible cord to a material far stiffer than itself, and stress tends to concentrate at such a junction. Two arrangements deal with this:

- **fibrous entheses**, where collagen fibres run straight into the bone or its periosteum, often over a wide area of a shaft;
- **fibrocartilaginous entheses**, common near the ends of long bones, where tendon passes into uncalcified fibrocartilage, then calcified fibrocartilage, then bone, so that the change is gradual.

Neighbouring tissues can help. At the Achilles tendon, further pads of fibrocartilage, a small bursa and a fat pad lie where tendon presses against the heel bone, and share in spreading the stress.

## Origin and insertion

By convention the **origin** is the attachment that usually moves less, in the limbs the proximal one, and the **insertion** is the one that usually moves more. The words describe habit, not anatomy. In a pull-up the hand is fixed and the trunk rises: the same elbow flexors now move their "origin" towards their "insertion". The tension is the same at both ends in any case. For this reason many texts simply say *proximal* and *distal* attachment.

A muscle exerts a moment on **every joint it crosses**, and directly on no other. (Because the bones are linked, it can still set distant joints in motion.) Brachialis runs from humerus to ulna and only flexes the elbow. Biceps brachii begins on the scapula and ends mainly on the radius, so it also helps to flex the shoulder, and it turns the palm up. To predict an action, look at the side on which the muscle passes: in front of the elbow axis means flexion, behind it extension.

## The muscle as the effort of a lever

A bone that turns at a joint is a [lever](../../mechanics/work-and-energy/simple-machines.md). The joint is the fulcrum, the muscle the effort, and the load is a weight or resistance. What counts is the turning effect, the **moment** or [torque](../../mechanics/angular-momentum/torque.md):

$$
M = F\,r, \qquad r = d\sin\beta ,
$$

where $F$ is the pull of the tendon, $r$ its **moment arm**, the perpendicular distance from the joint axis to the line of pull, $d$ the distance from the axis to the attachment and $\beta$ the angle between tendon and bone. The moment arm changes as the joint moves. With $d=4.5\unit{cm}$, a value reported for biceps, it is $4.5\unit{cm}$ when the tendon meets the forearm at right angles and $2.25\unit{cm}$ when it meets it at $30°$.

*Limiting case.* If the line of pull passed through the axis, then $\beta=0$ and $r=0$: the whole force would press the joint surfaces together and turn nothing. Real tendons rarely reach this limit, because they wrap around bone and stay some way off the axis. The kneecap has this effect for the extensors of the knee.

Levers fall into three classes by the order of the parts:

1. **fulcrum in the middle**: the head balanced on the neck, with its weight in front and the neck muscles behind;
2. **load in the middle**: rising on the toes, with the ball of the foot as fulcrum and the calf pulling on the heel (this reading is common, though the choice of fulcrum is debated);
3. **effort in the middle**: biceps at the elbow. Most limb muscles work in this way.

![Left, a forearm held horizontal with the upper arm vertical. Biceps pulls up with 431 newtons at 4.5 centimetres from the elbow; the forearm weighs 15 newtons at 15 centimetres, the load 49 newtons at 35 centimetres, and the humerus pushes down on the elbow with 367 newtons. Right, three bars show the lever classes: fulcrum between effort and load, as for the head on the neck; load between, as when standing on the toes; effort between, as for biceps at the elbow.](../../../figures/anatomy/musculoskeletal-system/elbow-and-lever-classes.svg)

*The forces on the left are calculated in the example below, with biceps standing in for all the elbow flexors.*

## Worked example: five kilograms in the hand

The forearm is horizontal, the upper arm vertical, and nothing moves, so the conditions of [static equilibrium](../../mechanics/angular-momentum/static-equilibrium.md) hold. Assume that forearm and hand weigh $15\unit{N}$, acting $15\unit{cm}$ from the elbow, and that the load of $5\unit{kg}$, or $49\unit{N}$, is held at $35\unit{cm}$.

1. **Moment needed:** $15\times0.15 + 49\times0.35 = 2.25+17.15 = 19.4\unit{N\,m}$.
2. **Pull of the flexors**, taken together at $4.5\unit{cm}$: $F = 19.4/0.045 = 431\unit{N}$. That is nearly nine times the weight in the hand.
3. **Force at the joint:** upward and downward forces must cancel. The humerus presses down on the forearm with $431-15-49 = 367\unit{N}$.

*Check.* Take moments about the insertion instead. The joint force gives $367\times0.045 = 16.5\unit{N\,m}$; the weights give $15\times0.105+49\times0.305 = 16.5\unit{N\,m}$. They agree.

Can biceps do this alone? A muscle pulls with roughly $30\unit{N}$ for each square centimetre of its cross-section. A published model with $11\unit{cm^2}$ gives $11\times30.75 = 338\unit{N}$, and so $338\times0.045 = 15\unit{N\,m}$, which is not enough. Brachialis, with the same cross-section in that model but attached $3.2\unit{cm}$ from the axis, would add at most $338\times0.032 = 11\unit{N\,m}$. Together they can hold the load. These are round figures from a model; real muscles differ widely between people.

## What a short lever buys

A machine that needs $431\unit{N}$ to hold $49\unit{N}$ looks badly designed. The gain is in movement. When the insertion moves by $1\unit{cm}$, the hand moves by $35/4.5 = 7.8\unit{cm}$, and it moves $7.8$ times as fast. Work is not lost: force is multiplied by $1/7.8$ and distance by $7.8$. Since muscle can shorten only by a limited fraction of its length, a short moment arm turns small, forceful contractions into large, quick movements of the hand.

The architecture of the muscle makes the opposite trade. Long parallel fibres shorten far and fast. **Pennate** fibres, set at an angle to the tendon, are shorter but more numerous, which favours force. Each pulls along the tendon only with the component $F\cos\alpha$; at $\alpha=20°$ that is still 94%, a small price for the extra fibres.

## Working in groups

Hardly any movement is made by one muscle.

- **Agonist** (prime mover): produces the movement. In elbow flexion, brachialis and biceps.
- **Antagonist**: crosses the joint on the other side and would produce the opposite movement. Here, triceps. Because muscles only pull, every movement needs a partner to undo it.
- **Synergist**: helps, or cancels an unwanted part of the action. When biceps flexes the elbow with the palm down, other muscles prevent it from turning the palm up.
- **Fixator** (stabiliser): holds the bone from which the agonist pulls. Muscles of the shoulder blade steady it while the arm lifts.

These are **roles, not names of muscles**. When the elbow is pushed straight, triceps is the agonist and biceps the antagonist.

Often the nervous system relaxes the antagonist when the agonist contracts. At other times it activates both, which is called **coactivation**: the moments partly cancel, the compression adds, and the joint is expected to become stiffer. This is useful for precise or uncertain tasks but costs energy. Its benefit depends on the task. In one experiment with 13 young adults, tensing the ankle muscles beforehand did not make the standing body resist a sudden shift of the floor any better at first, but it did allow a quicker corrective moment.

A muscle also need not shorten to act. In the example it held still (*isometric* contraction). It shortens under load when lifting (*concentric*), and lengthens under tension when lowering (*eccentric*). Lowering a cup slowly is done by the elbow **flexors**, which yield, not by triceps: gravity already supplies the extension.

## Common misconceptions

- **"The muscle on the side of the movement is always the one working."** Lowering the cup shows the opposite. Ask which force needs to be controlled.
- **"Attachment further away is always better."** It gives more moment and less speed and range.
- **"Joint loads equal the weight carried."** They are mostly due to the muscles, here several times the load.

## Limits, and where this leads

The model has one flexor, a fixed axis and a rigid bone. In life several muscles share the moment in proportions that cannot be found from the equilibrium equations alone, tendons stretch, attachments cover an area, and the available force depends on length and speed of contraction. Attachments also vary between individuals, and extra heads of biceps are not rare.

The page uses the axes described in [Joints and their classification](joint-classification.md). *Appendicular skeleton* gives the bony landmarks on which muscles act, and *Sliding filament mechanism* explains where the pull comes from.
