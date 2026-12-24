---
id: algebra/linear-algebra/linear-operators
title: Linear operators
summary: Linear maps between vector spaces and their representation as matrices in a chosen basis.
prerequisites: [algebra/linear-algebra/bases-and-dimension]
tags: [linear-algebra, operators, matrices]
aliases: [operatori lineari, applicazioni lineari, trasformazioni lineari]
references:
  - title: "Rank–nullity theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rank%E2%80%93nullity_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement for a finite-dimensional domain and the proof by extending a basis of the kernel."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A linear operator is a function between vector spaces that respects addition and scaling: the image of a sum is the sum of the images, and the image of a stretched vector is the stretched image. The picture to keep in mind is a grid of the plane that is rotated, stretched or sheared as a whole, so that straight lines stay straight, parallel lines stay parallel and the origin stays put. Because of this rigidity, an operator is completely fixed by what it does to the vectors of a [basis](bases-and-dimension.md). Once bases are chosen it becomes a matrix, and composition of operators becomes matrix multiplication. Most of physics that can be solved exactly is linear at heart, and this page sets up the language for it.

## Definition

A map $A: V \to W$ between vector spaces over the same field is linear if for all $\vec u,\vec v\in V$ and scalars $a,b$
$$
A(a\vec u + b\vec v) = a\,A\vec u + b\,A\vec v .
$$
In particular, taking $a=b=0$ gives $A\vec 0 = \vec 0$. When $W = V$ we call $A$ a linear operator on $V$; many books use "linear map" and "linear operator" interchangeably. Rotations, projections, reflections, differentiation $\dd/\dd x$ on polynomials and multiplication by $x$ on functions are all linear. The translation $\vec v \mapsto \vec v + \vec c$ with $\vec c\neq\vec 0$ is not, since it moves the origin; neither is $\vec v\mapsto|\vec v|$, since $|\vec u+\vec v|\neq|\vec u|+|\vec v|$ in general.

Linear maps can be added and scaled, $(A+B)\vec v = A\vec v+B\vec v$ and $(cA)\vec v = c\,A\vec v$, so the linear maps from $V$ to $W$ themselves form a vector space. They can also be composed: $(BA)\vec v = B(A\vec v)$ applies $A$ first.

## Matrix representation

Let $\{\vec e_j\}$ be a basis of $V$ (dimension $n$) and $\{\vec f_i\}$ a basis of $W$ (dimension $m$). Since $A\vec e_j \in W$ it can be expanded: $A\vec e_j = \sum_i A_{ij}\,\vec f_i$. The $m\times n$ array $A_{ij}$ is the matrix of $A$: **column $j$ holds the components of the image of $\vec e_j$**. For $\vec v = \sum_j v^j\vec e_j$, linearity gives
$$
A\vec v = \sum_j v^j A\vec e_j = \sum_j v^j \sum_i A_{ij}\vec f_i
\quad\Longrightarrow\quad
(A\vec v)^i = \sum_j A_{ij}\,v^j ,
$$
the ordinary matrix–vector product. Applying $B$ after $A$ and repeating the same step gives $(BA)\vec e_k = \sum_j A_{jk} B\vec f_j = \sum_i\big(\sum_j B_{ij}A_{jk}\big)\vec g_i$, so composition corresponds to the matrix product $(BA)_{ik} = \sum_j B_{ij}A_{jk}$. This is the reason matrix multiplication is defined the way it is, and also why it is not commutative: doing two things in a different order usually gives a different result.

**Example: differentiation.** On polynomials of degree at most $2$, with basis $\{1, x, x^2\}$, the operator $D=\dd/\dd x$ sends $1\mapsto 0$, $x\mapsto 1$ and $x^2\mapsto 2x$. Writing those images as columns,
$$
D = \begin{pmatrix}0&1&0\\0&0&2\\0&0&0\end{pmatrix}.
$$
The polynomial $5-3x+4x^2$ has components $(5,-3,4)$, and $D$ sends them to $(-3,8,0)$, that is $-3+8x$: the derivative, as it should be. Also $D^3 = 0$, since three derivatives kill any quadratic.

## Change of basis

If a new basis of $V$ is $\vec e'_j = \sum_i S_{ij}\vec e_i$ with $S$ invertible, a vector's old components are $v = S\,v'$. The operator acts on old components with $A$, and to get back to new components we apply $S^{-1}$, so the matrix of $A$ in the new basis is
$$
A' = S^{-1} A\, S .
$$
Matrices related this way are called similar; they represent the same operator. Quantities that do not depend on the basis, such as the trace $\operatorname{tr}A = \sum_i A_{ii}$ and the determinant $\det A$, are properties of the operator itself: $\det(S^{-1}AS)=\det S^{-1}\det A\det S=\det A$, and $\operatorname{tr}(S^{-1}AS)=\operatorname{tr}(AS\,S^{-1})=\operatorname{tr}A$ by the cyclic property of the trace.

