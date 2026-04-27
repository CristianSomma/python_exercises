from typing import List

from reverse_array import reverse_array
from bubble_sort import bubble_sort
from gaming_cards import check_for_tris
from string_combinations import string_combinations
from gaming_cards import Suit


def main() -> None:
    # dizionario: chiave (numero) e tupla che contiene
    # il nome del'esercizio e il riferimento alla funzione da eseguire
    exercises = {
        "1": ("Reverse array", reverse_array),
        "2": ("Bubble sort", bubble_sort),
        "3": ("Check for tris", check_for_tris),
        "4": ("String combinations", string_combinations),
    }

    print("Choose an exercise:")
    # .items() ritorna chiave valore, che tramite unpacking viene aperto
    # nei due componenti direttamente nel for (key e tuple).
    # il _ indica che l'elemento in quella posizione non ci interessa e quindi non viene
    # salvato in nessuna variabile locale.
    for key, (name, _) in exercises.items():
        print(f"  {key}. {name}")

    # .strip() rimuove gli spazi bianchi all'inizio e alla fine, compresi caratteri
    # di escape (\n, \t, ecc.)
    choice = input("> ").strip()

    if choice not in exercises:
        print("Invalid choice")
        return

    # apre chiave e valore:
    # name = exercise[choice][0]
    # func = exercise[choice][1]
    name, func = exercises[choice]
    print(f"\n--- {name} ---")

    if choice == "1":
        print("Hello!\nEnter all the numbers you want, to end insert 0:")
        numbers: List[int] = []
        # walrus operator:
        # assegna a num il valore ritornato dalla funzione e
        # dopo verifica la validità dell'espressione
        while num := int(input("> ")) != 0:
            numbers.append(num)

        func()
    elif choice == "2":
        # per ogni elemento nell'iterabile passato, in questo caso la stringa che è
        # una lista di caratteri, applica la funzione passata come primo parametro,
        # in questo caso int()
        array = list(map(int, input("Enter numbers separated by spaces: ").split()))
        func(array)
    elif choice == "3":
        cards = [(10, Suit.HEARTS), (10, Suit.SPADES), (7, Suit.CLUBS), (10, Suit.DIAMONDS)]
        print(f"Number of tris: {func(cards)}")
    elif choice == "4":
        s = input("Enter a 5-character string: ").strip()
        func(s)

if __name__ == "__main__":
    main()