"""
Topic 43 - Advanced Python: Write Classes like a Library Author
Topik 43 - Python Tingkat Lanjut: Menulis Class seperti Pembuat Library
=======================================================================
EN: Topics covered in this lesson file. Read it before advanced_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum advanced_exercises_unsolved.py.

    1. Special methods                     | Special method
    2. Objects like a list                 | Objek seperti list
    3. dataclass: less typing              | dataclass: lebih sedikit mengetik
    4. property: attributes that think     | property: atribut yang berpikir
    5. yield: one thing at a time          | yield: satu per satu
    6. Abstract classes: a promise         | Class abstrak: sebuah janji
    7. Objects inside objects              | Objek di dalam objek
    8. Functions that change functions     | Fungsi yang mengubah fungsi
    9. Decorators with settings            | Decorator dengan pengaturan
   10. with: clean up, always              | with: selalu merapikan
   11. Where you will meet this            | Di mana kamu akan bertemu ini
   12. Common mistakes                     | Kesalahan umum

Run this file:  python advanced_basics.py
EN: Only plain Python. You need Topic 10 (classes) and Topic 12.
ID: Hanya Python biasa. Kamu butuh Topik 10 (class) dan Topik 12.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from functools import wraps


# ---------------------------------------------------------------------------
# 1. Special methods
# EN: You already know __init__ and __str__. There are many more, and Python calls them for you:
#         repr(a)  -> a.__repr__()       the text for programmers (print of a list uses it)
#         a == b   -> a.__eq__(b)        without it, two objects are only equal if they are the SAME object
#         a + b    -> a.__add__(b)
#         a < b    -> a.__lt__(b)
#     That is why + works for numbers, texts and lists, and does something different for each.
# ID: Kamu sudah kenal __init__ dan __str__. Masih banyak yang lain, dan Python memanggilnya untukmu (lihat daftar di
#     atas): repr adalah teks untuk programmer, dan tanpa __eq__ dua objek hanya sama kalau keduanya objek yang SAMA.
#     Karena itu + bekerja untuk angka, teks, dan list, dan berbeda artinya untuk masing-masing.
# ---------------------------------------------------------------------------
class Money:
    def __init__(self, rupiah):
        self.rupiah = rupiah

    def __repr__(self):
        return f"Money({self.rupiah})"

    def __eq__(self, other):
        return isinstance(other, Money) and self.rupiah == other.rupiah

    def __add__(self, other):
        return Money(self.rupiah + other.rupiah)


print(Money(5000) + Money(2000))                        # Money(7000)
print(Money(5000) == Money(5000), Money(5000) == 5000, [Money(1), Money(2)])  # True False [Money(1), Money(2)]


# ---------------------------------------------------------------------------
# 2. Objects like a list
# EN: __len__ makes len() work, __getitem__ makes [ ] work. With __getitem__ even a for loop works: Python asks for
#     place 0, 1, 2 ... until an IndexError comes.
# ID: __len__ membuat len() bekerja, __getitem__ membuat [ ] bekerja. Dengan __getitem__, loop for pun bekerja: Python
#     meminta posisi 0, 1, 2 ... sampai muncul IndexError.
# ---------------------------------------------------------------------------
class Week:
    def __init__(self, days):
        self.days = days

    def __len__(self):
        return len(self.days)

    def __getitem__(self, place):
        return self.days[place].upper()


week = Week(["mon", "tue", "wed"])
print(len(week), week[0], week[-1], [day for day in week], "TUE" in week)  # 3 MON WED ['MON', 'TUE', 'WED'] True


# ---------------------------------------------------------------------------
# 3. dataclass: less typing
# EN: @dataclass writes __init__, __repr__ and __eq__ for you, from the list of fields. A list as default
#     value must be written as field(default_factory=list), so that every object gets its own (see Topic 36!).
#     __post_init__ runs right after __init__: the place for checks.
# ID: @dataclass menuliskan __init__, __repr__, dan __eq__ untukmu, dari daftar field-nya. List sebagai nilai default
#     harus ditulis field(default_factory=list), supaya setiap objek punya list sendiri (lihat Topik 36!).
#     __post_init__
#     berjalan tepat setelah __init__: tempat untuk pemeriksaan.
# ---------------------------------------------------------------------------
@dataclass
class Book:
    title: str
    pages: int = 100
    readers: list = field(default_factory=list)

    def __post_init__(self):
        if self.pages <= 0:
            raise ValueError("A book needs pages.")


print(Book("Bumi", 440), Book("Hujan") == Book("Hujan"))  # Book(title='Bumi', pages=440, readers=[]) True
try:
    Book("Empty", 0)
except ValueError as error:
    print("ValueError:", error)                         # ValueError: A book needs pages.


# ---------------------------------------------------------------------------
# 4. property: attributes that think
# EN: @property makes a method look like an attribute: circle.area, without ( ). With @name.setter you also
#     decide what happens at circle.radius = 5. The real value lives in an attribute with an underscore. In
#     __init__ you may already use self.radius = ..., and then the check of the setter runs there too.
# ID: @property membuat sebuah method terlihat seperti atribut: circle.area, tanpa ( ). Dengan @nama.setter
#     kamu juga menentukan apa yang terjadi pada circle.radius = 5. Nilai aslinya disimpan di atribut dengan
#     garis bawah. Di __init__ kamu sudah boleh menulis self.radius = ..., dan pemeriksaan di setter ikut
#     berjalan.
# ---------------------------------------------------------------------------
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("A radius can't be negative.")
        self._radius = value

    @property
    def area(self):
        return 3.14 * self.radius ** 2


circle = Circle(2)
circle.radius = 10
print(circle.radius, circle.area)                       # 10 314.0
try:
    circle.radius = -1
except ValueError as error:
    print("ValueError:", error, "| still / masih", circle.radius)  # ValueError: A radius can't be negative. | still / masih 10


# ---------------------------------------------------------------------------
# 5. yield: one thing at a time
# EN: A function with yield is a generator. It doesn't run when you call it! It runs until the first yield
#     when somebody asks for a value, pauses there, and goes on at the next question. So it can handle a file
#     of 50 GB, or a list without an end.
# ID: Fungsi dengan yield adalah generator. Ia tidak berjalan saat dipanggil! Ia berjalan sampai yield pertama
#     ketika ada yang meminta nilai, berhenti sejenak di sana, dan lanjut saat diminta lagi. Jadi ia sanggup
#     menangani file 50 GB, atau deretan yang tidak ada akhirnya.
# ---------------------------------------------------------------------------
def count_from(number):
    while True:
        yield number
        number += 1


numbers = count_from(7)
print(next(numbers), next(numbers), next(numbers))      # 7 8 9


def without_empty(lines):
    for line in lines:
        if line.strip():
            yield line.strip()


print(list(without_empty(["a ", "", " b"])))            # ['a', 'b']


# ---------------------------------------------------------------------------
# 6. Abstract classes: a promise
# EN: An abstract class (ABC) lists the methods that every child must have. Python refuses to make an object
#     while one is missing. So you notice it at once and not three weeks later. Everyone who gets a Shape
#     knows: area() exists.
# ID: Class abstrak (ABC) berisi daftar method yang harus dimiliki setiap turunannya. Python menolak membuat
#     objek selama masih ada yang kurang. Jadi kamu langsung tahu, bukan tiga minggu kemudian. Siapa pun yang
#     menerima Shape tahu: area() pasti ada.
# ---------------------------------------------------------------------------
class Shape(ABC):
    @abstractmethod
    def area(self):
        """Return the area."""


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


class Broken(Shape):
    pass


print(Square(3).area(), isinstance(Square(3), Shape))   # 9 True
try:
    Broken()
except TypeError as error:
    print("TypeError")                                  # TypeError


# ---------------------------------------------------------------------------
# 7. Objects inside objects
# EN: Inheritance means "is a": a Square is a Shape. Often "has a" is better: a Drawing has shapes. The
#     drawing doesn't need to know what kind of shapes they are. It only calls area(), and a new shape works
#     without changing the drawing. A method that returns self can be chained: Drawing().add(a).add(b)
# ID: Inheritance berarti "adalah": Square adalah Shape. Sering kali "punya" lebih baik: Drawing punya
#     beberapa shape. Drawing tidak perlu tahu jenis shape-nya. Ia hanya memanggil area(), dan shape baru
#     langsung bisa dipakai tanpa mengubah Drawing. Method yang mengembalikan self bisa dirangkai:
#     Drawing().add(a).add(b)
# ---------------------------------------------------------------------------
class Drawing:
    def __init__(self):
        self.shapes = []

    def add(self, shape):
        self.shapes.append(shape)
        return self

    def total(self):
        return sum(shape.area() for shape in self.shapes)


print(Drawing().add(Square(2)).add(Square(3)).total())  # 13


# ---------------------------------------------------------------------------
# 8. Functions that change functions
# EN: A decorator takes a function and returns a new one that does a little more. @loud above a function
#     means: greet = loud(greet). *args, **kwargs pass on any arguments. @wraps keeps the name and docstring.
#     A function is an object too, so it can have attributes: wrapper.last = ...
# ID: Decorator menerima sebuah fungsi dan mengembalikan fungsi baru yang mengerjakan sedikit lebih banyak.
#     @loud di atas sebuah fungsi berarti: greet = loud(greet). *args, **kwargs meneruskan argumen apa pun.
#     @wraps mempertahankan nama dan docstring. Fungsi juga sebuah objek, jadi ia bisa punya atribut:
#     wrapper.last = ...
# ---------------------------------------------------------------------------
def loud(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.last = func(*args, **kwargs).upper()
        return wrapper.last

    wrapper.last = None
    return wrapper


@loud
def greet(name, mark="!"):
    return f"hello {name}{mark}"


print(greet.last, greet("Ani", mark="?"), greet.last, greet.__name__)  # None HELLO ANI? HELLO ANI? greet


# ---------------------------------------------------------------------------
# 9. Decorators with settings
# EN: @repeat(3) is one floor higher: repeat(3) is called first and returns the real decorator. So there are
#     three functions inside each other: the setting, the function, the arguments. In a loop with try,
#     `return` ends everything at the first success.
# ID: @repeat(3) satu lantai lebih tinggi: repeat(3) dipanggil dulu dan mengembalikan decorator yang
#     sebenarnya. Jadi ada tiga fungsi bersarang: pengaturannya, fungsinya, argumennya. Di dalam loop dengan
#     try, `return` mengakhiri semuanya saat pertama berhasil.
# ---------------------------------------------------------------------------
def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for number in range(times)]
        return wrapper
    return decorator


@repeat(3)
def dice():
    return 4


print(dice())                                           # [4, 4, 4]


# ---------------------------------------------------------------------------
# 10. with: clean up, always
# EN: with open(...) closes the file, also after a crash. Your own class can do that: __enter__ runs at the
#     start, and what it returns comes after `as`. __exit__ ALWAYS runs at the end and hears about the
#     exception. If it returns True, the exception is swallowed. You almost never want that.
# ID: with open(...) menutup file-nya, juga setelah crash. Class-mu sendiri bisa melakukannya: __enter__
#     berjalan di awal, dan yang dikembalikannya menjadi nama setelah `as`. __exit__ SELALU berjalan di akhir
#     dan diberi tahu soal exception-nya. Kalau ia mengembalikan True, exception-nya ditelan. Itu hampir tidak
#     pernah kamu inginkan.
# ---------------------------------------------------------------------------
class Door:
    def __init__(self, diary):
        self.diary = diary

    def __enter__(self):
        self.diary.append("open")
        return self

    def __exit__(self, kind, error, trace):
        self.diary.append(f"closed ({kind.__name__})" if kind else "closed")
        return False


diary = []
with Door(diary):
    diary.append("inside")
print(diary)                                            # ['open', 'inside', 'closed']
try:
    with Door(diary):
        diary.append(1 / 0)
except ZeroDivisionError:
    print(diary[-2:], "and the exception came through")  # ['open', 'closed (ZeroDivisionError)'] and the exception came through


# ---------------------------------------------------------------------------
# 11. Where you will meet this
# EN: scikit-learn: every model has fit and predict, and a Pipeline has models. PyTorch: a Dataset has __len__
#     and __getitem__, and a DataLoader gives batches one at a time. Flask and FastAPI: @app.get("/") is a
#     decorator with a setting. unittest and pytest use with and decorators everywhere. In Java: abstract
#     classes, equals() instead of __eq__, toString().
# ID: scikit-learn: setiap model punya fit dan predict, dan Pipeline berisi model. PyTorch: Dataset punya
#     __len__ dan __getitem__, dan DataLoader memberi batch satu per satu. Flask dan FastAPI: @app.get("/")
#     adalah decorator dengan pengaturan. unittest dan pytest memakai with dan decorator di mana-mana. Di
#     Java: class abstrak, equals() sebagai ganti __eq__, toString().
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - self.radius = value INSIDE the setter of radius: it calls itself without end. Use self._radius.
#     - A generator can be used only once. The second loop over it is empty.
#     - Forgetting `return` in the wrapper: the decorated function suddenly gives None.
#     - Forgetting `return self` in fit: model.fit(X, y).predict(X) crashes.
#     - Inheritance for everything. Ask first: "is a" or "has a"?
#     - Using all this for a program of 30 lines. A simple function is still the best tool.
# ID: - self.radius = value DI DALAM setter radius: ia memanggil dirinya sendiri tanpa akhir. Pakai self._radius.
#     - Generator hanya bisa dipakai sekali. Loop kedua atasnya kosong.
#     - Lupa `return` di wrapper: fungsi yang didekorasi tiba-tiba memberi None.
#     - Lupa `return self` di fit: model.fit(X, y).predict(X) menjadi crash.
#     - Inheritance untuk segalanya. Tanyakan dulu: "adalah" atau "punya"?
#     - Memakai semua ini untuk program 30 baris. Fungsi sederhana tetap alat terbaik.
# ---------------------------------------------------------------------------
