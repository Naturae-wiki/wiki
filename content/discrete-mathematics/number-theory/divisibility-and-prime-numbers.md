---
id: discrete-mathematics/number-theory/divisibility-and-prime-numbers
title: Divisibility and prime numbers
summary: Divisors, primes, unique factorisation, the infinitude of primes and how densely they occur.
prerequisites: [discrete-mathematics/logic-and-proof/mathematical-induction]
tags: [number-theory, primes, factorisation]
aliases: [divisibilità e numeri primi, teorema fondamentale dell'aritmetica, fundamental theorem of arithmetic]
references:
  - title: "Number of divisors / sum of divisors"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/divisors.md
    license: CC-BY-SA-4.0
    note: Checked the formula for the number of divisors from the exponents of the factorisation.
  - title: "Integer factorization"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/factorization.md
    license: CC-BY-SA-4.0
    note: Checked trial division and the bound at the square root.
  - title: "Sieve of Eratosthenes"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/sieve-of-eratosthenes.md
    license: CC-BY-SA-4.0
    note: Checked the sieve and the approximation n / ln n for the number of primes up to n.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Twelve eggs can be packed in rows of three with nothing left over, but not in rows of five. Divisibility is the study of when such a division comes out exactly. Some numbers, such as 7, can be split into equal rows only in the trivial ways, one row of seven or seven rows of one. These are the primes, and multiplication builds every other integer above 1 out of them in essentially one way. That fact turns many questions about integers into questions about lists of primes.

## Divisors and remainders

Let $a$ and $b$ be integers. We say that $a$ **divides** $b$, written $a \mid b$, if there is an integer $k$ with $b = ak$. Then $a$ is a divisor of $b$, and $b$ is a multiple of $a$. So $3 \mid 12$ because $12 = 3\cdot 4$, while $5 \nmid 12$.

Two consequences are used constantly. If $a \mid b$ and $b \mid c$, then $a \mid c$: from $b = ak$ and $c = bl$ we get $c = a(kl)$. And if $a \mid b$ and $a \mid c$, then $a \mid bx + cy$ for all integers $x, y$, because $b = ak$ and $c = al$ give $bx + cy = a(kx + ly)$. In particular, a number that divides two others divides their difference.

When $b > 0$ does not divide $a$, there is a remainder. For every integer $a$ and every $b > 0$ there are unique integers $q$ and $r$ with

$$
a = qb + r, \qquad 0 \le r < b .
$$

To find them, take $q$ to be the largest integer with $qb \le a$. Then $r = a - qb \ge 0$, and $r < b$, since otherwise $(q+1)b \le a$ and $q$ was not the largest. If $q'b + r'$ were another such expression, then $r - r' = (q' - q)b$ would be a multiple of $b$ strictly between $-b$ and $b$, which is only possible if it is $0$. So $r = r'$ and $q = q'$. Clearly $b \mid a$ exactly when $r = 0$.

## Prime and composite numbers

A **prime** is an integer $p > 1$ whose only positive divisors are $1$ and $p$. An integer $n > 1$ that is not prime is **composite**, which means that $n = ab$ with $1 < a < n$ and $1 < b < n$. The number 1 is neither.

If $n = ab$ is composite with $a \le b$, then $a^2 \le ab = n$, so $a \le \sqrt n$. Hence a composite number has a divisor $d$ with $1 < d \le \sqrt n$, and the smallest such $d$ is prime, since any proper divisor of $d$ greater than 1 would be a smaller divisor of $n$. To show that $n$ is prime it is enough to try the primes up to $\sqrt n$. For $97$, where $\sqrt{97} < 10$, the remainders on division by $2, 3, 5, 7$ are $1, 1, 2, 6$. None is zero, so 97 is prime.

Applied to a whole range at once, the same bound gives the sieve of Eratosthenes. Every composite number up to 100 has a prime factor of at most 10, so writing down 2 to 100 and crossing out the larger multiples of 2, 3, 5 and 7 leaves exactly the primes.

![The numbers from 2 to 100 sorted by their smallest prime factor, which is written small in the corner of each composite cell. Four primes, 2, 3, 5 and 7, account for all 74 composite numbers, and the 25 cells with a thick border and bold number are the primes.](../../../figures/discrete-mathematics/number-theory/smallest-prime-factor-grid.svg)

## Unique factorisation

**Theorem.** Every integer $n > 1$ is a product of primes, and the product is unique up to the order of the factors.

*Existence*, by strong [induction](../logic-and-proof/mathematical-induction.md). Suppose every integer from 2 to $n - 1$ is a product of primes. If $n$ is prime, it is a product with one factor. Otherwise $n = ab$ with $a$ and $b$ both between 2 and $n-1$. Each is a product of primes, so $n$ is too.

*Uniqueness.* Suppose some number has two different factorisations, and let $n$ be the smallest one:

$$
n = p_1 p_2 \cdots p_r = q_1 q_2 \cdots q_s .
$$

A prime has only itself as a factorisation, so $r, s \ge 2$. No $p_i$ equals any $q_j$, because cancelling it would leave a smaller number with two different factorisations. In particular $p_1 \ne q_1$, and we may name the two sides so that $p_1 < q_1$. Now consider

