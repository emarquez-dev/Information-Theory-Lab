# Self-Information

## 1. Introduction

Self-information is a fundamental concept in Information Theory. It quantifies how much information is associated with the occurrence of a particular event.

The central idea is that the amount of information provided by an event depends on how probable that event was before it occurred.

- Highly probable events provide little information when they occur.
- Unlikely events provide more information when they occur.
- Certain events provide no new information.

This concept allows us to quantify the intuitive relationship between probability and surprise.

## 2. Mathematical Definition

The self-information of an event \(x\) is defined as:

\[
I(x) = -\log_2(P(x))
\]

Where:

- \(I(x)\) is the information associated with event \(x\).
- \(P(x)\) is the probability of the event.
- \(\log_2\) is the logarithm with base 2.

The result is expressed in **bits**.

The negative sign ensures that the information value is non-negative, since probabilities belong to the interval between 0 and 1.

## 3. Relationship Between Probability and Information

Self-information is inversely related to the probability of an event.

The less probable an event is, the more information its occurrence provides.

Consider the following examples:

| Probability | Self-information |
|---:|---:|
| 1 | 0 bits |
| 1/2 | 1 bit |
| 1/4 | 2 bits |
| 1/8 | 3 bits |
| 1/16 | 4 bits |

For example, if an event has a probability of 0.25:

\[
I(x) = -\log_2(0.25)
\]

Since:

\[
\log_2(0.25) = -2
\]

We obtain:

\[
I(x) = 2 \text{ bits}
\]

This means that the occurrence of an event with a probability of 0.25 provides two bits of information.

## 4. Why Use Base 2?

The logarithm base determines the unit in which information is measured.

When using base 2, information is expressed in **bits**.

A bit represents the amount of information required to distinguish between two equally probable alternatives.

For example, consider two possible outcomes with equal probability:

\[
P(A) = P(B) = \frac{1}{2}
\]

The self-information of either outcome is:

\[
I(A) = -\log_2(1/2) = 1 \text{ bit}
\]

Now consider four equally probable outcomes:

\[
P(x) = \frac{1}{4}
\]

Their self-information is:

\[
I(x) = -\log_2(1/4) = 2 \text{ bits}
\]

Two bits are sufficient to distinguish between four equally probable alternatives.

This establishes an important connection between Information Theory and binary representation.

## 5. Additivity of Self-Information

An important property of self-information is that the information associated with independent events occurring together is equal to the sum of their individual information values.

For two independent events \(A\) and \(B\):

\[
P(A,B) = P(A) \cdot P(B)
\]

The self-information of their joint occurrence is:

\[
I(A,B) = -\log_2(P(A) \cdot P(B))
\]

Using the logarithm property:

\[
I(A,B) = -\log_2(P(A)) - \log_2(P(B))
\]

Therefore:

\[
I(A,B) = I(A) + I(B)
\]

For example, consider two independent coin tosses. The probability of obtaining heads in both tosses is:

\[
P(A,B) = \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}
\]

The joint self-information is:

\[
I(A,B) = -\log_2(1/4) = 2 \text{ bits}
\]

Each individual outcome provides one bit, so their combined information is two bits.

## 6. Application in Information Theory Lab

In our text analyzer, each character can be interpreted as an outcome of a random experiment in which a position is selected uniformly at random from the text.

Consider the text `BANANA`:

| Character | Probability | Self-information |
|---|---:|---:|
| B | 1/6 | 2.585 bits |
| A | 3/6 | 1 bit |
| N | 2/6 | 1.585 bits |

The character `A` has the lowest self-information because it is the most frequent character in this particular text.

This does not mean that `A` is less important. It means that observing it is less surprising according to the empirical probability distribution of the text.

The current implementation includes the following function:

`self_information(character, text)`

The function first calculates the relative frequency of the character and then applies the self-information formula.

The mathematical operation is:

\[
I(x) = -\log_2(P(x))
\]

**Implementation note:** If a character does not appear in the text, its empirical probability is zero. Since the logarithm of zero is undefined, the implementation raises a `ValueError` in this situation.

## 7. Summary

Self-information quantifies the information associated with the occurrence of an event.

It is inversely related to the event's probability: less probable events carry more information, while certain events carry none.

The logarithmic definition provides an additive measure for independent events and allows information to be expressed in bits when using base 2.

In Information Theory Lab, self-information is calculated for individual characters using their empirical probabilities. This concept serves as a foundation for understanding Shannon entropy.