from math import log2
from .frequency import relative_frequency, build_frequency_table

def self_information(character: str, text: str) -> float:
    probability = relative_frequency(character, text)

    if probability == 0:
        raise ValueError("Character does not appear in text")

    return -log2(probability)

def shannon_entropy(text: str) -> float:
    frequency_table = build_frequency_table(text)
    entropy = 0.0

    for count in frequency_table.values():
        probability = count / len(text)
        entropy -= probability * log2(probability)

    return entropy


print(shannon_entropy("aaaa"))
print(shannon_entropy("abab"))
print(shannon_entropy("abcd"))