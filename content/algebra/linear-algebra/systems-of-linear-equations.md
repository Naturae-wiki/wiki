---
id: algebra/linear-algebra/systems-of-linear-equations
title: "Systems of linear equations"
summary: "Gaussian elimination, pivots and free variables, and the three cases of none, one or infinitely many solutions."
prerequisites: []
tags: [linear-algebra, gaussian-elimination]
aliases: [sistemi lineari, eliminazione di Gauss, metodo di Gauss]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Understanding Linear Algebra"
    author: "D. Austin"
    url: "https://github.com/davidaustinm/ula"
    license: "CC-BY-4.0"
    note: "Sections 1.2 and 1.4: row operations, reduced row echelon form, pivot positions, the inconsistency criterion and uniqueness."
---

A linear equation puts a condition on some unknowns using nothing more than multiplication by fixed numbers and addition. A system asks for values that meet several such conditions at once. The way to solve one is to replace it, step by step, with a simpler system that has the same solutions, until the answer can be read off. Done in a fixed order, this is Gaussian elimination. It settles more than a single problem: it shows that a system over the real numbers has no solution, one solution, or infinitely many, and that nothing in between can happen.

## Systems and augmented matrices

A system of $m$ linear equations in $n$ unknowns $x_1,\dots,x_n$ is
$$
\begin{aligned}
a_{11}x_1+\dots+a_{1n}x_n&=b_1,\\
&\;\;\vdots\\
a_{m1}x_1+\dots+a_{mn}x_n&=b_m,
\end{aligned}
$$
where the coefficients $a_{ij}$ and the right-hand sides $b_i$ are given real numbers. A solution is a list $(x_1,\dots,x_n)$ that satisfies every equation. The system is **consistent** if it has at least one solution, and **homogeneous** if every $b_i$ is zero; a homogeneous system is always consistent, because all zeros solve it.

The names of the unknowns play no part in the calculation, so we keep the numbers alone, in the augmented matrix $(A\,|\,b)$: one row per equation, one column per unknown, and a last column for the right-hand sides.

For two unknowns, an equation whose coefficients are not both zero is a line in the plane, and a solution of the system is a point common to all the lines. Two lines can cross, be parallel, or coincide.

![Three systems of two equations in two unknowns. Left: the lines cross at one point. Middle: parallel lines, no solution. Right: both equations describe the same line, infinitely many solutions](../../../figures/algebra/linear-algebra/two-line-systems.svg)

## Row operations keep the solutions

Three elementary row operations are allowed:

1. swap two rows;
2. multiply a row by a number $c\neq0$;
3. add to a row a multiple of a different row.

**Proposition.** An elementary row operation does not change the set of solutions.

*Proof.* If a list satisfies the old equations, it satisfies the new ones, since each new equation is an old one, a multiple of an old one, or a sum of multiples of old ones. So no solution is lost. Each operation is also undone by an operation of the same type: swap again, multiply by $1/c$, or subtract the multiple that was added. Applying the first remark to the reverse operation shows that every solution of the new system solves the old one, so none is gained. $\square$

The condition $c\neq0$ matters. Multiplying $x=3$ by $0$ gives $0=0$, which every number satisfies.

## Elimination, pivots and free variables

A matrix is in **row echelon form** if its zero rows are at the bottom and the first nonzero entry of each other row, called its **pivot**, lies strictly to the right of the pivot of the row above. Every matrix can be brought to this form:

- find the first column with a nonzero entry, and swap rows to bring such an entry to the top;
- subtract multiples of the top row from the rows below, so that the entries under the pivot become zero;
- leave the top row alone and repeat on the rows below it.

Each round deals with one row, so the procedure stops after at most $m$ rounds. If we also scale each pivot to $1$ and clear the entries above it, we reach the *reduced* row echelon form.

Unknowns whose column in the coefficient part contains a pivot are **pivot variables**; the others are **free variables**. If the system is consistent, the free variables can be given any values, and then the pivot variables are found from the last nonzero row upwards. This is back substitution.

## The three cases

**Theorem.** Let an augmented matrix $(A\,|\,b)$ with real entries and $n$ unknowns be brought to row echelon form, and let $r$ be the number of pivots in the coefficient columns.

