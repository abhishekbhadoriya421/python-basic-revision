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


"""
dunder_methods.py
=================
Python ke saare important dunder (magic) methods, ek hi file mein, working examples ke saath.

Chalane ke liye:   python dunder_methods.py

Index
-----
 1. Object banana / mitana      __new__, __init__, __del__
 2. String representation       __repr__, __str__, __format__, __bytes__
 3. Comparison aur hash         __eq__, __ne__, __lt__, __le__, __gt__, __ge__, __hash__
 4. Truth aur type conversion   __bool__, __int__, __float__, __index__, __round__,
                                __floor__, __ceil__, __trunc__
 5. Container (list/dict jaisa) __len__, __getitem__, __setitem__, __delitem__,
                                __contains__, __iter__, __reversed__, __missing__
 6. Iterator protocol           __iter__, __next__
 7. Callable object             __call__
 8. Context manager             __enter__, __exit__
 9. Arithmetic operators        __add__, __sub__, __mul__, __truediv__, __floordiv__,
                                __mod__, __pow__, __neg__, __pos__, __abs__, __matmul__,
                                __radd__, __rmul__, __iadd__
10. Bitwise operators           __and__, __or__, __xor__, __invert__, __lshift__, __rshift__
11. Attribute access            __getattr__, __getattribute__, __setattr__, __delattr__, __dir__
12. Descriptors                 __get__, __set__, __delete__, __set_name__
13. Class level hooks           __init_subclass__, __class_getitem__, __slots__
14. Copy                        __copy__, __deepcopy__
15. Async                       __aenter__, __aexit__, __aiter__, __anext__, __await__
16. Special attributes          __class__, __dict__, __doc__, __name__, __module__, __mro__
"""

import asyncio
import copy
import math


def section(title):
    print(f"\n{'=' * 10} {title} {'=' * 10}")


# ---------------------------------------------------------------------------
# 1. Object banana / mitana: __new__, __init__, __del__
# ---------------------------------------------------------------------------
class Demo:
    def __new__(cls, *args, **kwargs):
        # Sabse pehle chalta hai. Yeh object BANATA hai (memory allocate karta hai).
        print("  __new__  : object bana")
        return super().__new__(cls)

    def __init__(self, name):
        # __new__ ke baad chalta hai. Yeh object ko SET UP karta hai.
        print("  __init__ : data set hua")
        self.name = name

    def __del__(self):
        # Object memory se hatne se pehle chalta hai (destructor).
        print(f"  __del__  : '{self.name}' delete hua")


class Singleton:
    """__new__ ka asli use: hamesha ek hi object return karo."""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


def demo_creation():
    section("1. __new__, __init__, __del__")
    d = Demo("demo")
    del d  # CPython mein reference khatam hote hi __del__ chalta hai
    print("  Singleton check:", Singleton() is Singleton())  # True


# ---------------------------------------------------------------------------
# 2. String representation: __repr__, __str__, __format__, __bytes__
# ---------------------------------------------------------------------------
class Book:
    def __init__(self, title, pages, price):
        self.title = title
        self.pages = pages
        self.price = price

    def __repr__(self):
        # Developer ke liye: unambiguous, code jaisa
        return f"Book(title={self.title!r}, pages={self.pages}, price={self.price})"

    def __str__(self):
        # User ke liye: readable
        return f"{self.title} ({self.pages} pages)"

    def __format__(self, spec):
        # f"{book:short}" ya format(book, "short") pe chalta hai
        if spec == "short":
            return self.title
        if spec == "price":
            return f"Rs.{self.price:.2f}"
        return str(self)

    def __bytes__(self):
        # bytes(book) pe chalta hai
        return self.title.encode("utf-8")


def demo_strings():
    section("2. __repr__, __str__, __format__, __bytes__")
    b = Book("Python Basics", 300, 499)
    print("  print(b)      :", b)             # __str__
    print("  repr(b)       :", repr(b))       # __repr__
    print("  [b] (list)    :", [b])           # list ke andar __repr__ use hota hai
    print("  f'{b:short}'  :", f"{b:short}")  # __format__
    print("  f'{b:price}'  :", f"{b:price}")
    print("  bytes(b)      :", bytes(b))      # __bytes__


