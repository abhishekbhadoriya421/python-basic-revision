# file: dunder_demo.py
class Vec:
    def __init__(self, *xs):
        self.xs = list(xs)

    def __repr__(self):
        return f"Vec({self.xs})"

    def __len__(self):
        return len(self.xs)

    def __getitem__(self, i):
        return self.xs[i]

    def __add__(self, other):
        pairs = zip(self.xs, other.xs)
        return Vec(*[a + b for a, b in pairs])

    def __eq__(self, other):
        return self.xs == other.xs

v = Vec(1, 2, 3)
w = Vec(10, 20, 30)
print(v + w)
print(len(v), v[0], v == Vec(1, 2, 3))
print([x for x in v])