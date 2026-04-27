from typing import List


def string_combinations(string: str) -> int:
    if len(string) != 5:
        raise Exception("The string has to be of five characters")

    combinations: List[str] = get_combinations(string)
    for combination in combinations:
        print(combination)

    return len(combinations)

def get_combinations(string: str) -> List[str]:
    if len(string) == 1:
        return [string]

    current_combinations = []
    # enumerate() ritorna un iterabile di tuple (indice, elemento)
    for i, char in enumerate(string):
        # compone una stringa con tutti i caratteri prima e dopo quello in posizione i
        remaining_chars = string[:i] + string[i + 1:]
        for combination in get_combinations(remaining_chars):
            current_combinations.append(f"{char}{combination}")

    return current_combinations