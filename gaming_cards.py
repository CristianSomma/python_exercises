from collections import Counter
from enum import Enum
from typing import List, Tuple

class Suit(Enum):
    DIAMONDS = 0   # Quadri
    HEARTS = 1     # Cuori
    CLUBS = 2      # Fiori
    SPADES = 3     # Picche

def check_for_tris(cards: List[Tuple[int, Suit]]) -> int:
    # da ogni carta si crea un nuovo iterabile di solamente il primo
    # elemento della tupla, quindi un iterabile con per ogni carta solo il valore.
    # poi, Counter() crea un dizionario con key: elemento, value: numero di occorrenze dell'elemento
    rank_counts = Counter(rank for rank, suit in cards)
    # sum() somma gli elementi dell'iterabile
    # l'iterabile risultante è composto da un 1 per ogni valore nel dizionario che ha almeno valore di 3
    return sum(1 for occurrences in rank_counts.values() if occurrences >= 3)