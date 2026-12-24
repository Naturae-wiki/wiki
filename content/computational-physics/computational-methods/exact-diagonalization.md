---
id: computational-physics/computational-methods/exact-diagonalization
title: "Exact diagonalization"
summary: "Numerical solution of a many-body Hamiltonian by diagonalizing its matrix in a finite basis."
prerequisites: []
tags: [computational-physics, exact-diagonalization, many-body, lanczos, heisenberg-model, hilbert-space]
aliases: [diagonalizzazione esatta, diagonalizzazione esatta dell'hamiltoniana, metodo di Lanczos]
references:
  - title: "Exact diagonalization"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Exact_diagonalization"
    license: "CC-BY-SA-4.0"
    note: "Definition, exponential growth of the basis (2^N for spin-1/2), memory table for dense storage, symmetries and sparse storage, finite-size effects, typical lattice models."
  - title: "Lanczos algorithm"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lanczos_algorithm"
    license: "CC-BY-SA-4.0"
    note: "Krylov subspace and tridiagonal matrix, extreme eigenvalues converging first, only matrix-vector products needed, loss of orthogonality and spurious eigenvalues, Lanczos 1950."
  - title: "Bethe ansatz"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bethe_ansatz"
    license: "CC-BY-SA-4.0"
    note: "Bethe 1931 and Hulthén 1938 exact ground-state energy of the antiferromagnetic Heisenberg chain."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A quantum system with finitely many states is described completely by a Hermitian matrix, its Hamiltonian. Its energy levels are the eigenvalues of that matrix and its stationary states are the eigenvectors. **Exact diagonalization** takes this literally: choose a basis, write the Hamiltonian as a matrix, and let the computer find the eigenvalues and eigenvectors. Nothing is approximated except the rounding of floating-point arithmetic, so the answers are exact for the model as posed. The catch is size. For many interacting particles the number of basis states grows exponentially with the number of particles, and the method runs out of memory after a few dozen spins. The picture to keep in mind is a staircase that doubles in height with every step: exact diagonalization climbs it with brute force, using symmetries and clever algorithms to gain a few more steps, and its results on small systems serve as the benchmark against which every approximate method is tested.

## Statement of the problem

Take a lattice of $N$ sites, each with a local space of dimension $d$ (for a spin-$\tfrac12$ particle $d = 2$, with basis states $|{\uparrow}\rangle$ and $|{\downarrow}\rangle$). The space of the whole system is the [tensor product](../../algebra/linear-algebra/tensor-product.md) of the local spaces, of dimension

$$
D = d^N .
$$

A basis is given by product states such as $|{\uparrow\downarrow\downarrow\uparrow}\rangle$, which on a computer are conveniently stored as the bits of an integer. The Hamiltonian $\hat H$ becomes a $D \times D$ matrix with elements $H_{ab} = \langle a|\hat H|b\rangle$, and because $\hat H$ is Hermitian the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) guarantees real eigenvalues $E_n$ and an orthonormal set of eigenvectors $|\psi_n\rangle$:

$$
\hat H\,|\psi_n\rangle = E_n\,|\psi_n\rangle, \qquad n = 0, 1, \dots, D-1 .
$$

Exact diagonalization means computing some or all of the pairs $(E_n, |\psi_n\rangle)$ to machine precision. Once they are known, any observable follows: ground-state correlations $\langle\psi_0|\hat A|\psi_0\rangle$, thermal averages $\sum_n e^{-E_n/k_BT}\langle\psi_n|\hat A|\psi_n\rangle/Z$ when the full spectrum is available, and the time evolution $|\psi(t)\rangle = \sum_n e^{-iE_nt/\hbar}\,c_n|\psi_n\rangle$ of any initial state with coefficients $c_n = \langle\psi_n|\psi(0)\rangle$.

## The model used here

A standard test case is the spin-$\tfrac12$ antiferromagnetic **Heisenberg ring**,

$$
\hat H = J\sum_{i=1}^{N} \hat{\vec S}_i\cdot\hat{\vec S}_{i+1}, \qquad \hat{\vec S}_{N+1} \equiv \hat{\vec S}_1, \qquad J > 0,
$$

