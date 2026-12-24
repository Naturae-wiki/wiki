---
id: pathology/haemodynamic-disorders/embolism
title: "Embolism"
summary: "Blockage of a vessel by material carried in the blood, most often a detached thrombus but also fat, air or amniotic fluid, and the different effects of venous and arterial emboli."
prerequisites: [pathology/haemodynamic-disorders/thrombosis]
tags: [pathology, embolism, thromboembolism, haemodynamics, pulmonary-embolism]
aliases: [embolia, tromboembolia]
references:
  - title: "Embolism"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Embolism"
    license: "CC-BY-SA-4.0"
    note: "Definition; kinds by material and origin; anterograde, retrograde and paradoxical emboli; patent foramen ovale; cardiac sources; end circulation in brain and heart."
  - title: "Pulmonary embolism"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pulmonary_embolism"
    license: "CC-BY-SA-4.0"
    note: "About 90% of emboli from proximal deep vein thrombosis; saddle embolus; right ventricle as low-pressure pump; infarction and collateral circulation; ventilation without perfusion."
  - title: "Fat embolism syndrome"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fat_embolism_syndrome"
    license: "CC-BY-SA-4.0"
    note: "Causes (femur and pelvic fractures and others), mechanical and biochemical theories, classic triad, onset 12 hours to 3 days, fat globules found in 67% of orthopaedic trauma."
  - title: "Air embolism"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Air_embolism"
    license: "CC-BY-SA-4.0"
    note: "Venous and arterial gas embolism, air lock, subatmospheric neck veins, pulmonary barotrauma, decompression bubbles filtered by the lungs, reported volumes, crossing via PFO."
  - title: "Amniotic fluid embolism"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Amniotic_fluid_embolism"
    license: "CC-BY-SA-4.0"
    note: "Entry of amniotic fluid during labour or soon after; mechanical and inflammatory mechanisms; phases ending in coagulopathy; about 1 in 20,000 births."
  - title: "Hagen–Poiseuille equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hagen%E2%80%93Poiseuille_equation"
    license: "CC-BY-SA-4.0"
    note: "Laminar flow of a Newtonian fluid in a long tube; flow proportional to radius to the fourth power; resistance analogy with Ohm's law; failure near entrances and in turbulence."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An **embolus** is a mass of material that travels in the bloodstream from where it formed or entered to a place where it gets stuck, and **embolism** is the lodging of that mass in a vessel, blocking the flow partly or completely. The picture to keep in mind is a piece of debris carried down a branching system of pipes that get narrower and narrower: sooner or later it reaches a pipe too small to let it through, and everything downstream of that point loses its supply. Most emboli are fragments of a thrombus that has broken loose, which is why the page on *[Thrombosis](thrombosis.md)* lists embolisation among the fates of a thrombus; but fat, gas bubbles, amniotic fluid, infected material and foreign bodies can travel and block vessels in the same way. This page describes what emboli are made of, where they go, how they reduce flow, and why the same event can be trivial in one place and fatal in another.

## Kinds of embolus

Emboli are classified in three complementary ways.

**By material.** A detached blood clot gives a **thromboembolism**, by far the most common kind. Globules of fat give a **fat embolism**; bubbles of air or another gas, a **gas embolism**; amniotic fluid entering the mother's circulation, an **amniotic fluid embolism**; a fragment of a catheter or other foreign object, a **foreign-body embolism**. An embolus can also carry microorganisms: a **septic embolus** may break off from the infected vegetations of endocarditis, so that it blocks a vessel and seeds infection where it lands.

**By the circulation it travels in.** A **venous embolus** starts in a systemic vein, most often as part of a deep vein thrombosis, and travels towards the heart. An **arterial embolus** starts in the left side of the heart or in an artery and travels away from it, into the systemic circulation.

**By direction.** Almost all emboli move with the blood (**anterograde**). A few move against it (**retrograde**), which is possible only where pressure is low, as in some veins, or where the embolus is heavy. A **paradoxical** (crossed) embolus starts in the veins but ends in a systemic artery, because it passes from the right to the left side of the heart through an opening such as a patent foramen ovale, which is present in roughly a quarter of adults.

Not every embolism is harmful by accident: in **therapeutic embolisation** material is placed in a vessel on purpose, to stop bleeding or to cut off the blood supply of a tumour.

## Where emboli lodge

Because the circulation is two loops in series, where an embolus ends up follows from where it starts.

**Venous emboli go to the lungs.** Systemic veins merge into ever larger vessels on their way to the right heart, so a fragment that broke off in a leg vein meets no vessel narrow enough to stop it until it has passed through the right atrium and ventricle into the pulmonary arteries, which branch and narrow again. This is **pulmonary embolism**; about nine in ten pulmonary emboli come from a deep vein thrombosis above the knee. A large embolus may straddle the division of the main pulmonary artery into its right and left branches, a so-called **saddle embolus**; smaller ones are carried further and block peripheral branches.

