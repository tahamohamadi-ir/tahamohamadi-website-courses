"""Binary Huffman coding with an independent small-tree optimality oracle."""
from heapq import heapify, heappop, heappush
from itertools import count, product
from functools import lru_cache


def huffman(weights):
    weights = tuple(weights)
    if not weights or any(type(w) is not int or w <= 0 for w in weights):
        raise ValueError("positive integer weights required")
    serial = count()
    heap = [(w, next(serial), i) for i, w in enumerate(weights)]
    heapify(heap)
    merges = []
    while len(heap) > 1:
        a, _, left = heappop(heap)
        b, _, right = heappop(heap)
        merges.append(a + b)
        heappush(heap, (a + b, next(serial), (left, right)))
    words = [""] * len(weights)
    stack = [(heap[0][2], "")]
    while stack:
        node, prefix = stack.pop()
        if isinstance(node, int):
            words[node] = prefix or "0"
        else:
            stack.extend([(node[1], prefix + "1"), (node[0], prefix + "0")])
    return tuple(words), tuple(merges)


def encode(message, words):
    if any(type(i) is not int or not 0 <= i < len(words) for i in message):
        raise ValueError("unknown symbol")
    return "".join(words[i] for i in message)


def decode(bits, words):
    reverse = {w: i for i, w in enumerate(words)}
    prefixes = {w[:j] for w in words for j in range(len(w))}
    result, current = [], ""
    for bit in bits:
        current += bit
        if current in reverse:
            result.append(reverse[current])
            current = ""
        elif current not in prefixes:
            raise ValueError("invalid bitstream")
    if current:
        raise ValueError("truncated bitstream")
    return tuple(result)


@lru_cache(None)
def optimal_tree_cost(weights):
    """Exhaust all nontrivial root partitions; root depth is zero."""
    if len(weights) == 1:
        return 0
    n = len(weights)
    costs = []
    # Fix the first symbol on the left to avoid mirror duplicates.
    for mask in range(1, (1 << n) - 1, 2):
        left = tuple(weights[i] for i in range(n) if mask >> i & 1)
        right = tuple(weights[i] for i in range(n) if not (mask >> i & 1))
        costs.append(optimal_tree_cost(tuple(sorted(left))) +
                     optimal_tree_cost(tuple(sorted(right))))
    return sum(weights) + min(costs)


def main():
    words, merges = huffman((40, 30, 20, 10))
    assert words == ("0", "10", "111", "110")
    assert merges == (30, 60, 100)
    assert encode((0, 3, 1, 2), words) == "011010111"
    assert decode("011010111", words) == (0, 3, 1, 2)
    assert decode("", words) == ()
    assert huffman((7,))[0] == ("0",)
    assert decode("000", ("0",)) == (0, 0, 0)
    for bad in ("1", "11", "2"):
        try:
            decode(bad, words)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid stream accepted")
    for weights in ((), (0, 1), (-1, 2), (True, 1)):
        try:
            huffman(weights)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid weights accepted")
    tested = 0
    for n in range(2, 6):
        for weights in product(range(1, 4), repeat=n):
            words, merges = huffman(weights)
            cost = sum(w * len(c) for w, c in zip(weights, words))
            assert cost == sum(merges) == optimal_tree_cost(tuple(sorted(weights)))
            assert all(not b.startswith(a) for i, a in enumerate(words)
                       for j, b in enumerate(words) if i != j)
            message = tuple(range(n)) + tuple(reversed(range(n)))
            assert decode(encode(message, words), words) == message
            tested += 1
    print("All checks passed:", tested, "weight vectors vs exact tree oracle")


if __name__ == "__main__":
    main()
