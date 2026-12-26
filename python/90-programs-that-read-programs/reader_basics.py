"""
Topic 90 - Programs That Read Programs
Topik 90 - Program yang Membaca Program
========================================
EN: Topics covered in this lesson file. Read it before reader_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum reader_exercises_unsolved.py.

    1. Code is only text                  | Kode hanyalah teks
    2. The tree behind the text           | Tree di balik teksnya
    3. Visiting everything                | Mengunjungi semuanya
    4. Names and dots                     | Nama dan titik
    5. Lines                              | Baris
    6. Imports                            | Import
    7. Decisions                          | Keputusan
    8. Traps                              | Jebakan
    9. Who needs whom?                    | Siapa butuh siapa?
   10. Tokens: changing without breaking  | Token: mengubah tanpa merusak
   11. Comparing trees                    | Membandingkan tree
   12. Common mistakes                    | Kesalahan umum

Run this file:  python reader_basics.py
EN: You need Topics 01 to 12. It helps if you know recursion and trees (Topics 24 and 38). Nothing has to be
    installed.
ID: Kamu butuh Topik 01 sampai 12. Akan membantu kalau kamu mengenal rekursi dan tree (Topik 24 dan 38). Tidak
    ada yang perlu diinstal.
"""

import ast
import io
import tokenize


# ---------------------------------------------------------------------------
# 1. Code is only text
# EN: VS Code underlines a wrong name before you run anything. How does it know? It reads your program as a
#     text and thinks about it, without running it. That is called static analysis, and a program that does it
#     is called a linter. In this topic you build one. Reading is safe: a program that deletes files deletes
#     nothing while you only read it.
# ID: VS Code menggarisbawahi nama yang salah sebelum kamu menjalankan apa pun. Dari mana ia tahu? Ia membaca
#     programmu sebagai teks dan memikirkannya, tanpa menjalankannya. Itu disebut static analysis, dan program
#     yang melakukannya disebut linter. Di topik ini kamu membuatnya. Membaca itu aman: program yang menghapus
#     file tidak menghapus apa pun selama kamu hanya membacanya.
# ---------------------------------------------------------------------------
code = """def tax(price, rate=11):
    # rounds down
    if price > 0 and rate > 0:
        return price * rate // 100
    return 0
"""
print(len(code.splitlines()), "rate" in code)           # 5 True


# ---------------------------------------------------------------------------
# 2. The tree behind the text
# EN: Searching for text isn't enough: "print(" can also stand in a comment. ast.parse cuts the text into
#     pieces and builds a tree, the same one that Python itself uses. Every piece is a node with a kind and
#     fields. Comments, spaces, and empty lines are gone. ast.dump shows a tree as text, and .body is the list
#     of statements.
# ID: Mencari teks saja tidak cukup: "print(" juga bisa ada di dalam komentar. ast.parse memotong teksnya
#     menjadi potongan dan membangun sebuah tree, yang juga dipakai Python sendiri. Setiap potongan adalah
#     node dengan jenis dan field. Komentar, spasi, dan baris kosong hilang. ast.dump menampilkan tree sebagai
#     teks, dan .body adalah list berisi pernyataannya.
# ---------------------------------------------------------------------------
tree = ast.parse(code)
print(type(tree.body[0]).__name__, tree.body[0].name, len(tree.body[0].body))  # FunctionDef tax 2
print(ast.dump(ast.parse("x + 1").body[0].value))       # BinOp(left=Name(id='x', ctx=Load()), op=Add(), right=Constant(value=1))


