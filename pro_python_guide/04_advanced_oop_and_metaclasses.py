"""
Stage 4: Advanced Object-Oriented Programming (OOP) and Metaclasses

This covers memory optimization with __slots__, property decorators for encapsulation,
multiple inheritance (MRO), and the basics of metaclasses.
"""

def demonstrate_slots():
    print("--- 1. Using __slots__ for Memory Efficiency ---")

    class NormalClass:
        def __init__(self, x, y):
            self.x = x
            self.y = y

    class SlottedClass:
        __slots__ = ['x', 'y']
        def __init__(self, x, y):
            self.x = x
            self.y = y

    n = NormalClass(1, 2)
    s = SlottedClass(1, 2)

    print(f"Normal Class Dict: {n.__dict__}")
    try:
        print(s.__dict__)
    except AttributeError:
        print("Slotted Class does not have a __dict__, saving memory.")
    print()

def demonstrate_properties():
    print("--- 2. Properties (Encapsulation) ---")

    class Temperature:
        def __init__(self, celsius):
            # Using the setter immediately
            self.celsius = celsius

        @property
        def celsius(self):
            print("Getting temperature...")
            return self._celsius

        @celsius.setter
        def celsius(self, value):
            print("Setting temperature...")
            if value < -273.15:
                raise ValueError("Temperature below absolute zero is not possible")
            self._celsius = value

    t = Temperature(25)
    print(f"Current temp: {t.celsius}")
    try:
        t.celsius = -300
    except ValueError as e:
        print(f"Error caught: {e}")
    print()

def demonstrate_mro():
    print("--- 3. Multiple Inheritance and MRO ---")

    class A:
        def speak(self): print("A speaks")
    class B(A):
        def speak(self): print("B speaks")
    class C(A):
        def speak(self): print("C speaks")
    class D(B, C):
        pass

    d = D()
    d.speak()
    print("MRO (Method Resolution Order):", [cls.__name__ for cls in D.__mro__])
    print()

def demonstrate_metaclasses():
    print("--- 4. Metaclasses ---")

    # A metaclass that enforces that all methods are lowercase
    class LowercaseMeta(type):
        def __new__(cls, name, bases, dct):
            for key, value in dct.items():
                if callable(value) and not key.startswith('__') and any(c.isupper() for c in key):
                    raise TypeError(f"Method '{key}' in '{name}' must be lowercase")
            return super().__new__(cls, name, bases, dct)

    try:
        class ValidClass(metaclass=LowercaseMeta):
            def valid_method(self):
                pass

        class InvalidClass(metaclass=LowercaseMeta):
            def invalidMethod(self):
                pass
    except TypeError as e:
        print(f"Metaclass enforced rule: {e}")

if __name__ == "__main__":
    demonstrate_slots()
    demonstrate_properties()
    demonstrate_mro()
    demonstrate_metaclasses()
