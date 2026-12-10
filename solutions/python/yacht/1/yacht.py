from collections import Counter

YACHT = "YACHT"
ONES = "ONES"
TWOS = "TWOS"
THREES = "THREES"
FOURS = "FOURS"
FIVES = "FIVES"
SIXES = "SIXES"
FULL_HOUSE = "FULL_HOUSE"
FOUR_OF_A_KIND = "FOUR_OF_A_KIND"
LITTLE_STRAIGHT = "LITTLE_STRAIGHT"
BIG_STRAIGHT = "BIG_STRAIGHT"
CHOICE = "CHOICE"

NUMBER_CATEGORIES = {
    ONES: 1, TWOS: 2, THREES: 3,
    FOURS: 4, FIVES: 5, SIXES: 6,
}


def score(dice: list[int], category: str) -> int:
    counts = Counter(dice)

    if category in NUMBER_CATEGORIES:
        face = NUMBER_CATEGORIES[category]
        return face * counts[face]

    if category == FULL_HOUSE:
        return sum(dice) if sorted(counts.values()) == [2, 3] else 0

    if category == FOUR_OF_A_KIND:
        face, qty = counts.most_common(1)[0]
        return face * 4 if qty >= 4 else 0

    if category == LITTLE_STRAIGHT:
        return 30 if sorted(dice) == [1, 2, 3, 4, 5] else 0

    if category == BIG_STRAIGHT:
        return 30 if sorted(dice) == [2, 3, 4, 5, 6] else 0

    if category == CHOICE:
        return sum(dice)

    if category == YACHT:
        return 50 if len(counts) == 1 else 0

    return 0
