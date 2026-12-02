import re
def count_words(sentence: str) -> dict[str, int]:
    words: list[str] = re.findall(r"[a-z0-9]+(?:'[a-z0-9]+)*", sentence.lower())
    counts: dict = dict()
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts
