def relative_frequency(character: str, text: str) -> float:
    if len(text) == 0:
        raise ValueError("Text cannot be empty")
    
    return text.count(character) / len(text)


def build_frequency_table(sequence: str | bytes) -> dict[str | int, int]:
    if len(sequence) == 0:
        raise ValueError("Sequence cannot be empty")

    frequency = {}

    for element in sequence:
        if element in frequency:
            frequency[element] += 1
        else:
            frequency[element] = 1

    return frequency