# ---------------------------------------------------------------------------
# 3. Visiting everything
# EN: ast.walk gives you every node of the tree, however deep. isinstance asks for the kind, and a tuple means
#     "one of these". The most important kinds: FunctionDef, ClassDef, For, While, If, Return, Assign, Call,
#     Name, Constant. There is no kind for elif: it is an If that stands alone in the else part of another If.
# ID: ast.walk memberimu setiap node dari tree itu, sedalam apa pun. isinstance menanyakan jenisnya, dan tuple
#     berarti "salah satu dari ini". Jenis yang paling penting: FunctionDef, ClassDef, For, While, If, Return,
#     Assign, Call, Name, Constant. Tidak ada jenis untuk elif: ia adalah If yang berdiri sendiri di bagian
#     else dari If lain.
# ---------------------------------------------------------------------------
small = ast.parse("if a:\n    pass\nelif b:\n    pass\nelse:\n    x = 5")
print([type(node).__name__ for node in ast.walk(small)][:6])  # ['Module', 'If', 'Name', 'Pass', 'If', 'Load']
print(sum(isinstance(node, (ast.If, ast.While)) for node in ast.walk(small)))  # 2


# ---------------------------------------------------------------------------
# 4. Names and dots
# EN: A Name has the field id. For something.word, the node is an Attribute with the field attr, and what
#     stands before the dot is in value. A Call has the field func: that is what is being called, and it can
#     be a Name, an Attribute, or something else.
# ID: Sebuah Name punya field id. Untuk sesuatu.kata, node-nya adalah Attribute dengan field attr, dan yang
#     ada sebelum titik ada di value. Sebuah Call punya field func: itulah yang dipanggil, dan bisa berupa
#     Name, Attribute, atau yang lain.
# ---------------------------------------------------------------------------
for line in ("print(1)", "names.sort()", "table[0](1)"):
    func = ast.parse(line).body[0].value.func
    print(type(func).__name__, getattr(func, "id", "-"), getattr(func, "attr", "-"))
    # Name print -
    # Attribute - sort
    # Subscript - -


# ---------------------------------------------------------------------------
# 5. Lines
# EN: Statements and expressions know their place: lineno is the first line and end_lineno the last one, both
#     counted from 1. Be careful: ast.walk goes level by level, not line by line. If the order matters, sort.
# ID: Pernyataan dan ekspresi tahu tempatnya: lineno adalah baris pertama dan end_lineno yang terakhir,
#     keduanya dihitung dari 1. Hati-hati: ast.walk berjalan tingkat demi tingkat, bukan baris demi baris.
#     Kalau urutannya penting, urutkan.
# ---------------------------------------------------------------------------
nested = ast.parse("class A:\n    def one(self):\n        return 1\n\ndef two():\n    return 2")
functions = [node for node in ast.walk(nested) if isinstance(node, ast.FunctionDef)]
print([(node.name, node.lineno, node.end_lineno) for node in functions])  # [('two', 5, 6), ('one', 2, 3)]


# ---------------------------------------------------------------------------
# 6. Imports
# EN: There are two kinds: Import and ImportFrom. Both have a list called names, with a name and an asname for
#     each (asname is None without "as"). After "import os.path", the program knows the name os, not os.path.
# ID: Ada dua jenis: Import dan ImportFrom. Keduanya punya list bernama names, masing-masing dengan name dan
#     asname (asname berisi None kalau tanpa "as"). Setelah "import os.path", program mengenal nama os, bukan
#     os.path.
# ---------------------------------------------------------------------------
for line in ("import os.path, json as j", "from math import sqrt"):
    node = ast.parse(line).body[0]
    print(type(node).__name__, [(alias.name, alias.asname) for alias in node.names])
    # Import [('os.path', None), ('json', 'j')]
    # ImportFrom [('sqrt', None)]