**Arterial emboli go anywhere downstream of the left heart.** The usual sources are a thrombus in the left atrium of a heart in atrial fibrillation, a thrombus on the wall of the left ventricle after a myocardial infarction (especially of the anterior wall), the vegetations of endocarditis, and thrombi in large arteries such as the carotids. They can lodge in any organ supplied by systemic arteries, the brain, the kidneys and the limbs among them. The damage depends on whether the blocked artery has alternative routes: the brain and the heart rely largely on **end arteries**, vessels whose territory has little or no back-up supply, so emboli there are particularly likely to cause infarction, the death of tissue from lack of blood.

**Paradoxical emboli** break the rule that venous emboli stop in the lungs. If pressure on the right side of the heart rises above that on the left, for example when blocked pulmonary vessels raise the load on the right heart, a venous embolus can slip through a patent foramen ovale and reach the brain.

## Why a blockage cuts flow so sharply

An embolus acts as a local narrowing, or a complete plug, in a tube that carries a viscous fluid. A simple physical model shows why even partial blockages matter.

For steady laminar flow of a Newtonian fluid through a long rigid tube, the **Hagen–Poiseuille law** relates the volume flow rate $Q$ (in $\mathrm{m^3/s}$) to the pressure difference $\Delta p$ (in $\mathrm{Pa}$) between its ends:

$$
Q = \frac{\pi r^4\,\Delta p}{8\,\mu L},
$$

where $r$ is the radius of the tube, $L$ its length and $\mu$ the dynamic viscosity of the fluid (in $\mathrm{Pa\,s}$). By analogy with Ohm's law, the ratio $\Delta p / Q$ is the **hydraulic resistance**,

$$
R = \frac{8\,\mu L}{\pi r^4}.
$$

Two rules for combining resistances follow from what the flow has to do. Segments **in series** carry the same flow, and their pressure drops add, so their resistances add: $R = R_1 + R_2$. Vessels **in parallel** share the same pressure difference, and their flows add, so their conductances $1/R$ add.

**An embolus in one artery.** Take an arterial segment of length $L$ and normal radius $r_0$, with resistance $R_0$. Suppose an embolus narrows a fraction $\varphi$ of its length to radius $r = s\,r_0$, with $0 < s \le 1$. The narrowed stretch has length $\varphi L$ and resistance $\varphi R_0 / s^4$; the rest has resistance $(1-\varphi) R_0$. In series,

$$
R = R_0\left[(1-\varphi) + \frac{\varphi}{s^4}\right],
\qquad
\frac{Q}{Q_0} = \frac{1}{(1-\varphi) + \varphi\, s^{-4}}
$$

at the same driving pressure. The fourth power is the heart of the matter: halving the radius multiplies the resistance of that stretch by $2^4 = 16$.

**Emboli in a parallel bed.** The pulmonary arteries divide into a huge number of parallel branches. Model the bed as $n$ identical vessels of resistance $R_v$, so $R_0 = R_v / n$. If emboli block a fraction $f$ of them completely, only $n(1-f)$ remain, and

$$
\frac{R}{R_0} = \frac{1}{1-f}.
$$

The whole output of the right ventricle still has to pass through the lungs, so at the same flow the pressure drop across the lungs rises by the same factor, and the right ventricle has to generate the extra pressure. This is the physical reason a large pulmonary embolism strains the right ventricle, a pump built for low pressures that cannot simply match a sudden rise in load.

