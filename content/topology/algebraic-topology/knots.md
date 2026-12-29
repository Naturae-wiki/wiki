---
id: topology/algebraic-topology/knots
title: "Knots"
summary: "Closed curves in space, Reidemeister moves, and invariants that prove a knot cannot be undone."
prerequisites: [topology/algebraic-topology/homotopy]
tags: [knot-theory, invariants, reidemeister-moves]
aliases: [nodi, teoria dei nodi, mosse di Reidemeister]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Reidemeister move"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Reidemeister_move"
    license: "CC-BY-SA-4.0"
    note: "The three moves and Reidemeister's theorem, up to planar isotopy."
  - title: "Fox n-coloring"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fox_n-coloring"
    license: "CC-BY-SA-4.0"
    note: "Crossing rule, invariance of the number of colourings, link with the dihedral group, the 9 three-colourings of the trefoil, only constant colourings for the (3,5) torus knot."
---

Tie a knot in a string, then glue the two ends together. Can the closed string be brought back to a plain ring without cutting it? If you succeed, the matter is settled by showing the movements. If you fail, you have proved nothing: perhaps you were not clever enough. To prove that a knot cannot be undone one needs a quantity that can be read off from any drawing of the knot, that no movement can change, and that differs from its value for the plain ring. This page builds one such quantity, by colouring drawings, and uses it to show that the trefoil is really knotted.

## What a knot is, and when two are equal

A **knot** is the image $K$ of a continuous injective map from the circle to $\mathbb R^3$. We consider knots made of finitely many straight segments, drawn as smooth curves for beauty; this excludes *wild* knots, which tangle infinitely often near a point. The **unknot** is a flat circle.

The right notion of equality needs care. Ordinary [homotopy](homotopy.md) is too generous: $\mathbb R^3$ is convex, so every closed curve in it can be shrunk to a point by a straight-line homotopy. During such a homotopy the string passes through itself, which is exactly what must be forbidden. So we move the whole space instead of the string alone. Two knots $K$ and $K'$ are **equivalent** if there is a continuous map
$$
H:\mathbb R^3\times[0,1]\to\mathbb R^3
$$
such that $H_0$ is the identity, each $H_s$ is a [homeomorphism](../general-topology/continuous-maps-and-homeomorphisms.md), and $H_1(K)=K'$. This is called an *ambient isotopy*. A knot is **trivial** if it is equivalent to the unknot.

As spaces on their own, all knots are homeomorphic to the circle. What differs is how the circle sits in space.

## Diagrams and Reidemeister moves

Project a knot to a plane. After a small rotation, the shadow crosses itself in finitely many points, at each of which exactly two strands cross. Drawing the lower strand interrupted gives a **diagram**. An **arc** of the diagram is a piece of curve running from one interruption to the next.

A knot has infinitely many diagrams. Three local changes, called **Reidemeister moves**, clearly do not alter the knot:

1. adding or removing a small twist in one strand;
2. sliding one strand completely over another, which creates or removes two crossings;
3. sliding a strand past a crossing of two others, below or above both.

**Reidemeister's theorem.** Two diagrams represent equivalent knots if and only if one can be turned into the other by a finite sequence of these moves and of deformations of the plane.

We quote this theorem without proof. Its use is the following: a quantity computed from a diagram depends on the knot alone, as soon as it is unchanged by each of the three moves. An infinite problem about movements in space has become three small checks.

## Colourings modulo a prime

Fix an odd prime $p$. A **colouring modulo $p$** of a diagram assigns to each arc a number in $\mathbb Z/p$ so that at each crossing, if $y$ is the number of the upper strand and $x,z$ are those of the two lower arcs,
$$
x+z\equiv 2y\pmod p.
$$
Let $c_p(D)$ be the number of colourings of the diagram $D$. Giving the same number to all arcs is always allowed, so $c_p(D)\ge p$.

For $p=3$ the rule reads $x+y+z\equiv0$, because $-2\equiv1$. Three elements of $\mathbb Z/3$ have sum zero exactly when they are all equal or all different. So these are the *three-colourings*: at each crossing one sees one colour or three, never two.

**Theorem.** The number $c_p(D)$ is unchanged by Reidemeister moves. It is therefore an invariant of the knot.

*Proof.* For each move we show that the numbers on the arcs leaving the modified region determine those inside in one and the same way, before and after. The colourings then correspond one to one. At a crossing with upper strand $y$, a lower strand numbered $x$ on one side is numbered $2y-x$ on the other.

*First move.* In a twist, the strand crosses itself. The upper strand has the number $x$ of one of the two ends, so the other end has number $2x-x=x$. Both ends agree, as they do for the untwisted strand.