**Example: rotation.** Let $R_\theta$ rotate vectors of $\mathbb{R}^2$ counterclockwise by $\theta$. It sends $\vec e_1 = (1,0)$ to $(\cos\theta,\sin\theta)$ and $\vec e_2=(0,1)$ to $(-\sin\theta,\cos\theta)$, so
$$
R_\theta = \begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}.
$$
For $\theta = 90^\circ$ this is $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, which sends $(2,1)$ to $(-1,2)$. Check of a limit: $\theta\to0$ gives the identity matrix, and $\det R_\theta = \cos^2\theta+\sin^2\theta = 1$ for every $\theta$, as it must be for a map that preserves areas.

**Example: a better basis.** The operator with matrix $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ in the standard basis looks like a stretch mixed with a shear. In the basis $\vec e'_1=(1,1)$, $\vec e'_2=(1,-1)$, so $S=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, a direct calculation gives
$$
A' = S^{-1}AS = \begin{pmatrix}3&0\\0&1\end{pmatrix}.
$$
In the new basis the operator simply stretches the diagonal direction by $3$ and leaves the anti-diagonal alone. The invariants agree: $\operatorname{tr}A = 4 = 3+1$ and $\det A = 3 = 3\cdot 1$. Geometrically, $\det A$ is the factor by which areas are multiplied: the unit square goes to a parallelogram with sides $(2,1)$ and $(1,2)$, whose area is $2\cdot2-1\cdot1=3$.

![The operator with matrix rows (2, 1) and (1, 2) maps the unit square to a parallelogram of area 3; the basis vectors go to the columns (2, 1) and (1, 2), the diagonal direction is stretched by 3 and the anti-diagonal direction is unchanged](../../../figures/algebra/linear-algebra/linear-operator-parallelogram.svg)

The figure shows the last example. The images of the basis vectors are the columns of the matrix, and they span the image of the unit square. The two dashed directions are special: along them the operator acts as a plain multiplication, which is the idea behind [eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md).

## Kernel and image

The kernel $\ker A = \{\vec v : A\vec v=\vec 0\}$ and the image $\operatorname{im}A = \{A\vec v\}$ are subspaces of $V$ and $W$. If $V$ is finite-dimensional, the **rank–nullity theorem** states
$$
\dim\ker A + \dim\operatorname{im}A = \dim V .
$$
*Proof.* Take a basis $\vec u_1,\dots,\vec u_k$ of $\ker A$ and extend it to a basis of $V$ by adding $\vec v_1,\dots,\vec v_r$. Every image $A\vec v$ is a combination of the $A\vec v_j$, because the $A\vec u_i$ vanish, so the $A\vec v_j$ span the image. They are also independent: if $\sum c_jA\vec v_j=\vec 0$ then $\sum c_j\vec v_j$ lies in the kernel, so it is a combination of the $\vec u_i$, and independence of the full basis forces every $c_j=0$. Hence $\dim\operatorname{im}A=r$ and $k+r=\dim V$. $\square$

For the differentiation example, the kernel is the constants (dimension $1$) and the image is the polynomials of degree at most $1$ (dimension $2$), and $1+2=3$. An operator on a finite-dimensional space is invertible exactly when its kernel is $\{\vec 0\}$, which is the same as $\det A \ne 0$: by rank–nullity a trivial kernel means the image is all of $V$.

## Common mistakes

- **Calling an affine map linear.** The function $y=mx+c$ of school algebra is linear in the sense of operators only when $c=0$. A map that does not send $\vec 0$ to $\vec 0$ cannot be linear.
- **Rows instead of columns.** The images of the basis vectors go in the columns. Writing them as rows gives the transpose, which is a different operator unless the matrix is symmetric.
- **Assuming operators commute.** With $P=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ (projection onto the $x$-axis) and $R_{90^\circ}$, $PR$ and $RP$ are different matrices: projecting then rotating gives a vector along $y$, rotating then projecting gives one along $x$.
- **Confusing the operator with its matrix.** Two different-looking matrices may be the same operator in different bases, as in the example above; only basis-independent quantities say something about the operator itself.
- **Carrying finite-dimensional facts to infinite dimensions.** On sequences, the right shift $(x_1,x_2,\dots)\mapsto(0,x_1,x_2,\dots)$ has trivial kernel but is not onto, so it has no inverse. Infinite-dimensional operators, such as those of quantum mechanics, need the extra care described in [bounded and unbounded operators](../../analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md).

## Use in physics

Observables in quantum mechanics are operators on a [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md), symmetry transformations such as rotations are operators, and the linearized equations of motion for coupled oscillators are matrix equations, as in [normal modes](../../mechanics/oscillations/normal-modes.md). The [inertia tensor](../../mechanics/rigid-body/inertia-tensor.md) is the linear operator that turns angular velocity into angular momentum. Their special directions are found through [eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md), and choosing a basis of them is [diagonalization](diagonalization.md). An operator that preserves lengths is orthogonal or unitary, discussed in [Hermitian, unitary and orthogonal matrices](hermitian-unitary-orthogonal-matrices.md).