![Left: flow through an artery at a fixed driving pressure, as a fraction of normal, against the radius left open by an embolus, when the embolus narrows one tenth of the segment's length (solid, circle) or the whole length (dashed, square); at half the radius the flow is 0.40 and 0.0625 of normal. Right: resistance of a bed of identical parallel vessels when a fraction f is blocked, rising as 1 over 1 minus f, doubling at f = 0.5 and quadrupling at f = 0.75.](../../../figures/pathology/haemodynamic-disorders/embolus-flow-resistance.svg)

The figure plots both formulas. On the left, a short embolus barely affects flow while most of the radius stays open (flow is still 87 % of normal at $s = 0.8$), and then the flow falls steeply, to 40 % at half the radius; on the right, resistance climbs slowly at first and then without limit as the last open vessels are blocked.

## Worked example

Consider an embolus that lodges in an artery and narrows a stretch one tenth as long as the segment it sits in ($\varphi = 0.1$).

- If it leaves half the radius open ($s = 0.5$): $s^{-4} = 16$, so $Q/Q_0 = 1/(0.9 + 1.6) = 0.40$. Flow falls to 40 % of normal.
- If it leaves 30 % of the radius open ($s = 0.3$): $s^{-4} \approx 123.5$, so $Q/Q_0 = 1/(0.9 + 12.35) \approx 0.075$, about 7.5 % of normal.
- Flow is halved when $0.9 + 0.1\,s^{-4} = 2$, that is $s^{-4} = 11$ and $s = 11^{-1/4} \approx 0.55$.

Had the whole segment been narrowed to half its radius ($\varphi = 1$), flow would fall to $0.5^4 = 0.0625$ of normal. A short embolus is therefore tolerated surprisingly well while it leaves a reasonable channel, and becomes critical quickly once it fills most of the lumen, as when a fragment wedges into a branch narrower than itself.

For the lungs, emboli blocking half the parallel branches ($f = 0.5$) double the resistance of the bed, and blocking three quarters ($f = 0.75$) quadruples it.

**Checks.** With no narrowing ($s = 1$ or $\varphi = 0$) both formulas give $Q = Q_0$; as $s \to 0$ the flow tends to zero, a complete plug; with $f = 0$ the resistance is unchanged, and as $f \to 1$ it diverges. Dimensionally, $\mu L / r^4$ has units $\mathrm{Pa\,s \cdot m / m^4} = \mathrm{Pa\,s/m^3}$, and $\Delta p / R$ then has units $\mathrm{m^3/s}$, a volume flow rate, as it should.

**Limits of the model.** Poiseuille's law assumes a long, straight, rigid tube and steady laminar flow of a Newtonian fluid. Blood is pulsatile and not strictly Newtonian, vessels are elastic, and the law fails close to an entrance and where flow turns turbulent; at a short constriction the blood must also accelerate, which adds a further pressure drop. The real lung is not a fixed set of identical tubes either: open vessels can widen and closed ones can be recruited. The model gives the shape of the dependence, not clinical thresholds.

## Emboli that are not blood clots

**Fat.** After fractures of long bones, especially the femur, and of the pelvis, and less often after orthopaedic surgery, pancreatitis, liposuction and other causes, globules of fat enter the venous blood and lodge in the pulmonary capillaries. One explanation is mechanical: pressure in the marrow cavity pushes marrow fat into torn veins. Another is biochemical: fat is broken down into free fatty acids that injure capillaries in the lungs and elsewhere, which would also account for cases without trauma. Some globules pass through the lung capillaries or a patent foramen ovale into the systemic circulation. The resulting **fat embolism syndrome**, with breathing difficulty, neurological signs and a rash of small skin haemorrhages (petechiae), typically develops 12 hours to 3 days after the injury.

**Gas.** Air can enter an opened vein where the pressure gradient favours it, for instance a vein of the neck above the level of the heart, where pressure may be below atmospheric, or through a catheter or during surgery. Venous gas travels to the right heart and pulmonary arteries; a large volume can form an **air lock** that obstructs outflow from the right heart. **Arterial gas embolism** is more dangerous, because a bubble in a cerebral or coronary artery directly stops the flow to the tissue it supplies; case reports suggest that about 2 mL in a cerebral artery can be fatal. Causes include overexpansion of the lungs when a diver ascends holding their breath. The bubbles of decompression sickness form mainly in the veins and are usually filtered out by the lung capillaries, unless they cross into the arteries through a patent foramen ovale.

**Amniotic fluid.** Rarely, about once in 20,000 births, amniotic fluid enters the maternal circulation during labour, delivery or soon after. The fluid reaches the pulmonary circulation, but the illness is thought to involve an inflammatory, anaphylaxis-like reaction as well as obstruction. A characteristic later phase is widespread activation of coagulation with bleeding, because amniotic fluid contains tissue factor; that process is the subject of the page on *Disseminated intravascular coagulation*.

## Common mistakes

- **Thrombus and embolus are not the same thing.** A thrombus forms where it is found; an embolus formed somewhere else and travelled.
- **Not every embolus is a clot.** Fat, gas, amniotic fluid, infected vegetations and foreign material all embolise, with different mechanisms of damage.
- **Venous emboli do not reach the brain**, except through a right-to-left shunt: as paradoxical emboli through an opening in the heart, or, for small fat globules and gas bubbles, through the lung capillaries or shunts in the lungs. A stroke from embolism usually means an arterial or cardiac source.
- **Fat in the blood is not the same as fat embolism syndrome.** Fat globules are found in about two thirds of people with orthopaedic trauma, but only a minority develop the syndrome.
- **A pulmonary embolus does not always cause infarction of lung.** Larger emboli lodged centrally often do not, thanks to collateral circulation; small emboli in peripheral branches are more likely to.

## Place in the wiki

This page builds on *[Thrombosis](thrombosis.md)*, which explains how the commonest emboli form, and especially why venous thrombi, with a long tail loosely attached, so often break off. It leads to *Infarction*, the death of tissue deprived of blood that an embolus in an end artery so often causes, and to *Disseminated intravascular coagulation*, which can follow amniotic fluid embolism. The flow argument used here, resistance rising with the inverse fourth power of the radius, returns wherever vessels narrow, from atherosclerosis to the control of blood pressure by small arteries.
