"""Finite binary code experiments; Python 3 standard library only."""
from itertools import product

def uniquely_decodable(words):
    words = tuple(words)
    if not words or any(not w or set(w) - {"0", "1"} for w in words):
        raise ValueError("Provide nonempty binary codewords")
    w = set(words)
    if len(w) != len(words):
        return False
    def quotient(a, b):
        return {v[len(u):] for u in a for v in b if v.startswith(u)}
    s = quotient(w, w) - {""}
    seen = set()
    while s:
        if "" in s or s & w:
            return False
        key = frozenset(s)
        if key in seen:
            return True
        seen.add(key)
        s = quotient(w, s) | quotient(s, w)
    return True

def parses(bits, code):
    if set(bits) - {"0", "1"} or any(not w or set(w) - {"0", "1"} for w in code.values()):
        raise ValueError("Provide binary strings and nonempty codewords")
    # Cap input length; parsing count may grow exponentially.
    if len(bits) > 16:
        raise ValueError("At most 16 bits")
    result = [[] for _ in range(len(bits) + 1)]
    result[0] = [()]
    for i in range(len(bits)):
        for name, word in code.items():
            if bits.startswith(word, i):
                result[i + len(word)].extend(p + (name,) for p in result[i])
    return result[-1]

def main():
    cases = [
        (("00", "01", "10"), True),
        (("0", "01", "11"), True),
        (("0", "01", "10"), False),
        (("0", "0", "1"), False),
        (("0", "10", "11"), True),
        (("0", "01", "1"), False),
    ]
    for words, expected in cases:
        actual = uniquely_decodable(words)
        assert actual == expected
        print(" ".join(words), "UD" if actual else "ambiguous")
    code = dict(zip("ABC", ("0", "01", "10")))
    assert set(parses("010", code)) == {("A", "C"), ("B", "A")}
    assert parses("00", code) == [("A", "A")]
    assert parses("1", code) == []
    assert parses("", code) == [()]
    assert parses("10001", dict(zip("ABC", ("00", "01", "1")))) == [("C", "A", "B")]
    for invalid in [(), ("",), ("2",)]:
        try:
            uniquely_decodable(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid input accepted")
    # Bounded independent collision search; not a proof of UD.
    for words, expected in cases:
        table = {}
        collision = False
        for n in range(1, 6):
            for seq in product(range(len(words)), repeat=n):
                bits = "".join(words[i] for i in seq)
                if bits in table and table[bits] != seq:
                    collision = True
                table[bits] = seq
        assert collision == (not expected)
    print("All checks passed")

if __name__ == "__main__":
    main()
