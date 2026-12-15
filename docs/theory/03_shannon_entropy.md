# Shannon Entropy

## 1. Introduction

Shannon entropy is one of the fundamental concepts in Information Theory. It measures the average amount of information associated with the outcomes of a random variable.

While self-information quantifies the information provided by an individual event, entropy considers all possible outcomes and their probabilities.

The central idea is that entropy measures the uncertainty associated with a probability distribution.

- Uniform distributions have maximum entropy.
- Distributions concentrated around a particular outcome have lower entropy.
- A distribution with a single certain outcome has zero entropy.

## 2. Mathematical Definition

Shannon entropy is defined as the expected value of the self-information of a random variable.

It can be expressed as:

\[
H(X) = \sum_{x \in \mathcal{X}} P(x)I(x)
\]

Where:

- \(X\) represents a random variable.
- \(\mathcal{X}\) is the set of its possible outcomes.
- \(P(x)\) is the probability of outcome \(x\).
- \(I(x)\) is the self-information associated with outcome \(x\).

By substituting the definition of self-information:

\[
I(x) = -\log_2(P(x))
\]

We obtain the standard Shannon entropy formula:

\[
H(X) = -\sum_{x \in \mathcal{X}} P(x)\log_2(P(x))
\]

When using logarithms with base 2, entropy is measured in bits.

## 3. Why Use a Weighted Average?

Not all outcomes have the same probability of occurring.

Therefore, calculating the arithmetic mean of their self-information values would not accurately represent the expected information obtained from the source.

Consider the text `BANANA`:

| Character | Probability | Self-information |
|---|---:|---:|
| B | 1/6 | 2.585 bits |
| A | 3/6 | 1 bit |
| N | 2/6 | 1.585 bits |

The arithmetic mean of these values would be:

\[
\frac{2.585 + 1 + 1.585}{3} \approx 1.723
\]

However, this calculation gives equal importance to all three characters, despite their different probabilities.

Instead, Shannon entropy uses a weighted average:

\[
H(X) =
\frac{1}{6}(2.585) +
\frac{1}{2}(1) +
\frac{1}{3}(1.585)
\]

The result is:

\[
H(X) \approx 1.459 \text{ bits}
\]

This represents the expected self-information obtained when selecting a position uniformly at random from the text.

## 4. Entropy and Uncertainty

Entropy can also be interpreted as a measure of uncertainty associated with a probability distribution.

Consider two different sources, each capable of generating four possible symbols.

**Example A: Uniform distribution**

All outcomes have the same probability:

\[
P(A)=P(B)=P(C)=P(D)=0.25
\]

The entropy is:

\[
H(X) = -4(0.25\log_2(0.25))
\]

\[
H(X)=2\text{ bits}
\]

Since all outcomes are equally probable, it is difficult to predict which one will occur.

**Example B: Concentrated distribution**

Now consider a distribution where one outcome is much more probable:

\[
P(A)=0.85
\]

\[
P(B)=P(C)=P(D)=0.05
\]

The entropy is:

\[
H(X) =
-0.85\log_2(0.85)
-3(0.05\log_2(0.05))
\]

\[
H(X)\approx 0.848\text{ bits}
\]

Since outcome A is much more likely than the others, the source is more predictable and has lower entropy.

These examples illustrate the relationship between probability distributions and uncertainty:

- More uniform distributions have greater entropy.
- More concentrated distributions have lower entropy.

## 5. Fundamental Properties

Shannon entropy has several important mathematical properties.

### 5.1 Non-negativity

Entropy is always greater than or equal to zero:

\[
H(X)\geq 0
\]

This follows from the fact that probabilities belong to the interval between 0 and 1.

### 5.2 Zero Entropy

Entropy is zero when an outcome is certain.

For example, if:

\[
P(A)=1
\]

Then:

\[
H(X)=-1\log_2(1)=0
\]

There is no uncertainty about which outcome will occur.

### 5.3 Maximum Entropy

For a random variable with \(n\) possible outcomes, entropy reaches its maximum when all outcomes are equally probable.

In this case:

\[
P(x)=\frac{1}{n}
\]

The maximum entropy is:

\[
H_{\max}(X)=\log_2(n)
\]

For example, if there are four equally probable outcomes:

\[
H_{\max}(X)=\log_2(4)=2\text{ bits}
\]

This property establishes the maximum possible uncertainty for a given number of outcomes.

## 6. Entropy in Text Analysis

When analyzing text, each observation corresponds to selecting a character from a text.

Therefore, the entropy of the empirical character distribution can be interpreted as the average self-information per character.

For the text `BANANA`:

\[
H(X)\approx 1.459\text{ bits/character}
\]

This does not mean that every character individually contains exactly 1.459 bits of information.

It means that 1.459 bits is the expected self-information of a character selected uniformly at random from this particular text.

This distinction becomes important when studying data compression.

Entropy establishes a theoretical lower bound on the average number of bits required by lossless encoding under appropriate source-model assumptions. However, it does not mean that every individual character can be represented using exactly the entropy value.

## 7. Application in Information Theory Lab

The current implementation includes the following function:

`shannon_entropy(text)`

The function calculates the entropy of a text using its empirical probability distribution.

The conceptual procedure is:

1. Build the absolute frequency table of the text.
2. Calculate the empirical probability of each observed character.
3. Calculate the contribution of each character to the entropy.
4. Sum all contributions.

The mathematical expression is:

\[
H(X)=-\sum_{x\in\mathcal{X}}P(x)\log_2(P(x))
\]

The implementation only iterates over characters observed in the text. Therefore, it does not need to calculate terms corresponding to characters with zero probability.

**Implementation note:** The function raises a `ValueError` when an empty text is provided, since an empirical probability distribution cannot be constructed without observations.

## 8. Summary

Shannon entropy measures the expected self-information of a random variable.

It quantifies the uncertainty associated with a probability distribution and depends on the probabilities of its possible outcomes.

A uniform distribution has maximum entropy, while a distribution concentrated around a particular outcome has lower entropy.

In Information Theory Lab, Shannon entropy is calculated from the empirical probability distribution of a text, providing a measure of its average self-information per character.