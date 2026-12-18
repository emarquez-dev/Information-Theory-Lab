
from dataclasses import dataclass

from information_theory_lab.core.information.frequency import build_frequency_table
from information_theory_lab.core.information.information import shannon_entropy


@dataclass
class CharacterFrequency:
    character: str
    count: int
    relative_frequency: float


@dataclass
class TextAnalysisResult:
    entropy: float
    alphabet_size: int
    total_characters: int
    frequencies: list[CharacterFrequency]


def analyze_text(text: str) -> TextAnalysisResult:
    frequency_table = build_frequency_table(text)
    total_characters = len(text)

    frequencies = [
        CharacterFrequency(
            character=character,
            count=count,
            relative_frequency=count / total_characters
        )
        for character, count in frequency_table.items()
    ]

    return TextAnalysisResult(
        entropy=shannon_entropy(text),
        alphabet_size=len(frequency_table),
        total_characters=total_characters,
        frequencies=frequencies
    )