# ---------------------------------------------------------------------------
# 3. Comparison aur hash
# ---------------------------------------------------------------------------
class Version:
    def __init__(self, major, minor):
        self.major = major
        self.minor = minor

    def _key(self):
        return (self.major, self.minor)

    def __eq__(self, other):      # ==
        return self._key() == other._key()

    def __ne__(self, other):      # !=  (Python __eq__ se khud bana leta hai, par likh bhi sakte ho)
        return self._key() != other._key()

    def __lt__(self, other):      # <
        return self._key() < other._key()

    def __le__(self, other):      # <=
        return self._key() <= other._key()

    def __gt__(self, other):      # >
        return self._key() > other._key()

    def __ge__(self, other):      # >=
        return self._key() >= other._key()

    def __hash__(self):
        # __eq__ likhne ke baad __hash__ bhi chahiye, tabhi set/dict key ban sakta hai
        return hash(self._key())

    def __repr__(self):
        return f"Version({self.major}.{self.minor})"


def demo_comparison():
    section("3. __eq__, __ne__, __lt__, __le__, __gt__, __ge__, __hash__")
    a, b = Version(1, 2), Version(1, 5)
    print("  a == b :", a == b)
    print("  a != b :", a != b)
    print("  a <  b :", a < b)
    print("  a <= b :", a <= b)
    print("  a >  b :", a > b)
    print("  a >= b :", a >= b)
    print("  sorted :", sorted([Version(2, 0), a, b]))
    print("  set    :", {Version(1, 0), Version(1, 0), Version(2, 0)})  # duplicate hat gaya
    print("  dict key:", {Version(1, 0): "stable"}[Version(1, 0)])


# ---------------------------------------------------------------------------
# 4. Truth aur type conversion
# ---------------------------------------------------------------------------
class Score:
    def __init__(self, value):
        self.value = value

    def __bool__(self):                  # if obj:
        return self.value != 0

    def __int__(self):                   # int(obj)
        return int(self.value)

    def __float__(self):                 # float(obj)
        return float(self.value)

    def __index__(self):                 # list[obj], hex(obj), range(obj) mein index ki tarah
        return int(self.value)

    def __round__(self, ndigits=None):   # round(obj)
        return round(self.value, ndigits)

    def __floor__(self):                 # math.floor(obj)
        return math.floor(self.value)

    def __ceil__(self):                  # math.ceil(obj)
        return math.ceil(self.value)

    def __trunc__(self):                 # math.trunc(obj)
        return math.trunc(self.value)


def demo_conversion():
    section("4. __bool__, __int__, __float__, __index__, __round__ ...")
    s = Score(2.7)
    print("  bool(Score(0))  :", bool(Score(0)))
    print("  bool(s)         :", bool(s))
    print("  int(s)          :", int(s))
    print("  float(s)        :", float(s))
    print("  round(s)        :", round(s))
    print("  round(s, 1)     :", round(s, 1))
    print("  math.floor(s)   :", math.floor(s))
    print("  math.ceil(s)    :", math.ceil(s))
    print("  math.trunc(s)   :", math.trunc(s))
    print("  [10,20,30][s]   :", [10, 20, 30][s])  # __index__ ki wajah se chalta hai


# ---------------------------------------------------------------------------
# 5. Container: __len__, __getitem__, __setitem__, __delitem__, __contains__,
#                __iter__, __reversed__, __missing__
# ---------------------------------------------------------------------------
class Playlist:
    def __init__(self, songs=None):
        self.songs = list(songs or [])

    def __len__(self):                 # len(p)
        return len(self.songs)

    def __getitem__(self, index):      # p[0], p[0:2]
        return self.songs[index]

    def __setitem__(self, index, v):   # p[0] = "x"
        self.songs[index] = v

    def __delitem__(self, index):      # del p[0]
        del self.songs[index]

    def __contains__(self, song):      # "x" in p
        return song in self.songs

    def __iter__(self):                # for s in p
        return iter(self.songs)

    def __reversed__(self):            # reversed(p)
        return reversed(self.songs)

    def __repr__(self):
        return f"Playlist({self.songs})"


class FriendlyDict(dict):
    def __missing__(self, key):
        # d[key] mein key na mile to dict KeyError ki jagah yeh chalata hai
        return f"<{key} nahi mila>"


