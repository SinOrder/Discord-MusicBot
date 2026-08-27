"""
Stage 2: Generators and Iterators

Generators allow you to declare a function that behaves like an iterator.
They allow you to generate a sequence of values over time, rather than computing them all at once and holding them in memory.
This makes them highly memory efficient for large datasets.
"""

import itertools
import sys

def demonstrate_custom_iterator():
    print("--- 1. Custom Iterator ---")

    class Countdown:
        def __init__(self, start):
            self.current = start

        def __iter__(self):
            return self

        def __next__(self):
            if self.current <= 0:
                raise StopIteration

            value = self.current
            self.current -= 1
            return value

    for i in Countdown(3):
        print(i)
    print()

def demonstrate_generators():
    print("--- 2. Generators ---")

    # Generator Function
    def fibonacci_generator(n):
        a, b = 0, 1
        for _ in range(n):
            yield a
            a, b = b, a + b

    print("Fibonacci (first 5):", list(fibonacci_generator(5)))

    # Generator Expression
    # Notice the memory difference between a list comprehension and a generator expression
    list_comp = [x**2 for x in range(10000)]
    gen_expr = (x**2 for x in range(10000))

    print(f"List memory size: {sys.getsizeof(list_comp)} bytes")
    print(f"Generator memory size: {sys.getsizeof(gen_expr)} bytes\n")

def demonstrate_itertools():
    print("--- 3. Itertools ---")

    # itertools.count: infinite counter
    print("count():", list(itertools.islice(itertools.count(10, 2), 5)))

    # itertools.cycle: infinite cycle
    print("cycle():", list(itertools.islice(itertools.cycle(['A', 'B', 'C']), 7)))

    # itertools.chain: combine iterators
    print("chain():", list(itertools.chain([1, 2], ['a', 'b'])))

    # itertools.groupby: group items
    data = [('A', 1), ('A', 2), ('B', 3), ('C', 4), ('C', 5)]
    print("\ngroupby():")
    for key, group in itertools.groupby(data, key=lambda x: x[0]):
        print(f"Key: {key}, Group: {list(group)}")

if __name__ == "__main__":
    demonstrate_custom_iterator()
    demonstrate_generators()
    demonstrate_itertools()
