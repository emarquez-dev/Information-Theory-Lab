def relative_frequency(character: str, text: str) -> float:
    if len(text) == 0:
        raise ValueError("Text cannot be empty")
    
    return text.count(character) / len(text)


def build_frequency_table(text: str) -> dict[str, int]:
    if len(text) == 0:
        raise ValueError("Text cannot be empty")

    frequency = {}

    for character in text:
        if character in frequency:
            frequency[character] += 1
        else:
            frequency[character] = 1

    return frequency

