"""
confidence.py

Confidence Score Calculator
"""

from typing import List, Dict


def calculate_confidence(
    sources: List[Dict],
    answer: str
) -> float:
    """
    Calculate confidence score based on:
    - Number of retrieved sources
    - Length of generated answer
    """

    score = 0

    # --------------------------------------------------
    # Source Score
    # --------------------------------------------------

    source_count = len(sources)

    if source_count >= 5:
        score += 60

    elif source_count == 4:
        score += 55

    elif source_count == 3:
        score += 50

    elif source_count == 2:
        score += 40

    elif source_count == 1:
        score += 30

    # --------------------------------------------------
    # Answer Score
    # --------------------------------------------------

    answer_length = len(answer.strip())

    if answer_length > 1200:
        score += 40

    elif answer_length > 800:
        score += 35

    elif answer_length > 500:
        score += 30

    elif answer_length > 250:
        score += 20

    elif answer_length > 100:
        score += 10

    # --------------------------------------------------
    # Final Score
    # --------------------------------------------------

    score = min(score, 100)

    return round(score, 1)


def confidence_level(score: float) -> str:
    """
    Convert numeric confidence
    into text level.
    """

    if score >= 90:
        return "Very High"

    elif score >= 75:
        return "High"

    elif score >= 60:
        return "Medium"

    elif score >= 40:
        return "Low"

    return "Very Low"


def build_confidence_result(
    sources: List[Dict],
    answer: str
) -> Dict:

    score = calculate_confidence(
        sources,
        answer
    )

    return {

        "confidence": score,

        "level": confidence_level(score)

    }
