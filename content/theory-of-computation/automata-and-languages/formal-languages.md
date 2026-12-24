---
id: theory-of-computation/automata-and-languages/formal-languages
title: Formal languages
summary: Alphabets, strings and sets of strings, the objects that machines recognise and grammars generate.
prerequisites: [discrete-mathematics/logic-and-proof/sets-relations-and-functions]
tags: [formal-languages, automata, theory-of-computation]
aliases: [linguaggi formali, alfabeti e stringhe]
references:
  - title: "Open Logic Text: Some Important Sets"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/sets/important-sets.tex
    license: CC-BY-4.0
    note: Checked the definition of the set of finite strings over an alphabet, with the empty string and the length.
  - title: "Open Logic Text: Non-enumerable Sets"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/size-of-sets/non-enumerability.tex
    license: CC-BY-4.0
    note: Checked the diagonal method used to show that no list contains every language.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A computer receives its input as a sequence of symbols and, for the simplest kind of question, answers yes or no. Is this number even? Is this program free of syntax errors? Does this file contain a given word? Each such question separates all possible inputs into those with answer yes and the rest. If we forget what the symbols mean and keep only the set of inputs with answer yes, we obtain a formal language: a set of strings, nothing more. The definition is deliberately poor. It leaves out meaning, so that a question about computation becomes a question about [sets](../../discrete-mathematics/logic-and-proof/sets-relations-and-functions.md).

## Alphabets and strings

An **alphabet** $\Sigma$ is a finite non-empty set, whose elements are called symbols or letters. Examples are $\{0, 1\}$, $\{a, b\}$ and the set of Unicode characters. A **string** (or *word*) over $\Sigma$ is a finite sequence of symbols of $\Sigma$, written without commas: $abba$ is a string over $\{a, b\}$. Its **length** $|w|$ is the number of positions, so $|abba| = 4$. There is exactly one string of length zero, the **empty string**, written $\varepsilon$ (some books write $\lambda$ or $\Lambda$).

The basic operation is **concatenation**: $uv$ is the string $u$ followed by $v$. It is associative, $(uv)w = u(vw)$, and $\varepsilon$ is neutral, $\varepsilon w = w \varepsilon = w$. Lengths add: $|uv| = |u| + |v|$. It is not commutative in general, since $ab \ne ba$. Powers are repeated concatenation, $w^0 = \varepsilon$ and $w^{n+1} = w^n w$, so $(ab)^3 = ababab$ while $ab^3 = abbb$.

If $w = xyz$, then $x$ is a *prefix* of $w$, $z$ is a *suffix* and $y$ is a *substring*. Any of the three pieces may be empty, so $\varepsilon$ and $w$ itself are prefixes of $w$.

The set of all strings over $\Sigma$ is written $\Sigma^*$. If $\Sigma$ has $k$ symbols, there are $k^n$ strings of length $n$, since each position is chosen independently. For $k = 2$ the strings of length at most 3 number $1 + 2 + 4 + 8 = 15$; they are the nodes of the tree in the figure below. $\Sigma^*$ is infinite, although every single string in it is finite.

## Languages

A **language** over $\Sigma$ is any subset $L \subseteq \Sigma^*$. Some languages over $\{a, b\}$:

- $\{a, ab, bba\}$, a finite language;
- the strings of even length, $\{\varepsilon, aa, ab, ba, bb, aaaa, \dots\}$;
- $\{a^n b^n : n \ge 0\} = \{\varepsilon, ab, aabb, aaabbb, \dots\}$;
- $\varnothing$, which has no strings, and $\{\varepsilon\}$, which has one.

The last two are different and confusing them is the commonest slip in the subject. As questions, $\varnothing$ answers no to every input, while $\{\varepsilon\}$ answers yes to the empty input.

A yes or no question about other objects becomes a language once the objects are written as strings. "Is $n$ prime?" becomes the language of the binary numerals of the primes, $\{10, 11, 101, 111, 1011, \dots\}$. To *decide* the language is to answer the question. The encoding is part of the definition: written in unary, with $n$ as $1^n$, the primes form another language, $\{11, 111, 11111, \dots\}$, and a machine may find one easier than the other.

## Operations on languages

Since languages are sets, union, intersection, difference and complement ($\overline{L} = \Sigma^* \setminus L$) make sense at once. Two further operations use the fact that the elements are strings.

The **concatenation** of $L$ and $M$ consists of all strings made of a string of $L$ followed by one of $M$:

$$
LM = \{uv : u \in L,\ v \in M\} .
$$

The **Kleene star** of $L$ consists of all strings made by joining any finite number of strings of $L$, possibly none and possibly with repetitions:

$$
L^* = \bigcup_{n \ge 0} L^n, \qquad L^0 = \{\varepsilon\}, \quad L^{n+1} = L^n L .
$$