*Second move.* A strand numbered $x$ passes twice under a strand numbered $y$. It becomes $2y-x$, and then $2y-(2y-x)=x$. It emerges with the number it had. The middle arc has a forced value, so there is exactly one way to fill it in.

*Third move.* Let the top strand be $a$, the middle strand $b$ on one side of $a$ and hence $b'=2a-b$ on the other, and let the bottom strand enter with number $x$. On one side of the crossing it passes under $b$ first and then under $a$:
$$
x\ \longmapsto\ 2b-x\ \longmapsto\ 2a-(2b-x)=2a-2b+x.
$$
After the move it passes under $a$ first and then under $b'$:
$$
x\ \longmapsto\ 2a-x\ \longmapsto\ 2(2a-b)-(2a-x)=2a-2b+x.
$$
The results coincide, and the inner arc is again forced. $\blacksquare$

## Worked example: the trefoil and the figure eight

![Left: the trefoil, whose three arcs can receive three different colours. Right: a twisted diagram of the unknot has a single arc, so a single colour.](../../../figures/topology/algebraic-topology/coloured-trefoil.svg)

*The unknot.* A round circle has one arc and no crossing, so $c_p=p$ for every $p$.

*The trefoil.* There are three arcs $x,y,z$ and three crossings, and at each crossing a different arc is on top. The conditions are
$$
x+z\equiv2y,\qquad x+y\equiv2z,\qquad y+z\equiv2x .
$$
Subtracting the second from the first gives $3(z-y)\equiv0$. Modulo $3$ this says nothing, all three conditions become $x+y+z\equiv0$, and we may choose $x$ and $y$ freely: $c_3=9$. Since $9\ne3$, **the trefoil is not trivial**. Modulo a prime $p\neq3$ we get $z=y$, then $x=y$, and $c_p=p$.

*The figure-eight knot.* It is obtained from three vertical strands by crossing, in turn, the left pair with the left strand on top and the right pair with the right strand on top, twice, and then joining each end to the start in the same position. Starting from numbers $(a,b,c)$, the rule gives
$$
\begin{aligned}
(a,b,c)&\to(2a-b,\ a,\ c)\to(2a-b,\ c,\ 2c-a)\\
&\to(4a-2b-c,\ 2a-b,\ 2c-a)\\
&\to(4a-2b-c,\ 2c-a,\ 4c-4a+b).
\end{aligned}
$$
The last triple must equal $(a,b,c)$. The second entry gives $b=2c-a$; putting this in the first gives $5(a-c)\equiv0$, and the third gives the same condition. So $c_5=25$, while $c_3=3$.

The figure eight is therefore knotted too, although three-colourings do not notice it. And it is different from the trefoil, for which $c_5=5$.

## What an invariant does not say

An invariant works in one direction. Different values prove that two knots are different; equal values prove nothing. With three colours the figure eight looks like the unknot, and it took five to tell them apart. Even the whole family of these numbers does not recognise the unknot. Take three vertical strands, apply five times the passage $(a,b,c)\to(2a-b,\,2a-c,\,a)$, in which the left strand crosses over the other two, and join the ends. The equations then force $a=b=c$ modulo every odd prime, so $c_p=p$; yet this curve, the *torus knot* of type $(3,5)$, is knotted, as the group described next can show (we do not carry this out here).

A stronger invariant is the [fundamental group](fundamental-group.md) of the space around the knot, $\mathbb R^3\setminus K$. For the unknot it is $\mathbb Z$. Colourings are its shadow: each one describes a homomorphism from that group to the symmetries of a regular polygon with $p$ sides, where the arc numbered $x$ goes to a reflection. The rule at a crossing is the statement that reflecting the axis $x$ in the axis $y$ gives the axis $2y-x$.

## Common mistakes and where it leads

- *"I could not undo it, so it is knotted."* A complicated diagram may well be trivial. A proof needs an invariant.
- *Counting crossings of a drawing.* That number changes with the first move. The *smallest* number over all diagrams is an invariant, but it is hard to compute from its definition.
- *Forgetting the constant colourings.* Every diagram has them. A knot is detected by $c_p>p$, not by $c_p>0$.
- *Confusing deformation of the curve with deformation of space.* Pulling a knotted part tighter and tighter until it vanishes in a point keeps the curve injective at each instant, yet it does not extend to an ambient isotopy.

From here one goes to polynomial invariants, such as the *Alexander polynomial* and the *Jones polynomial*, and to *Seifert surfaces*, which connect knots with the [classification of surfaces](classification-of-surfaces.md).
