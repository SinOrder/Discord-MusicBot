"""
Stage 6: Advanced Type Hinting and Generics

Python remains dynamically typed at runtime, but static type checking (via mypy)
helps catch errors early. Advanced typing features include Generics, Protocols (Duck Typing),
and specific type hints like Callable and Optional.
"""

from typing import TypeVar, Generic, List, Callable, Optional, Protocol

# --- 1. Generics ---
# T can be any type
T = TypeVar('T')

class Stack(Generic[T]):
    def __init__(self) -> None:
        self.items: List[T] = []

    def push(self, item: T) -> None:
        self.items.append(item)

    def pop(self) -> T:
        return self.items.pop()

def demonstrate_generics():
    print("--- 1. Generics ---")
    int_stack = Stack[int]()
    int_stack.push(1)
    int_stack.push(2)
    print(f"Popped from int stack: {int_stack.pop()}")

    str_stack = Stack[str]()
    str_stack.push("hello")
    print(f"Popped from str stack: {str_stack.pop()}\n")

# --- 2. Callables and Optionals ---
def process_data(data: List[int], modifier: Callable[[int], int], suffix: Optional[str] = None) -> List[str]:
    """
    Takes a list of ints, a function that modifies an int and returns an int,
    and an optional string suffix. Returns a list of strings.
    """
    result = []
    for item in data:
        modified = modifier(item)
        if suffix:
            result.append(f"{modified}_{suffix}")
        else:
            result.append(str(modified))
    return result

def demonstrate_callables():
    print("--- 2. Callables and Optionals ---")
    my_data = [1, 2, 3]

    # Passing a lambda as a Callable
    res1 = process_data(my_data, lambda x: x * 10)
    print(f"Without suffix: {res1}")

    res2 = process_data(my_data, lambda x: x * 10, suffix="USD")
    print(f"With suffix: {res2}\n")

# --- 3. Protocols (Structural Subtyping / Static Duck Typing) ---
class Drivable(Protocol):
    def drive(self) -> None:
        ...

class Car:
    def drive(self) -> None:
        print("Car is driving")

class Bike:
    def drive(self) -> None:
        print("Bike is driving")

class Plane:
    def fly(self) -> None:
        print("Plane is flying")

def start_journey(vehicle: Drivable) -> None:
    vehicle.drive()

def demonstrate_protocols():
    print("--- 3. Protocols (Structural Subtyping) ---")
    c = Car()
    b = Bike()
    p = Plane()

    start_journey(c) # OK
    start_journey(b) # OK

    # If run through mypy, start_journey(p) would flag an error because Plane doesn't have drive()
    # start_journey(p) # Error: Plane is not Drivable

if __name__ == "__main__":
    demonstrate_generics()
    demonstrate_callables()
    demonstrate_protocols()