$$
m = n - p_1 q_2 \cdots q_s = (q_1 - p_1)\, q_2 \cdots q_s .
$$

This is positive and smaller than $n$, so its factorisation is unique. Since $p_1$ divides both $n$ and $p_1 q_2 \cdots q_s$, it divides $m$, and therefore $p_1$ appears in the factorisation of $m$. The right-hand expression shows that this factorisation consists of $q_2, \dots, q_s$ and the primes of $q_1 - p_1$. As $p_1$ is none of the $q_j$, it must divide $q_1 - p_1$, and so it divides $q_1$. But $q_1$ is prime and $1 < p_1 < q_1$, a contradiction.

A corollary, called Euclid's lemma, is the form in which the theorem is often used: if a prime $p$ divides $ab$, with $a, b \ge 1$, then $p \mid a$ or $p \mid b$. Indeed $p$ occurs in the factorisation of $ab$, which is obtained by joining those of $a$ and $b$. The hypothesis that $p$ is prime matters: $6 \mid 4\cdot 9$, although 6 divides neither 4 nor 9.

## Example: the divisors of 360

Dividing by the smallest prime that works, over and over, gives $360 \to 180 \to 90 \to 45 \to 15 \to 5 \to 1$, with divisors $2, 2, 2, 3, 3, 5$. So

$$
360 = 2^3\cdot 3^2\cdot 5 .
$$

If $d \mid 360$, then $360 = dk$, and joining the factorisations of $d$ and $k$ must give this one. So $d = 2^a 3^b 5^c$ with $0 \le a \le 3$, $0 \le b \le 2$, $0 \le c \le 1$, and each choice gives a different divisor. There are $4\cdot 3\cdot 2 = 24$ of them. In general $n = p_1^{e_1}\cdots p_k^{e_k}$, with distinct primes $p_i$, has $(e_1+1)\cdots(e_k+1)$ positive divisors.

As a check, $n = p$ gives $1 + 1 = 2$ divisors, as the definition of a prime requires. The count is odd exactly when every $e_i$ is even, that is, when $n$ is a perfect square. This agrees with pairing each divisor $d$ with $n/d$: only $d = \sqrt n$ is its own partner.

## There are infinitely many primes

Take any finite list of primes $p_1, \dots, p_k$ and form $N = p_1 p_2\cdots p_k + 1$. Since $N > 1$, it has a prime factor $q$. If $q$ were on the list, it would divide both $N$ and $N - 1$, hence their difference 1, which is impossible. So $q$ is a prime missing from the list, and no finite list is complete. This argument goes back to Euclid.

It does not say that $N$ is itself prime. For example $2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13 + 1 = 30031 = 59\cdot 509$. The new primes are 59 and 509.

## How densely primes occur

Let $\pi(x)$ be the number of primes up to $x$. The **prime number theorem**, whose proof is far beyond this page, says that the ratio of $\pi(x)$ to $x/\ln x$ tends to 1 as $x$ grows. Here are the exact counts beside the approximation.

| $x$ | $\pi(x)$ | $x/\ln x$, rounded | ratio |
|---|---|---|---|
| $10^2$ | 25 | 22 | 1.151 |
| $10^3$ | 168 | 145 | 1.161 |
| $10^4$ | 1229 | 1086 | 1.132 |
| $10^5$ | 9592 | 8686 | 1.104 |
| $10^6$ | 78498 | 72382 | 1.084 |

Roughly one number in $\ln x$ is prime near $x$. A random integer with about 300 decimal digits is prime with probability near $1/690$, since $300\ln 10 \approx 691$. This is why programs that need large primes can pick random numbers and test them until one passes.

The theorem describes an average, and the actual spacing is irregular. Gaps can be as long as we like: for $n \ge 2$, the $n - 1$ consecutive numbers $n! + 2, n! + 3, \dots, n! + n$ are all composite, because $n! + k$ is divisible by $k$ and larger than $k$.

## Common mistakes

Counting 1 as a prime would destroy uniqueness, since $6 = 2\cdot 3 = 1\cdot 2\cdot 3 = 1\cdot 1\cdot 2\cdot 3$. Zero causes confusion too: every integer divides 0, because $0 = a\cdot 0$, but 0 divides only 0. When testing whether $n$ is prime, the bound $d \le \sqrt n$ includes the root itself. A loop that stops at $d < \sqrt n$ declares 49 prime.

Unique factorisation is also a theorem about integers, not about every system with a multiplication. Among the even positive numbers alone, call a number irreducible if it is not a product of two even numbers. Then $36 = 2\cdot 18 = 6\cdot 6$ is a product of irreducibles in two ways. The step of the proof that fails is the passage from $p_1 \mid q_1 - p_1$ to $p_1 \mid q_1$: within the even numbers 2 divides $6 - 2 = 4 = 2\cdot 2$, but it does not divide 6, because the cofactor 3 is not available.

## Where this leads

Finding common divisors by factoring is slow for large numbers. The Euclidean algorithm finds the greatest common divisor using only the remainders defined above. Keeping the remainder and forgetting the quotient leads to modular arithmetic. Deciding primality without searching for factors is the subject of primality testing, and the gap in difficulty between multiplying two large primes and recovering them from the product supports the RSA cryptosystem.