where $\hat{\vec S}_i$ are spin operators in units of $\hbar$, so that $J$ is an energy. Writing $\hat{\vec S}_i\cdot\hat{\vec S}_j = \hat S^z_i\hat S^z_j + \tfrac12\left(\hat S^+_i\hat S^-_j + \hat S^-_i\hat S^+_j\right)$ makes the matrix easy to build. The $z$ part is diagonal: $+\tfrac14 J$ for parallel neighbours and $-\tfrac14 J$ for antiparallel ones. The raising and lowering part swaps an antiparallel pair, $|{\uparrow\downarrow}\rangle \leftrightarrow |{\downarrow\uparrow}\rangle$, with amplitude $\tfrac12 J$, and annihilates a parallel pair. Each basis state is therefore connected to at most $N$ others, so the matrix is very sparse.

## Worked example: two spins by hand

For $N = 2$ with a single bond $J\,\hat{\vec S}_1\cdot\hat{\vec S}_2$, in the basis $|{\uparrow\uparrow}\rangle, |{\uparrow\downarrow}\rangle, |{\downarrow\uparrow}\rangle, |{\downarrow\downarrow}\rangle$ the rules above give

$$
H = J\begin{pmatrix} \tfrac14 & 0 & 0 & 0 \\ 0 & -\tfrac14 & \tfrac12 & 0 \\ 0 & \tfrac12 & -\tfrac14 & 0 \\ 0 & 0 & 0 & \tfrac14 \end{pmatrix}.
$$

The matrix is block diagonal: the two corner states form $1\times 1$ blocks with energy $\tfrac14 J$, and the middle $2\times 2$ block has eigenvalues $-\tfrac14 J \pm \tfrac12 J$, that is $\tfrac14 J$ for $(|{\uparrow\downarrow}\rangle + |{\downarrow\uparrow}\rangle)/\sqrt2$ and $-\tfrac34 J$ for $(|{\uparrow\downarrow}\rangle - |{\downarrow\uparrow}\rangle)/\sqrt2$. This reproduces the triplet (three states at $+\tfrac14 J$) and the singlet ground state at $-\tfrac34 J$. **Check:** the trace of $H$ is $0$, and so is the sum of the eigenvalues, $3\cdot\tfrac14 - \tfrac34 = 0$.

The block structure is no accident. The Hamiltonian conserves the total $\hat S^z = \sum_i \hat S^z_i$, so it never connects states with different numbers of up spins. Every larger calculation exploits the same fact.

## Symmetries and sparse storage

The figure shows why symmetries matter. With conserved $\hat S^z$, the block with $N/2$ up spins (where the antiferromagnetic ground state lives) has dimension $\binom{N}{N/2}$ instead of $2^N$: for $N = 20$ that is $184\,756$ instead of $1\,048\,576$. Translation invariance of the ring splits each block further into $N$ momentum sectors of roughly equal size, and spin inversion and reflections give another factor of about two each.

Even then a dense matrix is out of reach. Stored as double-precision numbers (8 bytes each), the full $2^{20}\times 2^{20}$ matrix would need $8\times 2^{40}$ bytes, about $8.8$ terabytes, and the $\hat S^z = 0$ block alone about $273$ gigabytes. Stored as a sparse matrix it has only about $2.1$ million non-zero entries, a few tens of megabytes, and a single vector of the block takes $1.5$ megabytes. The method is therefore organised around **matrix-vector products**: never store the full matrix, only the action of $\hat H$ on a vector, computed on the fly or from a sparse list of non-zero elements. Full diagonalization with [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md) routines (Householder reduction and the QR algorithm, cost $\sim D^3$) is reserved for blocks up to a few tens of thousands of states, where thermodynamics needs the whole spectrum.

## The Lanczos method

For the ground state and a few low excitations, the workhorse is the **Lanczos algorithm** (Cornelius Lanczos, 1950). Start from a random normalised vector $|v_1\rangle$ and build the Krylov space spanned by $|v_1\rangle, \hat H|v_1\rangle, \hat H^2|v_1\rangle, \dots$ one vector at a time. Orthogonalising each new vector against the previous two gives the three-term recurrence

$$
\beta_{k+1}|v_{k+1}\rangle = \hat H|v_k\rangle - \alpha_k|v_k\rangle - \beta_k|v_{k-1}\rangle, \qquad \alpha_k = \langle v_k|\hat H|v_k\rangle ,
$$