# ---------------------------------------------------------------------------
# 7. Decisions
# EN: Every decision adds ways through your code, and every way needs a test. IfExp is "a if b else c".
#     ExceptHandler is one except. [x for x in y if x] contains a comprehension with a list called ifs. "a and
#     b and c" is ONE BoolOp with three values, so it has two "and".
# ID: Setiap keputusan menambah jalan yang bisa dilewati di kodemu, dan setiap jalan butuh test. IfExp adalah
#     "a if b else c". ExceptHandler adalah satu except. [x for x in y if x] berisi sebuah comprehension
#     dengan list bernama ifs. "a and b and c" adalah SATU BoolOp dengan tiga values, jadi ada dua "and".
# ---------------------------------------------------------------------------
line = ast.parse("[n for n in rows if n > 1 and n < 9 and n != 5]")
print([(type(n).__name__, len(n.values)) for n in ast.walk(line) if isinstance(n, ast.BoolOp)])  # [('BoolOp', 3)]
print([len(n.ifs) for n in ast.walk(line) if isinstance(n, ast.comprehension)])  # [1]


# ---------------------------------------------------------------------------
# 8. Traps
# EN: The parameters of a function are in an "arguments" node: defaults has the default values, and
#     kw_defaults those of the parameters after a "*" (None where there is no default). A comparison has left,
#     then a list ops (Eq is ==, NotEq is !=, Is, Lt, ...) and a list comparators, because "1 < x < 9" is one
#     comparison. An except without a name has type None. And None as a value in the code is a Constant whose
#     value is None.
# ID: Parameter sebuah function ada di node "arguments": defaults berisi nilai default-nya, dan kw_defaults
#     milik parameter setelah "*" (None kalau tidak ada default). Perbandingan punya left, lalu list ops (Eq
#     adalah ==, NotEq adalah !=, Is, Lt, ...) dan list comparators, karena "1 < x < 9" adalah satu
#     perbandingan. except tanpa nama punya type None. Dan None sebagai nilai di dalam kode adalah Constant
#     yang value-nya None.
# ---------------------------------------------------------------------------
arguments = ast.parse("def f(a, b=[], *, c, d=5): pass").body[0].args
print([type(d).__name__ for d in arguments.defaults], [type(d).__name__ for d in arguments.kw_defaults])  # ['List'] ['NoneType', 'Constant']
compare = ast.parse("1 < x == None").body[0].value
print([type(op).__name__ for op in compare.ops], isinstance(compare.ops[1], (ast.Eq, ast.NotEq)), compare.comparators[1].value)  # ['Lt', 'Eq'] True None


# ---------------------------------------------------------------------------
# 9. Who needs whom?
# EN: Draw an arrow from every function to the functions it mentions, and you have a graph. Begin at the code
#     outside of the functions and follow the arrows: what you never reach is dead code, and you can delete
#     it. It's the same search as in a maze: a list of places to visit, and a set of visited places so that
#     you never walk in a circle.
# ID: Gambar panah dari setiap function ke function yang ia sebut, dan kamu punya sebuah graph. Mulai dari
#     kode di luar function dan ikuti panahnya: yang tidak pernah kamu capai adalah kode mati, dan boleh kamu
#     hapus. Pencariannya sama seperti di labirin: sebuah list tempat yang akan dikunjungi, dan sebuah set
#     tempat yang sudah dikunjungi supaya kamu tidak pernah berputar-putar.
# ---------------------------------------------------------------------------
arrows = {"start": ["a"], "a": ["b"], "b": ["a"], "c": ["a"]}
seen, waiting = set(), ["start"]
while waiting:
    place = waiting.pop()
    if place not in seen:
        seen.add(place)
        waiting.extend(arrows[place])
print(sorted(seen))                                     # ['a', 'b', 'start']