def demo_container():
    section("5. Container methods")
    p = Playlist(["A", "B", "C", "D"])
    print("  len(p)          :", len(p))
    print("  p[0]            :", p[0])
    print("  p[1:3] (slice)  :", p[1:3])
    p[0] = "Z"
    print("  p[0]='Z'        :", p)
    del p[1]
    print("  del p[1]        :", p)
    print("  'C' in p        :", "C" in p)
    print("  'Q' in p        :", "Q" in p)
    print("  for loop        :", [s for s in p])
    print("  reversed        :", list(reversed(p)))

    d = FriendlyDict(a=1)
    print("  d['a']          :", d["a"])
    print("  d['zzz']        :", d["zzz"])  # __missing__


# ---------------------------------------------------------------------------
# 6. Iterator protocol: __iter__, __next__
# ---------------------------------------------------------------------------
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self                     # iterator khud hi iterable bhi hai

    def __next__(self):
        if self.current <= 0:
            raise StopIteration         # loop ko rokne ka tareeka
        value = self.current
        self.current -= 1
        return value


def demo_iterator():
    section("6. __iter__, __next__")
    print("  Countdown(5):", list(Countdown(5)))
    it = iter(Countdown(2))
    print("  next:", next(it), next(it))


# ---------------------------------------------------------------------------
# 7. Callable: __call__
# ---------------------------------------------------------------------------
class Multiplier:
    def __init__(self, n):
        self.n = n

    def __call__(self, x):              # obj(x)
        return x * self.n


def demo_call():
    section("7. __call__")
    double = Multiplier(2)
    triple = Multiplier(3)
    print("  double(5):", double(5))
    print("  triple(5):", triple(5))
    print("  callable(double):", callable(double))


# ---------------------------------------------------------------------------
# 8. Context manager: __enter__, __exit__
# ---------------------------------------------------------------------------
class Resource:
    def __init__(self, name, suppress=False):
        self.name = name
        self.suppress = suppress

    def __enter__(self):                # with ... as r  (start)
        print(f"  [{self.name}] open")
        return self

    def __exit__(self, exc_type, exc, tb):   # with block ke baad, error aaye ya na aaye
        print(f"  [{self.name}] close (error: {exc_type.__name__ if exc_type else None})")
        return self.suppress            # True return karo to error dab jata hai


def demo_context_manager():
    section("8. __enter__, __exit__")
    with Resource("file") as r:
        print("  andar kaam chal raha hai:", r.name)

    with Resource("risky", suppress=True):
        raise ValueError("boom")        # __exit__ ne dabaa diya
    print("  program aage chal raha hai")


