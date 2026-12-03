def proverb(*input_data: list[str], qualifier: str=None) -> list[str]:
    
    if not input_data:
        return []

    qualifier: str = f"{qualifier} " if qualifier else ""

    output: list[str] = [
        f"For want of a {first} the {second} was lost."
        for first, second in zip(input_data, input_data[1:])
    ]
    output.append(f"And all for the want of a {qualifier}{input_data[0]}.")

    return output