with $\beta_{k+1}$ fixed by normalisation. In the basis $\{|v_k\rangle\}$ the Hamiltonian is a real symmetric **tridiagonal** matrix with $\alpha_k$ on the diagonal and $\beta_k$ beside it. After $m \ll D$ steps, the lowest eigenvalue of this small $m\times m$ matrix is already an excellent approximation to $E_0$, because the extreme eigenvalues converge first. Each step costs one matrix-vector product plus a few vector operations, and in principle only three vectors need to be kept.

For the $N = 16$ ring ($12\,870$ states in the $\hat S^z = 0$ block), a Lanczos run started from a random vector (with every new vector reorthogonalised against the earlier ones) has an error in $E_0$ of about $0.1J$ after 10 steps, $5\times 10^{-4}J$ after 20, $2\times 10^{-8}J$ after 30 and below $10^{-12}J$ after 40, converging to $E_0 = -7.142296\,J$. Forty matrix-vector products replace a dense diagonalization of a $12\,870\times 12\,870$ matrix.

![Left: Hilbert-space dimension of N spin-1/2 sites, full space and zero-magnetization block, on a logarithmic axis. Right: Heisenberg-ring ground-state energy per site for N = 4 to 20 against 1/N², with a straight-line extrapolation close to the exact value 1/4 − ln 2](../../../figures/computational-physics/computational-methods/exact-diagonalization-heisenberg.svg)

## Worked example: towards the infinite chain

Running the same calculation for even $N$ from $4$ to $20$ gives the ground-state energy per site $E_0/(NJ)$ plotted on the right of the figure: $-0.5000$ for $N = 4$, $-0.4564$ for $N = 8$, $-0.4489$ for $N = 12$, $-0.4464$ for $N = 16$ and $-0.4452$ for $N = 20$. The values approach a limit with corrections that, for these sizes, fall off close to $1/N^2$. A least-squares straight line through the points $N = 14$ to $20$ against $1/N^2$ extrapolates to $E_0/(NJ) = -0.44313$. The infinite chain was solved exactly by the Bethe ansatz (Bethe 1931; ground-state energy by Hulthén 1938), with $E_0/(NJ) = \tfrac14 - \ln 2 = -0.443147$. Twenty spins and a simple extrapolation agree with the exact answer to about $2\times 10^{-5}$.

**Checks.** The $N = 4$ value $E_0 = -2J$ can be confirmed by hand from the $6\times 6$ $\hat S^z = 0$ block. Dimensionally, every matrix element is $J$ times a pure number, so all energies scale with $J$. And there is a lower bound: the ring has $N$ bonds, and the expectation value of each bond term in any state is at least the singlet energy $-\tfrac34 J$ of an isolated pair, so $E_0/(NJ) \ge -\tfrac34$. The bound is not reached, because a spin cannot form a singlet with both of its neighbours at once, and all computed values lie well above it.

## Common mistakes and limits

- **Confusing exact with infinite.** The results are exact for $N$ sites, not for the thermodynamic limit. Finite-size effects can be large, especially near phase transitions or in gapless systems, and boundary conditions (open or periodic) change them. Conclusions need several sizes and an extrapolation.
- **Storing the dense matrix.** Memory, not time, is usually the first limit. Exploit every conserved quantity and store only non-zero elements.
- **Trusting raw Lanczos excited states.** In floating-point arithmetic the Lanczos vectors lose orthogonality, and spurious copies of converged eigenvalues ("ghosts") appear. Reorthogonalisation, or checking the residual $\|\hat H|\psi\rangle - E|\psi\rangle\|$, is needed before trusting degeneracies.
- **Picking the wrong sector.** The ground state may lie in a symmetry sector other than the one searched; compare the lowest energies of all relevant sectors.
- **Expecting large systems.** The exponential wall cannot be beaten by faster computers: one extra spin doubles the cost, so even a thousandfold increase in memory gains only about ten sites.

## Connections

Exact diagonalization rests on the linear algebra of [eigenvalues and eigenvectors](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of [Hermitian matrices](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md) and on iterative eigensolvers from [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md). It is the reference for approximate methods that reach larger systems: quantum [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md), which sample rather than enumerate the basis, and *Tensor network methods*, which keep only the part of the exponentially large space that low-energy states actually use and are routinely validated against exact diagonalization on the sizes where both work. The same matrix-vector machinery also gives real-time dynamics after a sudden change of parameters, and Green's functions without the numerical analytic continuation that imaginary-time methods need.
