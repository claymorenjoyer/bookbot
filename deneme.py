import time

SUITS = ["Clubs", "Diamonds", "Hearts", "Spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]

# ---------- Your version ----------
class MyCard:
    def __init__(self, rank, suit):
        self.rank = RANKS.index(rank)
        self.suit = SUITS.index(suit)

    def __eq__(self, other):
        if self.rank == other.rank and self.suit == other.suit:
            return True
        return False

    def __lt__(self, other):
        if self.rank < other.rank or (self.rank == other.rank and self.suit < other.suit):
            return True
        return False

    def __gt__(self, other):
        if self.rank > other.rank or (self.rank == other.rank and self.suit > other.suit):
            return True
        return False

    def __str__(self):
        return f"{self.rank} of {self.suit}"


# ---------- Refactored version ----------
class BetterCard:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
        self.rank_index = RANKS.index(rank)
        self.suit_index = SUITS.index(suit)

    def __eq__(self, other):
        return (
            self.rank_index == other.rank_index and
            self.suit_index == other.suit_index
        )

    def __lt__(self, other):
        if self.rank_index == other.rank_index:
            return self.suit_index < other.suit_index
        return self.rank_index < other.rank_index

    def __gt__(self, other):
        if self.rank_index == other.rank_index:
            return self.suit_index > other.suit_index
        return self.rank_index > other.rank_index

    def __str__(self):
        return f"{self.rank} of {self.suit}"


def build_all_cards(CardClass):
    cards = []
    for r in RANKS:
        for s in SUITS:
            cards.append(CardClass(r, s))
    return cards


def benchmark(CardClass, iterations=50_000):
    cards = build_all_cards(CardClass)
    n = len(cards)
    eq_count = 0
    lt_count = 0
    gt_count = 0

    start = time.time()
    for _ in range(iterations):
        # compare many pairs
        for i in range(n - 1):
            a = cards[i]
            b = cards[i + 1]

            if a == b:
                eq_count += 1
            if a < b:
                lt_count += 1
            if a > b:
                gt_count += 1
    end = time.time()
    return end - start, eq_count, lt_count, gt_count


def main():
    print("Benchmarking MyCard...")
    t_my, eq_my, lt_my, gt_my = benchmark(MyCard)
    print(f"MyCard time: {t_my:.4f}s, eq={eq_my}, lt={lt_my}, gt={gt_my}")

    print("\nBenchmarking BetterCard...")
    t_better, eq_b, lt_b, gt_b = benchmark(BetterCard)
    print(f"BetterCard time: {t_better:.4f}s, eq={eq_b}, lt={lt_b}, gt={gt_b}")

    print("\nSpeed ratio (MyCard / BetterCard):", t_my / t_better if t_better else "inf")


if __name__ == "__main__":
    main()