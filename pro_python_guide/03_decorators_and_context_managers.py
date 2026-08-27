"""
Stage 3: Decorators and Context Managers

Decorators provide a way to modify functions or classes.
Context managers allow you to allocate and release resources precisely when you want to.
"""

import time
import functools
from contextlib import contextmanager

def demonstrate_decorators():
    print("--- 1. Decorators ---")

    # Basic decorator using functools.wraps (preserves metadata)
    def timing_decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            result = func(*args, **kwargs)
            end_time = time.time()
            print(f"Function {func.__name__} took {end_time - start_time:.4f} seconds")
            return result
        return wrapper

    @timing_decorator
    def slow_function(delay):
        """A function that sleeps to simulate work."""
        time.sleep(delay)
        return "Done"

    print(f"Calling {slow_function.__name__}...")
    slow_function(0.5)
    print(f"Docstring: {slow_function.__doc__}\n")

    # Decorator with arguments
    def repeat(num_times):
        def decorator_repeat(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                for _ in range(num_times):
                    result = func(*args, **kwargs)
                return result
            return wrapper
        return decorator_repeat

    @repeat(num_times=3)
    def greet(name):
        print(f"Hello, {name}!")

    greet("Alice")
    print()


def demonstrate_context_managers():
    print("--- 2. Context Managers ---")

    # Class-based context manager
    class ManagedFile:
        def __init__(self, filename):
            print(f"Initializing ContextManager for {filename}")
            self.filename = filename

        def __enter__(self):
            print("Entering context (Acquiring Resource)")
            # In a real scenario, this is where you'd open the file
            return self

        def __exit__(self, exc_type, exc_val, exc_tb):
            print("Exiting context (Releasing Resource)")
            if exc_type:
                print(f"An exception occurred: {exc_val}")
            return False # Let exceptions propagate if False

    with ManagedFile("test.txt"):
        print("Doing work inside context")
    print()

    # Function-based context manager using contextlib
    @contextmanager
    def managed_resource():
        print("Acquiring resource...")
        resource = "My Resource"
        try:
            yield resource
        finally:
            print("Releasing resource...")

    with managed_resource() as res:
        print(f"Using {res}")

if __name__ == "__main__":
    demonstrate_decorators()
    demonstrate_context_managers()