# ---------------------------------------------------------------------------
# 10. Tokens: changing without breaking
# EN: The tree forgets comments and spaces, so you can't use it to write the program back. Tokens forget
#     nothing: tokenize cuts the text into words and signs, with their places. start is (line from 1, column
#     from 0). It wants a readline function, and io.StringIO makes one from a text. When you replace
#     something, go from the end to the beginning: otherwise every change moves the places behind it.
#     splitlines(keepends=True) keeps the line breaks, so that you can join the lines again.
# ID: Tree melupakan komentar dan spasi, jadi kamu tidak bisa memakainya untuk menulis kembali programnya.
#     Token tidak melupakan apa pun: tokenize memotong teks menjadi kata dan tanda, beserta tempatnya. start
#     berisi (baris dari 1, kolom dari 0). Ia meminta function readline, dan io.StringIO membuatnya dari
#     sebuah teks. Saat mengganti sesuatu, kerjakan dari akhir ke awal: kalau tidak, setiap perubahan
#     menggeser tempat di belakangnya. splitlines(keepends=True) mempertahankan baris barunya, jadi kamu bisa
#     menggabungkan barisnya lagi.
# ---------------------------------------------------------------------------
text = "tea = 5  # tea\nprint(tea)"
for token in tokenize.generate_tokens(io.StringIO(text).readline):
    if token.type == tokenize.NAME:
        print(token.string, token.start, end="  ")
print()
print("a\nb".splitlines(keepends=True))                 # ['a\n', 'b']


# ---------------------------------------------------------------------------
# 11. Comparing trees
# EN: Two texts with the same ast.dump are the same program. So to find copies, first give all own variables
#     neutral names, then compare. How do you know which names are its own? A Name has ctx: Store if it gets a
#     value, Load if it is only read. Parameters are nodes of the kind arg, with the field arg, and "except
#     ValueError as e" has its e in the field name. A keyword in a call, like key=len, also has a field arg,
#     but that name belongs to the other function. getattr(node, "id", None) reads a field that may be
#     missing, and setattr writes it.
# ID: Dua teks dengan ast.dump yang sama adalah program yang sama. Jadi untuk menemukan salinan, beri dulu
#     semua variabel miliknya nama netral, lalu bandingkan. Dari mana kamu tahu nama mana yang miliknya?
#     Sebuah Name punya ctx: Store kalau ia diberi nilai, Load kalau hanya dibaca. Parameter adalah node
#     berjenis arg, dengan field arg, dan "except ValueError as e" menyimpan e di field name. Sebuah keyword
#     dalam pemanggilan, seperti key=len, juga punya field arg, tapi nama itu milik function yang lain.
#     getattr(node, "id", None) membaca field yang mungkin tidak ada, dan setattr menulisnya.
# ---------------------------------------------------------------------------
one, two = ast.parse("total = price + 1"), ast.parse("total=price+1   # tax")
print(ast.dump(one) == ast.dump(two), [(n.id, type(n.ctx).__name__) for n in ast.walk(one) if isinstance(n, ast.Name)])  # True [('total', 'Store'), ('price', 'Load')]
for node in ast.walk(two):
    if getattr(node, "id", None) == "price":
        setattr(node, "id", "cost")
print(ast.unparse(two))                                 # total = cost + 1


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Searching with "in" or replace: they also find comments, texts, and longer names.
#     - Expecting ast.walk to go from top to bottom.
#     - Forgetting that a function can be used without being called: key=score.
#     - Believing the tool blindly: a function that is only used from another file looks "never used".
#     - Reading a program with a mistake in it: ast.parse then raises SyntaxError, with lineno and msg.
# ID: - Mencari dengan "in" atau replace: keduanya juga menemukan komentar, teks, dan nama yang lebih panjang.
#     - Mengira ast.walk berjalan dari atas ke bawah.
#     - Lupa bahwa function bisa dipakai tanpa dipanggil: key=score.
#     - Percaya begitu saja pada alatnya: function yang hanya dipakai dari file lain terlihat "tidak pernah dipakai".
#     - Membaca program yang mengandung kesalahan: ast.parse lalu memunculkan SyntaxError, dengan lineno dan msg.
# ---------------------------------------------------------------------------
try:
    ast.parse("x = 1\nif x = 2:\n    pass")
except SyntaxError as error:
    print(error.lineno, error.msg[:14])                 # 2 invalid syntax
