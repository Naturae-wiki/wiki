---
id: topology/algebraic-topology/classification-of-surfaces
title: "Classification of surfaces"
summary: "Every closed surface is a sphere, a sum of tori or a sum of projective planes, told apart by two invariants."
prerequisites: [topology/algebraic-topology/simplicial-complexes-and-euler-characteristic]
tags: [algebraic-topology, surfaces, genus]
aliases: [classificazione delle superfici, superfici compatte, somma connessa]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Surface (topology)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Surface_(topology)"
    license: "CC-BY-SA-4.0"
    note: "Statement of the classification, polygon words, connected sum and its Euler characteristic, three projective planes against torus plus projective plane."
---

A surface is a space that looks like a plane near each point. Among those that are closed up on themselves, with no edge and no escape to infinity, the possibilities can be listed completely. Start from a sphere and attach handles, or start from a sphere and sew in Möbius bands. Nothing else occurs, and two invariants that can be read from any triangulation decide which case you have.

## The statement

A **closed surface** is a compact, connected Hausdorff space in which every point has a neighbourhood homeomorphic to an open disc of $\mathbb R^2$. In this page the word surface has this meaning.

The **connected sum** $M\#N$ is obtained by removing an open disc from each surface and gluing the two boundary circles. The result does not depend, up to homeomorphism, on the choices made for closed surfaces; we quote this fact. The sphere $S^2$ is neutral: removing a disc from it leaves a disc, which fills the hole again.

**Theorem.** Every closed surface is homeomorphic to exactly one of

- the sphere $S^2$;
- a connected sum of $g\ge1$ tori, $gT$;
- a connected sum of $k\ge1$ projective planes, $kP$.

Two closed surfaces are homeomorphic if and only if they have the same [Euler characteristic](simplicial-complexes-and-euler-characteristic.md) and are both orientable or both non-orientable.

We use one deep fact without proof: each closed surface has a finite triangulation. The rest is a game with polygons.

## Surfaces as words

Take the triangles of a triangulation and assemble them in the plane one at a time, each new one glued along a single edge to the part already built. Since the surface is connected, all can be used. The result is a polygon whose sides are still to be glued in pairs. Name each pair with a letter, give it a direction, and read the boundary: $x$ for a side followed along its direction, $x^{-1}$ against it. A surface becomes a cyclic word in which each letter occurs twice. Conversely, gluing a polygon by any such word gives a closed surface: around each identified corner the angles close up into a disc. This is a [quotient](../general-topology/subspaces-products-and-quotients.md) of a disc. For instance
$$
aa^{-1}:\ S^2,\qquad aa:\ P,\qquad aba^{-1}b^{-1}:\ T,\qquad abab^{-1}:\ \text{Klein bottle}.
$$

![Four polygons with paired sides. Sides with the same colour and letter are glued so that the arrows match. The word is read counterclockwise from the lower right corner; the third one is $cc$ with $c=ab$.](../../../figures/topology/algebraic-topology/polygon-words.svg)

Capital letters $A,B,\dots$ stand for blocks of letters, possibly empty, and $A^{-1}$ is the block read backwards. One may cut the polygon along a diagonal $y$ and glue the two parts along another pair of sides. If $y$ replaces a block containing $x$ once, with the other $x$ outside the block, this amounts to solving for $x$ and substituting.

**Rule 1 (twisted pair).** $xAxB\sim yy\,A^{-1}B$. *Proof.* Cut along $y=xA$. The second part reads $y\,xB$. From $x=yA^{-1}$ we get $yyA^{-1}B$.

**Rule 2 (linked pairs).** $xAyBx^{-1}Cy^{-1}D\sim wvw^{-1}v^{-1}\,BADC$. *Proof.* Put $u=xAy$, so $y^{-1}=u^{-1}xA$ and the word is $uBx^{-1}Cu^{-1}x\,AD$. Put $v=Bx^{-1}C$, so $x=Cv^{-1}B$ and the word is $uvu^{-1}C\,v^{-1}BAD$. Put $w^{-1}=u^{-1}C$, so $u=Cw$ and the word is $C\,wvw^{-1}v^{-1}BAD$. Rotate $C$ to the end.

**Rule 3 (sums).** If $A$ and $B$ are non-empty and no letter of $A$ occurs in $B$, then $AB$ is the connected sum of the surfaces with words $A$ and $B$. *Proof.* Cut along the diagonal $c$ separating $A$ from $B$. In the part with boundary $Ac^{-1}$, glue the sides of $A$. The side $c$ is all the boundary that remains, and the boundary of a compact surface consists of circles, so the ends of $c$ have been glued together. Filling this circle with a disc gives the surface of $A$. The same holds for $B$.

