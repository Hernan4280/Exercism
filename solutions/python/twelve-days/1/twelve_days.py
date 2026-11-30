DAYS = [
    "first", "second", "third", "fourth", "fifth", "sixth",
    "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth",
]

GIFTS = [
    "a Partridge in a Pear Tree",
    "two Turtle Doves",
    "three French Hens",
    "four Calling Birds",
    "five Gold Rings",
    "six Geese-a-Laying",
    "seven Swans-a-Swimming",
    "eight Maids-a-Milking",
    "nine Ladies Dancing",
    "ten Lords-a-Leaping",
    "eleven Pipers Piping",
    "twelve Drummers Drumming",
]


def verse(day: int) -> str:

    gifts = GIFTS[:day][::-1]
    if day > 1:
        gifts[-1] = "and " + gifts[-1]
    return (
        f"On the {DAYS[day - 1]} day of Christmas my true love gave to me: "
        f"{', '.join(gifts)}."
    )


def recite(start_verse: int, end_verse: int) -> list[str]:

    return [verse(day) for day in range(start_verse, end_verse + 1)]
