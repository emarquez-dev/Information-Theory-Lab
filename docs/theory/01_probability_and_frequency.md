# Probability and Frequency

## 1. Introduction

Probability and frequency are fundamental concepts in Information Theory. They allow us to describe how often different outcomes occur and construct probability distributions from observed data.

In Information Theory Lab, these concepts are used to analyze text and estimate the probability of each character based on its frequency of occurrence.

## 2. Sample Space

In probability theory, a random experiment is a process whose outcome is not known with certainty before it takes place.

The **sample space**, usually denoted by \(\Omega\), is the set of all possible outcomes of a random experiment.

For example, when rolling a six-sided die:

\[
\Omega = \{1,2,3,4,5,6\}
\]

When analyzing a text, we can define a random experiment as selecting one position uniformly at random and observing the character at that position.

Consider the text:

```text
BANANA
```

The set of distinct observed characters is:

\[
\Omega_{\text{observed}} = \{B,A,N\}
\]

Although the possible character set (alphabet) may contain many other characters, only three distinct characters appear in this particular text.

## 3. Absolute Frequency

The **absolute frequency** of an outcome indicates how many times it occurs within a set of observations.

It can be expressed as:

\[
n(x) = \text{number of occurrences of } x
\]

For the text `BANANA`, the absolute frequencies are:

| Character | Absolute frequency |
|---|---:|
| B | 1 |
| A | 3 |
| N | 2 |
| **Total** | **6** |

The sum of the absolute frequencies of all observed outcomes equals the total number of observations:

\[
\sum_{x \in \Omega_{\text{observed}}} n(x) = N
\]

Where \(N\) represents the total number of observations.

## 4. Relative Frequency

Absolute frequency tells us how many times an outcome occurs, but it does not directly describe its proportion within the entire sample.

The **relative frequency** measures this proportion:

\[
f(x) = \frac{n(x)}{N}
\]

Where:

- \(n(x)\) is the absolute frequency of outcome \(x\).
- \(N\) is the total number of observations.

For `BANANA`:

| Character | Absolute frequency | Relative frequency |
|---|---:|---:|
| B | 1 | \(1/6 \approx 0.167\) |
| A | 3 | \(3/6 = 0.5\) |
| N | 2 | \(2/6 \approx 0.333\) |

Relative frequencies have two important properties:

**1. Every relative frequency is between 0 and 1:**

\[
0 \leq f(x) \leq 1
\]

**2. The sum of the relative frequencies of all observed outcomes equals 1:**

\[
\sum_{x \in \Omega_{\text{observed}}} f(x) = 1
\]

This follows directly from the definition:

\[
\sum_x \frac{n(x)}{N}
=
\frac{\sum_x n(x)}{N}
=
\frac{N}{N}
=
1
\]

## 5. From Relative Frequency to Probability

Relative frequency provides a way to estimate probabilities from observed data.

If we select a position uniformly at random from `BANANA`, the probability of observing the character `A`, according to the empirical distribution of this text, is:

\[
P(A) = \frac{3}{6} = 0.5
\]

This means that 50% of the positions in this particular text contain the character `A`.

It is important to distinguish between two concepts:

- **Probability:** describes the probability assigned to an outcome by a probability model.
- **Relative frequency:** describes the proportion of times an outcome appears in an observed sample.

When relative frequencies are interpreted as probabilities, we obtain an **empirical probability distribution**.

This distribution describes the observed data. It does not imply that the same probabilities apply to every text.

For example, analyzing another text would generally produce a different distribution.

## 6. Application in Information Theory Lab

The concepts introduced in this document form the foundation of the text analysis engine.

The current implementation includes two functions:

| Function | Mathematical concept |
|---|---|
| `build_frequency_table(text)` | Absolute frequency |
| `relative_frequency(character, text)` | Relative frequency |

The relationship between absolute and relative frequency can be expressed mathematically as:

\[
f(x) = \frac{n(x)}{N}
\]

In the current implementation, this calculation corresponds to the following Python operations:

```python
frequency_table = build_frequency_table(text)
relative_frequency = frequency_table[character] / len(text)
```

For a non-empty text, the resulting relative frequencies form an empirical probability distribution.

This distribution is used by subsequent algorithms to calculate quantities such as self-information and Shannon entropy.

**Implementation note:** The current implementation raises a `ValueError` when an empty text is provided, since relative frequency cannot be calculated without observations.

## 7. Summary

Absolute frequency counts the occurrences of each outcome, while relative frequency expresses those counts as proportions of the total sample.

By interpreting relative frequencies as empirical probabilities, we can construct a probability distribution from observed text.

This is the starting point for quantifying information and uncertainty in Information Theory Lab.