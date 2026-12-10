from itertools import zip_longest

def transpose(text: str) -> str:
    
    if not text:
        return ""
    
    splited_text = text.split("\n")
    max_len = max(len(s) for s in splited_text)
    sentinel = "\x00"
    padded_rows = [s.ljust(max_len, sentinel) for s in splited_text]
    
    transposed_lines = []
    for col in zip_longest(*padded_rows, fillvalue=sentinel):
        line = "".join(col)
        line = line.rstrip(sentinel)
        line = line.replace(sentinel, " ")
        transposed_lines.append(line)
    return "\n".join(transposed_lines)