**Rule 4 (unlinked pair).** If no letter of $A$ occurs in $B$ and both are non-empty, $xAx^{-1}B$ is also the connected sum of the surfaces $A$ and $B$. *Proof.* Gluing $x$ gives a cylinder with $A$ along one end and $B$ along the other. Cutting the cylinder in the middle leaves the polygon $A$ with a disc removed and the polygon $B$ with a disc removed. If $A$ is empty and $B$ is not, the sides $xx^{-1}$ fold together and the word is $B$; likewise with $A$ and $B$ exchanged.

## Reduction to the list

*Every surface is a connected sum of copies of $S^2$, $T$ and $P$.* Use induction on the number $n$ of letters. For $n=1$ the word is $aa^{-1}$ or $aa$. Let $n>1$.

- If some letter occurs twice with the same exponent, Rules 1 and 3 give $P\#M'$, where $M'$ has $n-1$ letters.
- Otherwise, if two pairs are linked, that is they alternate around the polygon, Rules 2 and 3 give $T\#M'$ with $M'$ on $n-2$ letters, or $T$ itself if $n=2$.
- Otherwise each pair $x,x^{-1}$ separates the other letters, and Rule 4 gives a sum of two surfaces with fewer letters, or a shorter word.

Spheres can be dropped. If both tori and projective planes appear, the following identity removes the tori one by one.

**Lemma.** $T\#P\cong P\#P\#P$. *Proof.* Read Rule 1 backwards on $cc\,(ab)(a^{-1}b^{-1})$: it is equivalent to $x\,b^{-1}a^{-1}\,x\,a^{-1}b^{-1}$. Write $\beta=b^{-1}$, $\alpha=a^{-1}$. The cyclic word is $\beta\,(\alpha x\alpha)\,\beta\,x$, and Rule 1 gives $yy\,\alpha^{-1}x^{-1}\alpha^{-1}x$. Rule 1 for the letter $\alpha^{-1}$, with $A=x^{-1}$ and $B=x\,yy$, gives $zz\,xx\,yy$. $\blacksquare$

## Telling them apart

Removing an open triangle from each of $M$ and $N$ lowers each $\chi$ by one, and the circle along which they are glued has $\chi=3-3=0$. By inclusion and exclusion
$$
\chi(M\#N)=\chi(M)+\chi(N)-2 .
$$
With $\chi(S^2)=2$, $\chi(T)=0$, $\chi(P)=1$ this gives
$$
\chi(gT)=2-2g,\qquad\chi(kP)=2-k .
$$
Different $g$ give different values, and so do different $k$. But $\chi(gT)=\chi(2gP)$, so a second invariant is needed. A surface is *orientable* if its triangles can be given senses of rotation that induce opposite directions on each common edge. For a word this means that each letter occurs once with each exponent: this is so for $gT$ and fails for $kP$. That $\chi$ and orientability depend on the surface and not on the triangulation is again quoted; the tool for proving it is [homology](homology.md). $\blacksquare$

## Worked example

Glue the sides of a hexagon by the word $abca^{-1}b^{-1}c$. The letter $c$ has the same exponent twice, so the surface is non-orientable. Following the corners through the gluings one finds that all six become one point, so
$$
\chi=1-3+1=-1=2-k,\qquad k=3 .
$$
*Check by the rules.* The cyclic word is $c\,(ab)\,c\,(a^{-1}b^{-1})$, which Rule 1 turns into $yy\,b^{-1}a^{-1}a^{-1}b^{-1}$. By rotation inside the second summand this is $yy$ plus $b^{-1}b^{-1}a^{-1}a^{-1}$: three projective planes. Changing one exponent, $abca^{-1}b^{-1}c^{-1}$ has two classes of corners and $\chi=2-3+1=0$. No letter is twisted, so this hexagon gives the torus.

## Common mistakes and where it leads

- *Using $\chi$ alone.* The torus and the Klein bottle $2P$ both have $\chi=0$.
- *Counting corners by eye.* A polygon with $2n$ sides has one face and $n$ edges, but the number of vertices must be worked out from the gluing.
- *Dropping compactness.* The plane and the open Möbius band are not on the list.
- *Cancelling in sums.* $T\#P\cong 2P\#P$, although $T\not\cong2P$.

The number $g$ is the *genus*. It controls complex curves in *Riemann surfaces* and total curvature in the *Gauss-Bonnet theorem*, while the polygon word, when all corners become one point, gives the single relation of the [fundamental group](fundamental-group.md).