- If the last column contains a pivot, there is no solution.
- If it does not and $r=n$, there is exactly one solution.
- If it does not and $r<n$, there are infinitely many solutions, described by $n-r$ free parameters.

*Proof.* A pivot in the last column means a row that reads $0=d$ with $d\neq0$, which no list satisfies. Suppose there is no such pivot. Then each nonzero row has its pivot in a coefficient column and reads
$$
p\,x_k+(\text{terms in unknowns after }x_k)=d,\qquad p\neq0 .
$$
Fix any values for the free variables. Starting from the last nonzero row, each equation determines its pivot variable uniquely, by division by $p$, because all later unknowns are already known. The zero rows say $0=0$. So there is exactly one solution for each choice of the free variables. If $r=n$ there is no choice to make, hence one solution. If $r<n$ at least one unknown can take any real value, hence infinitely many. $\square$

**Corollary.** A homogeneous system with more unknowns than equations has a nonzero solution. Indeed it is consistent, and $r\le m<n$, so there is a free variable, which we may set to $1$.

The word "infinitely" uses the fact that there are infinitely many real numbers. The same proof works over any field, but over a finite field with $q$ elements the last case gives $q^{\,n-r}$ solutions.

## A worked example with all three cases

Take two numbers $a,b$ and the system
$$
\left(\begin{array}{rrr|r}1&2&-1&1\\2&5&1&5\\1&1&a&b\end{array}\right).
$$
Subtract twice row 1 from row 2, and row 1 from row 3; then add the new row 2 to row 3:
$$
\left(\begin{array}{rrc|c}1&2&-1&1\\0&1&3&3\\0&-1&a+1&b-1\end{array}\right)
\longrightarrow
\left(\begin{array}{rrc|c}1&2&-1&1\\0&1&3&3\\0&0&a+4&b+2\end{array}\right).
$$

- **One solution**, when $a\neq-4$. For $a=-2$, $b=2$ the last row is $2z=4$, so $z=2$, then $y=3-3z=-3$ and $x=1-2y+z=9$. Check in the original equations: $9-6-2=1$, $18-15+2=5$, $9-3-4=2$.
- **No solution**, when $a=-4$ and $b\neq-2$: the last row reads $0=b+2$.
- **Infinitely many**, when $a=-4$ and $b=-2$. The last row vanishes and $z=t$ is free, so $y=3-3t$ and $x=1-2(3-3t)+t=-5+7t$. The solutions form the line
$$
(x,y,z)=(-5,3,0)+t\,(7,-3,1).
$$

In the last case $(-5,3,0)$ is one particular solution, and $(7,-3,1)$ solves the homogeneous system: $7-6-1=0$, $14-15+1=0$, $7-3-4=0$. This is general. If $p$ solves $Ax=b$, the solutions are exactly the lists $p+h$ with $h$ a solution of $Ax=0$: the difference of two solutions has right-hand side $b-b=0$, and conversely $p+h$ has right-hand side $b+0=b$.

## Common mistakes

- **Counting equations instead of pivots.** Three equations in three unknowns need not have one solution, as the example shows. Fewer equations than unknowns rules out uniqueness, but does not guarantee a solution: $x+y+z=0$ together with $x+y+z=1$ has none.
- **Changing two rows at once, each using the other.** Replacing $R_1$ by $R_1+R_2$ and $R_2$ by $R_2+R_1$ from the *old* rows makes them equal and loses information. Do one operation at a time.
- **Dividing by a letter that may be zero.** Above, dividing by $a+4$ is allowed only after setting aside the case $a=-4$.
- **Using a tiny pivot on a computer.** For $10^{-20}x+y=1$, $x+y=2$, both unknowns are very close to $1$. Eliminating with the pivot $10^{-20}$ in double precision returns $x=0$, $y=1$, because of rounding. Swapping the rows first cures it.

## Where it leads

Writing the system as $Ax=b$ turns elimination into a statement about [matrices](matrices.md), and the case of one solution for every $b$ into the existence of an inverse. For square systems the [determinant](determinants.md) tells that case apart with one number; here it is $a+4$. The number of pivots is the rank, and the number of free variables is the nullity, studied in [rank and nullity](rank-and-nullity.md). The solutions of a homogeneous system are a first example of a [vector space](vector-spaces.md), and the corollary above is the fact on which the notion of [dimension](bases-and-dimension.md) can be built.
