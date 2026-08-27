"""
Stage 1: Advanced Data Structures

Python has built-in data structures like lists, dicts, sets, and tuples.
However, the `collections` module provides specialized container datatypes.
The `dataclasses` module allows for creating classes mostly containing data.
"""

from collections import Counter, defaultdict, namedtuple, deque
from dataclasses import dataclass, field
from typing import List

def demonstrate_collections():
    print("--- 1. Collections Module ---")

    # Counter: counts hashable objects
    words = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
    word_count = Counter(words)
    print(f"Counter: {word_count}")
    print(f"Most common: {word_count.most_common(1)}\n")

    # defaultdict: provides a default value for missing keys
    # Avoids KeyError and manual initialization
    d = defaultdict(list)
    d['fruits'].append('apple')
    d['fruits'].append('banana')
    d['vegetables'].append('carrot')
    print(f"defaultdict: {dict(d)}\n")

    # namedtuple: creates tuple subclasses with named fields
    Point = namedtuple('Point', ['x', 'y'])
    p = Point(10, 20)
    print(f"namedtuple: Point(x={p.x}, y={p.y})\n")

    # deque: list-like container with fast appends and pops on either end
    dq = deque(['b', 'c'])
    dq.append('d')
    dq.appendleft('a')
    print(f"deque: {dq}\n")

@dataclass
class InventoryItem:
    """Class for keeping track of an item in inventory."""
    name: str
    unit_price: float
    quantity_on_hand: int = 0
    # Use field() for mutable default values to avoid shared state across instances
    tags: List[str] = field(default_factory=list)

    def total_cost(self) -> float:
        return self.unit_price * self.quantity_on_hand

def demonstrate_dataclasses():
    print("--- 2. Dataclasses ---")
    item = InventoryItem("Laptop", 1000.0, 5, ["electronics", "computers"])
    print(f"Item: {item}")
    print(f"Total Cost: ${item.total_cost()}\n")

if __name__ == "__main__":
    demonstrate_collections()
    demonstrate_dataclasses()
