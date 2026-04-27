from typing import List

def bubble_sort(array: List[int]) -> None:
    is_ordered = False

    while not is_ordered:
        is_ordered = True
        for i in range(len(array) - 1):
            if array[i] > array[i + 1]:
                # swap tramite tuple packing e unpacking, per evitare l'uso di una
                # variabile temporanea
                array[i], array[i + 1] = array[i + 1], array[i]
                is_ordered = False

    print(f"Ordered array: {array}")