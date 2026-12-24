---
id: machine-learning/neural-networks/language-models
title: Language models
summary: Assigning probabilities to the next word, from counting n-grams to large transformers, and what the probabilities do not guarantee.
prerequisites: [machine-learning/neural-networks/attention-and-transformers, machine-learning/neural-networks/word-embeddings, information-theory/information-and-entropy/shannon-entropy]
tags: [machine-learning, natural-language-processing, probability]
aliases: [modelli linguistici, modelli a n-grammi, LLM]
references:
  - title: "Dive into Deep Learning: Language Models"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_recurrent-neural-networks/language-model.md
    license: CC-BY-SA-4.0
    note: Checked the chain rule, n-gram counts, smoothing and its weaknesses, and perplexity with its limiting cases.
  - title: "Dive into Deep Learning: Large-Scale Pretraining with Transformers"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_attention-mechanisms-and-transformers/large-pretraining-transformers.md
    license: CC-BY-SA-4.0
    note: Checked decoder-only models, the sizes of GPT and GPT-2, in-context learning, power-law scaling and instruction tuning.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cover the end of this sentence with your hand and you can still guess roughly how it goes. Some continuations are likely, some are odd, most are nonsense. A language model puts numbers on this: given the beginning of a text, it assigns a probability to every possible next word. That modest task is enough to score whole texts, to choose between two transcriptions that sound alike, and to write, by drawing one word after another. The oldest models obtain the probabilities by counting, and the large models of today by training a transformer. The definition and the measure of quality are the same for both.

## Probability of a text

A text is a sequence of **tokens** $x_1, \dots, x_T$ from a finite vocabulary. Tokens may be words, characters or frequent pieces of words; with pieces, a rare word is spelled out from several of them, so no word is unknown as long as all single characters are among the pieces. A special token marks the end. The product rule of probability gives, without any assumption,

$$
P(x_1, \dots, x_T) = \prod_{t=1}^{T} P(x_t \mid x_1, \dots, x_{t-1}) .
$$

A model of the next token is therefore a model of whole texts. **Generation** uses the same factors: draw $x_1$, then $x_2$ given $x_1$, and so on until the end token appears.

## Counting: n-gram models

The full history rarely occurs twice, so its continuations cannot be counted. An **$n$-gram model** keeps only the last $n-1$ tokens of the history. For $n = 2$, the *bigram* model, the text becomes a Markov chain, and