# ---------------------------------------------------------------------------
# 9. Arithmetic operators
# ---------------------------------------------------------------------------
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        return isinstance(other, Vector) and (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __add__(self, o):               # a + b
        return Vector(self.x + o.x, self.y + o.y)

    def __radd__(self, o):              # 0 + a   (sum() ke liye zaroori)
        if o == 0:
            return self
        return NotImplemented

    def __sub__(self, o):               # a - b
        return Vector(self.x - o.x, self.y - o.y)

    def __mul__(self, k):               # a * 3
        return Vector(self.x * k, self.y * k)

    def __rmul__(self, k):              # 3 * a
        return self * k

    def __truediv__(self, k):           # a / 2
        return Vector(self.x / k, self.y / k)

    def __floordiv__(self, k):          # a // 2
        return Vector(self.x // k, self.y // k)

    def __mod__(self, k):               # a % 2
        return Vector(self.x % k, self.y % k)

    def __pow__(self, n):               # a ** 2
        return Vector(self.x ** n, self.y ** n)

    def __neg__(self):                  # -a
        return Vector(-self.x, -self.y)

    def __pos__(self):                  # +a
        return Vector(+self.x, +self.y)

    def __abs__(self):                  # abs(a)  -> length
        return math.hypot(self.x, self.y)

    def __matmul__(self, o):            # a @ b   -> dot product
        return self.x * o.x + self.y * o.y

    def __iadd__(self, o):              # a += b  (in-place, wahi object badalta hai)
        self.x += o.x
        self.y += o.y
        return self


def demo_arithmetic():
    section("9. Arithmetic operators")
    a, b = Vector(1, 2), Vector(3, 4)
    print("  a + b      :", a + b)
    print("  a - b      :", a - b)
    print("  a * 3      :", a * 3)
    print("  3 * a      :", 3 * a)          # __rmul__
    print("  b / 2      :", b / 2)
    print("  b // 2     :", b // 2)
    print("  b % 2      :", b % 2)
    print("  a ** 2     :", a ** 2)
    print("  -a         :", -a)
    print("  +a         :", +a)
    print("  abs(b)     :", abs(b))
    print("  a @ b      :", a @ b)
    print("  sum([a,b]) :", sum([a, b]))     # __radd__ use hota hai (0 + a)
    c = Vector(1, 1)
    c += a                                   # __iadd__
    print("  c += a     :", c)


# ---------------------------------------------------------------------------
# 10. Bitwise operators
# ---------------------------------------------------------------------------
class Flags:
    def __init__(self, v):
        self.v = v

    def __repr__(self):
        return f"Flags({self.v:04b})"

    def __and__(self, o):               # a & b
        return Flags(self.v & o.v)

    def __or__(self, o):                # a | b
        return Flags(self.v | o.v)

    def __xor__(self, o):               # a ^ b
        return Flags(self.v ^ o.v)

    def __invert__(self):               # ~a  (4 bit tak)
        return Flags(~self.v & 0b1111)

    def __lshift__(self, n):            # a << n
        return Flags(self.v << n)

    def __rshift__(self, n):            # a >> n
        return Flags(self.v >> n)


def demo_bitwise():
    section("10. Bitwise operators")
    a, b = Flags(0b1100), Flags(0b1010)
    print("  a & b :", a & b)
    print("  a | b :", a | b)
    print("  a ^ b :", a ^ b)
    print("  ~a    :", ~a)
    print("  a << 1:", a << 1)
    print("  a >> 1:", a >> 1)


# ---------------------------------------------------------------------------
# 11. Attribute access
# ---------------------------------------------------------------------------
class AttrDemo:
    def __init__(self):
        self.name = "Abhishek"              # __setattr__ yahan bhi chalta hai

    def __getattr__(self, name):
        # Sirf tab chalta hai jab normal tareeke se attribute NA mile
        return f"<{name} defined nahi hai>"

    def __setattr__(self, name, value):
        # Har assignment pe chalta hai: obj.x = 5
        print(f"  __setattr__    : {name} = {value!r}")
        super().__setattr__(name, value)    # asli kaam parent se karwao (warna recursion)

    def __delattr__(self, name):
        # del obj.x pe chalta hai
        print(f"  __delattr__    : {name}")
        super().__delattr__(name)

    def __dir__(self):
        # dir(obj) ko customize karta hai
        return ["name", "custom_a", "custom_b"]


class Spy:
    x = 10

    def __getattribute__(self, name):
        # Har attribute access pe chalta hai (jo mile tab bhi)
        print(f"  __getattribute__: {name}")
        return super().__getattribute__(name)


def demo_attributes():
    section("11. __getattr__, __getattribute__, __setattr__, __delattr__, __dir__")
    o = AttrDemo()
    print("  o.name   :", o.name)            # mila, __getattr__ nahi chala
    print("  o.age    :", o.age)             # nahi mila, __getattr__ chala
    o.city = "Faridabad"
    del o.city
    print("  dir(o)   :", dir(o))
    s = Spy()
    print("  s.x      :", s.x)


# ---------------------------------------------------------------------------
# 12. Descriptors: __get__, __set__, __delete__, __set_name__
# ---------------------------------------------------------------------------
class Positive:
    """Reusable validator: koi bhi attribute negative nahi ho sakta."""

    def __set_name__(self, owner, name):
        # Class banate waqt chalta hai, batata hai ki attribute ka naam kya hai
        self.private_name = "_" + name

    def __get__(self, obj, objtype=None):
        if obj is None:                      # Class.price pe descriptor khud
            return self
        return getattr(obj, self.private_name)

    def __set__(self, obj, value):
        if value < 0:
            raise ValueError("negative value allowed nahi hai")
        setattr(obj, self.private_name, value)

    def __delete__(self, obj):
        delattr(obj, self.private_name)


class Product:
    price = Positive()
    quantity = Positive()

    def __init__(self, price, quantity):
        self.price = price                   # Positive.__set__ chalega
        self.quantity = quantity


def demo_descriptor():
    section("12. __get__, __set__, __delete__, __set_name__")
    p = Product(100, 5)
    print("  p.price    :", p.price)
    p.price = 250
    print("  p.price=250:", p.price)
    try:
        p.quantity = -1
    except ValueError as e:
        print("  error      :", e)


# ---------------------------------------------------------------------------
# 13. Class level hooks: __init_subclass__, __class_getitem__, __slots__
# ---------------------------------------------------------------------------
class Plugin:
    registry = []

    def __init_subclass__(cls, **kwargs):
        # Jab bhi koi Plugin ka subclass banta hai, yeh apne aap chalta hai
        super().__init_subclass__(**kwargs)
        Plugin.registry.append(cls.__name__)


class CsvPlugin(Plugin):
    pass


class JsonPlugin(Plugin):
    pass


class Box:
    def __class_getitem__(cls, item):
        # Box[int] likhne pe chalta hai (typing / generics jaisa)
        return f"Box of {item.__name__}"


class Point:
    __slots__ = ("x", "y")                  # sirf yehi attributes allowed, memory bhi bachti hai

    def __init__(self, x, y):
        self.x = x
        self.y = y


def demo_class_hooks():
    section("13. __init_subclass__, __class_getitem__, __slots__")
    print("  registry :", Plugin.registry)
    print("  Box[int] :", Box[int])
    p = Point(1, 2)
    try:
        p.z = 3
    except AttributeError as e:
        print("  slots    : p.z nahi laga sakte ->", e)


# ---------------------------------------------------------------------------
# 14. Copy: __copy__, __deepcopy__
# ---------------------------------------------------------------------------
class Doc:
    def __init__(self, text, tags):
        self.text = text
        self.tags = tags

    def __copy__(self):                      # copy.copy(doc)
        print("  __copy__ chala")
        return Doc(self.text, self.tags)     # tags list SHARED rahegi

    def __deepcopy__(self, memo):            # copy.deepcopy(doc)
        print("  __deepcopy__ chala")
        return Doc(self.text, copy.deepcopy(self.tags, memo))


def demo_copy():
    section("14. __copy__, __deepcopy__")
    d = Doc("hello", ["a", "b"])
    shallow = copy.copy(d)
    deep = copy.deepcopy(d)
    d.tags.append("c")
    print("  original tags:", d.tags)
    print("  shallow tags :", shallow.tags)   # change dikhega (shared)
    print("  deep tags    :", deep.tags)      # change nahi dikhega


# ---------------------------------------------------------------------------
# 15. Async: __aenter__, __aexit__, __aiter__, __anext__, __await__
# ---------------------------------------------------------------------------
class AsyncConn:
    async def __aenter__(self):              # async with ...
        print("  connection open")
        return self

    async def __aexit__(self, exc_type, exc, tb):
        print("  connection close")


class AsyncRange:
    def __init__(self, n):
        self.n = n
        self.i = 0

    def __aiter__(self):                     # async for ...
        return self

    async def __anext__(self):
        if self.i >= self.n:
            raise StopAsyncIteration
        self.i += 1
        await asyncio.sleep(0)
        return self.i - 1


class Waiter:
    def __await__(self):                     # await obj
        yield from asyncio.sleep(0).__await__()
        return "waiter ka kaam ho gaya"


async def _async_main():
    async with AsyncConn():
        print("  andar kaam")
    async for i in AsyncRange(3):
        print("  async for:", i)
    print("  await     :", await Waiter())


def demo_async():
    section("15. __aenter__, __aexit__, __aiter__, __anext__, __await__")
    asyncio.run(_async_main())


# ---------------------------------------------------------------------------
# 16. Special attributes
# ---------------------------------------------------------------------------
class Person:
    """Ek simple Person class."""

    def __init__(self, name):
        self.name = name


def demo_special_attributes():
    section("16. Special attributes")
    p = Person("Abhishek")
    print("  p.__class__        :", p.__class__)
    print("  p.__dict__         :", p.__dict__)
    print("  Person.__name__    :", Person.__name__)
    print("  Person.__doc__     :", Person.__doc__)
    print("  Person.__module__  :", Person.__module__)
    print("  Person.__bases__   :", Person.__bases__)
    print("  Person.__mro__     :", Person.__mro__)
    print("  __name__ (is file) :", __name__)


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    demo_creation()
    demo_strings()
    demo_comparison()
    demo_conversion()
    demo_container()
    demo_iterator()
    demo_call()
    demo_context_manager()
    demo_arithmetic()
    demo_bitwise()
    demo_attributes()
    demo_descriptor()
    demo_class_hooks()
    demo_copy()
    demo_async()
    demo_special_attributes()