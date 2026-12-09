"""Huffman coding using heapq."""


import heapq
from itertools import count


class HuffmanNode:
    def __init__(self, symbol=None, frequency=0, left=None, right=None):
        self.symbol = symbol
        self.frequency = frequency
        self.left = left
        self.right = right


def build_huffman_tree(frequencies):
    if not frequencies:
        raise ValueError("At least one symbol is required.")
    order = count()
    heap = [(freq, next(order), HuffmanNode(symbol, freq))
            for symbol, freq in frequencies.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        parent = HuffmanNode(frequency=f1 + f2, left=left, right=right)
        heapq.heappush(heap, (parent.frequency, next(order), parent))
    return heap[0][2]


def generate_codes(root):
    codes = {}

    def visit(node, prefix):
        if node is None:
            return
        if node.symbol is not None:
            codes[node.symbol] = prefix or "0"
        else:
            visit(node.left, prefix + "0")
            visit(node.right, prefix + "1")

    visit(root, "")
    return codes


if __name__ == "__main__":
    frequencies = {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16}
    codes = generate_codes(build_huffman_tree(frequencies))
    for symbol in sorted(codes):
        print(f"{symbol}: {codes[symbol]}")
    length = sum(frequencies[s] * len(code) for s, code in codes.items())
    print("Encoded length:", length, "bits")
