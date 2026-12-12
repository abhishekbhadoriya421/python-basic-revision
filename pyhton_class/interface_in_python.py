from abc import ABC,abstractmethod


class A(ABC):
    # Abstract method = only a rule. Every child class MUST write its own test().
    # The "..." means this method does nothing here.
    @abstractmethod
    def test(self,name): ...

    # Normal method: B gets this for free through inheritance.
    def print_name(self):
        print(self.name)


class B(A):
    # ERROR 1 (fixed): b = B("Abhishek") gave
    #   TypeError: B() takes no arguments
    # because B had no __init__ to receive the name.
    # ERROR 2 (fixed): print_name() gave
    #   AttributeError: 'B' object has no attribute 'name'
    # because self.name was never set anywhere.
    # Fix for both: add __init__ and store the name in self.name.
    def __init__(self, name):
        self.name = name

    def test2(self):
        print("Test 2")

    # ERROR 3 (fixed): this used to be
    #   return super().test(name)
    # which calls A.test, and A.test is just "..." (does nothing),
    # so the name was thrown away. The child must write the real code itself.
    def test(self, name):
        self.name = name


b = B("Abhishek")

b.test2()
b.print_name()      # Abhishek

b.test("Yash")      # test() changes the name
b.print_name()      # Yash