$$
\hat P(w \mid v) = \frac{\#(v\,w)}{\#(v)} ,
$$

where $\#(v\,w)$ counts how often $w$ follows $v$ in the training text and $\#(v)$ how often $v$ is followed by anything. These relative frequencies make the training text as probable as a bigram model can.

**Example.** Train on five sentences: "the cat sleeps", "the cat eats", "the dog sleeps", "the dog barks", "a cat eats". Four of five start with "the". After "the" come "cat" and "dog", twice each. After "cat" comes "eats" twice and "sleeps" once. The third word is always followed by the end. So

$$
P(\text{the cat sleeps}) = \tfrac45\cdot\tfrac24\cdot\tfrac13\cdot 1 = \tfrac{2}{15} \approx 0.133 .
$$

"A cat sleeps" is not in the training text, and the model gives it $\tfrac15\cdot1\cdot\tfrac13 = \tfrac1{15}$: it has generalised by recombining pieces. "The cat barks", however, gets probability zero, because "cat barks" was never seen.

![Left: the bigram model counted from the five sentences. Each path from start to end is a sentence and its probability is the product along the path. Right: probabilities of three tokens with scores 2, 1 and 0 at three temperatures; a low temperature favours the best score, a high one evens them out.](../../../figures/machine-learning/neural-networks/bigram-and-temperature.svg)

A zero is a strong statement: the model calls the sentence impossible. **Smoothing** avoids it. The simplest version adds a constant $k$ to every count,

$$
\hat P(w\mid v) = \frac{\#(v\,w) + k}{\#(v) + kN},
$$

where $N$ is the number of tokens that can follow. Better versions combine the estimates for long and short histories. None cures the underlying problem. With $50\,000$ words there are $2.5\times10^9$ pairs and $1.25\times10^{14}$ triples, and most plausible triples do not occur even in a very large text. Counting also treats "cat" and "dog" as unrelated symbols, so what is learned about one does not help with the other.

## Measuring quality: perplexity

Take a text that was *not* used for training. The average surprise per token is

$$
L = -\frac1T\sum_{t=1}^{T}\log_2 P(x_t\mid x_1,\dots,x_{t-1})
$$

in bits, and $2^L$ is the **perplexity**, the inverse of the geometric mean of the probabilities given to the tokens that occurred. A model that spreads its probability equally over $N$ tokens has perplexity $N$; one that is certain and right at each step has perplexity $1$; one zero at a token that occurs makes it infinite.

There is a floor. Suppose that in some context the next token really follows a distribution $q$ and the model says $p$. The expected surprise is $-\sum q\log_2 p$, and

$$
-\sum_w q(w)\log_2 p(w) = H(q) + \sum_w q(w)\log_2\frac{q(w)}{p(w)} \;\ge\; H(q) .
$$

The last sum is not negative, because $\log_2 t \le (t-1)\log_2 e$ applied to $t = p/q$ gives $\sum q\log_2 (p/q) \le 0$. So on average no model beats the [entropy](../../information-theory/information-and-entropy/shannon-entropy.md) of the source of the text, though it may be lucky on a single passage, and the minimum is reached for $p = q$. This is why minimising the surprise is the right training goal.

```python
import math
from collections import Counter

train = ["the cat sleeps", "the cat eats", "the dog sleeps", "the dog barks", "a cat eats"]
pairs = Counter()
for s in train:
    w = ["<s>"] + s.split() + ["</s>"]
    pairs.update(zip(w, w[1:]))
total = Counter()
for (v, _), n in pairs.items():
    total[v] += n
N = len({w for _, w in pairs})                     # tokens that can come next

def perplexity(sentence, k):
    w = ["<s>"] + sentence.split() + ["</s>"]
    bits = 0
    for v, x in zip(w, w[1:]):
        p = (pairs[v, x] + k) / (total[v] + k * N)
        if p == 0:
            return math.inf
        bits -= math.log2(p)
    return 2 ** (bits / (len(w) - 1))

print("N =", N)
for s in ("the cat sleeps", "a cat sleeps", "the cat barks", "barks the a"):
    print(s, [round(perplexity(s, k), 2) for k in (0, 0.1, 1)])
```

```output
N = 8
the cat sleeps [1.65, 1.96, 3.72]
a cat sleeps [1.97, 2.51, 4.81]
the cat barks [inf, 3.77, 4.76]
barks the a [inf, 30.82, 10.6]
```

The first number can be checked by hand: $(15/2)^{1/4} = 1.65$. Smoothing makes the unseen sentence possible at the price of worse predictions for the familiar ones.

## Neural models

A neural language model replaces the table of counts by a function with shared parameters. The tokens of the context are turned into [embeddings](word-embeddings.md). A network computes from them a vector, and a linear layer gives one score $z_w$ for each token of the vocabulary. The softmax turns the scores into probabilities. Because similar words have similar vectors, a sentence about a cat also teaches something about dogs.

Large language models are mostly [transformers](attention-and-transformers.md) with a causal mask, in which each position sees only itself and earlier ones. The training target is the input shifted by one place, so a passage of $T$ tokens gives about $T$ predictions in one pass and no human labels are needed. The loss is the average surprise $L$, usually with natural logarithms.

Size matters in a regular way. When model, data and computation grow together, the loss on new text has been observed to fall roughly as a power of each. The first GPT had about $100$ million parameters, GPT-2 had $1.5$ billion, and later models are far larger. Large models can also carry out a task described in the prompt, with or without a few examples, without any change of their parameters. This is called *in-context learning*. To make them follow instructions reliably, they are trained further on examples of instructions with good answers and on human judgements of their outputs. After that step the probabilities no longer describe text as found, but the kind of answer that was rewarded.

## Drawing the next token

The **temperature** $\tau > 0$ changes how adventurous generation is:

$$
p_w = \frac{e^{z_w/\tau}}{\sum_{u}e^{z_u/\tau}} .
$$

With scores $2, 1, 0$ the probabilities are $0.67, 0.24, 0.09$ at $\tau = 1$, then $0.87, 0.12, 0.02$ at $\tau = 0.5$ and $0.51, 0.31, 0.19$ at $\tau = 2$ (rounded). As $\tau \to 0$ the best score takes everything, and as $\tau\to\infty$ all tokens become equally likely. Taking the best token at each step does not in general give the most probable text, since a good first word may lead only to poor continuations. In the bigram example "dog" and "cat" tie after "the", yet the best sentence through "cat" has probability $\tfrac45\cdot\tfrac12\cdot\tfrac23 = \tfrac4{15}$ and the best through "dog" $\tfrac15$.

## What the probabilities do not guarantee

A probability of the next token is a statement about text and not about the world. If a mistake is common in the training text, a perfect model repeats it with the right frequency. If a question concerns something the model has hardly seen, a well-formed answer is still more probable than a gap, so fluent and false statements appear, often called *hallucinations*. Low perplexity does not measure truth, and neither does a confident tone.

A probability for a sentence is also not a probability that it is true. Ten ways of phrasing a correct answer share its probability among them, while a wrong one with a single phrasing may score higher than each. Checking a claim needs something outside the model, such as a source, a calculation or a test.

## Common mistakes

- **Testing on training text.** A model with enough parameters can learn passages by heart, and the perplexity then says little about new text. With text from the web, copies of the test may hide in the training data.
- **Comparing perplexities across vocabularies.** Per token, a model of characters and a model of words answer different questions. Convert to bits per character of the same text first.
- **Forgetting the end token.** Without it the probabilities of all sentences of *each* length sum to one, and sentences of different lengths cannot be compared.
- **Assuming a longer context is always used.** A context window sets how far back a model can look, not how well it uses what is there.

## Connections

Shannon's entropy supplies the measure, embeddings the input and attention the network. A model with low surprise is also a good compressor, since an ideal code spends $-\log_2 p$ bits on a symbol of probability $p$. The further training from human judgements uses ideas from reinforcement learning.