The notation $\Sigma^*$ agrees with this, reading each symbol as a string of length one.

**Example.** Let $L = \{a, ab\}$ and $M = \{b, bb\}$. The four products are $a \cdot b = ab$, $a \cdot bb = abb$, $ab \cdot b = abb$ and $ab \cdot bb = abbb$. So $LM = \{ab, abb, abbb\}$ has three elements, not four, because $abb$ arises in two ways. In general $|LM| \le |L|\,|M|$ for finite languages, with equality only when every product can be split in one way.

Extreme cases follow directly from the definitions. $L\varnothing = \varnothing$, because there is no $v$ to choose. $L\{\varepsilon\} = L$. And $\varnothing^* = \{\varepsilon\}$, since joining zero strings is always possible.

## A star computed in full

What is $\{a, ab\}^*$? The strings are those that can be cut into blocks $a$ and $ab$. The figure marks them up to length 3.

![The strings over a and b up to length 3, arranged so that each step down adds one letter at the end. Members of the star of the language with the two strings a and ab have a double ring: one of length 0, one of length 1, two of length 2 and three of length 3.](../../../figures/theory-of-computation/automata-and-languages/strings-tree.svg)

**Claim.** $\{a, ab\}^*$ consists of $\varepsilon$ and the strings that begin with $a$ and do not contain $bb$.

*Proof.* Take a non-empty string made of blocks. It begins with $a$ because both blocks do. Each $b$ in it is the second letter of a block $ab$, so the letter before it is an $a$, and $bb$ cannot occur. Conversely, take a string that begins with $a$ and has no $bb$, and cut it just before each $a$. Every piece is an $a$ followed by some number of $b$s, and that number is 0 or 1. So every piece is a block. $\blacksquare$

The proof has two halves because equality of sets means two inclusions. Giving only the first half is a common mistake: it shows that nothing wrong is generated, but not that everything required is.

The cut before each $a$ is also the only possible one, so the members can be counted by their last block. If $f(n)$ is the number of members of length $n$, then $f(n) = f(n-1) + f(n-2)$ for $n \ge 2$, with $f(0) = f(1) = 1$. This gives $1, 1, 2, 3, 5, 8, \dots$, the Fibonacci numbers, and the first four values agree with the figure.

## Laws and a false law

Several identities hold for all languages: $L(MN) = (LM)N$, $L(M \cup N) = LM \cup LN$ and $(L^*)^* = L^*$. For the last one, a string of $(L^*)^*$ is a sequence of pieces, each itself a sequence of strings of $L$; writing all these out in order shows that it is a sequence of strings of $L$. The reverse inclusion holds because any $K$ is contained in $K^*$.

Intersection does not distribute in the same way. Only $L(M \cap N) \subseteq LM \cap LN$ is true in general. Take $L = \{\varepsilon, a\}$, $M = \{a\}$ and $N = \{aa\}$. Then $M \cap N = \varnothing$, so $L(M \cap N) = \varnothing$, but $LM = \{a, aa\}$ and $LN = \{aa, aaa\}$ share the string $aa$. It was obtained in two different ways, as $a \cdot a$ and as $\varepsilon \cdot aa$.

## More languages than descriptions

The strings over $\Sigma$ can be put in one list $w_1, w_2, w_3, \dots$: first by length, and alphabetically within each length. For $\{a, b\}$ the list starts $\varepsilon, a, b, aa, ab, ba, bb, aaa, \dots$. Each string has finitely many before it, so each is reached. Plain dictionary order would not do, because infinitely many strings $a, aa, aaa, \dots$ come before $b$.

The languages, on the other hand, cannot be listed. Suppose $L_1, L_2, L_3, \dots$ were a list of all languages over $\Sigma$. Define $D = \{w_i : w_i \notin L_i\}$. For each $i$, the string $w_i$ belongs to exactly one of $D$ and $L_i$, so $D \ne L_i$. Hence $D$ is a language missing from the list. This is Cantor's diagonal argument, treated in general in [cardinality and countability](../../discrete-mathematics/logic-and-proof/cardinality-and-countability.md).

The consequence matters for everything that follows. A program, a grammar or any other finite description is itself a string over some fixed alphabet, so the descriptions can be listed. In any fixed system of description, some languages, indeed most, have no description at all.

## Where this leads

The theory of computation sorts languages by the means needed to handle them. A [finite automaton](finite-automata.md) recognises a language by reading each string once with a fixed amount of memory; [regular expressions](regular-expressions.md) describe the same class using union, concatenation and star. The language $\{a^n b^n\}$ is beyond both, as the [pumping lemma](pumping-lemma.md) shows, but a context-free grammar generates it. [Turing machines](../computability/turing-machines.md) handle a much larger class, which by the counting argument above still leaves out most languages.
