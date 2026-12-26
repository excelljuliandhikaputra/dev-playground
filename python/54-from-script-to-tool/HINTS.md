# Hints: Topic 54 / Petunjuk: Topik 54

EN: Hints in Indonesian. Click to open them one at a time, and only after 15 minutes of trying.
ID: Klik untuk membuka satu per satu, dan hanya setelah mencoba 15 menit. Di VS Code, buka file ini lalu tekan `Ctrl + Shift + V` supaya petunjuknya bisa diklik.

`___` di dalam kode adalah bagian yang harus kamu isi sendiri.

Soal 3 memakai Soal 2. Soal lain berdiri sendiri. Banyak soal di sini pendek: yang sulit adalah memikirkan apa yang bisa salah.

## 1. next_version

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 2. Ubah setiap versi menjadi tuple angka, lalu `max` menemukan yang terbaru. Periksa perubahan yang paling besar dulu: breaking, lalu feature, lalu fix.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
numbers = [tuple(int(part) for part in version.split(".")) for version in released]
first, middle, last = ___
if "breaking" in changes:
    return f"{first + 1}.0.0"
if ___:
    return f"{first}.{___}.0"
if changes:
    last += 1
return f"{first}.{middle}.{___}"
```

</details>

## 2. convert

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 4. Periksa `bool` dulu, karena `True` juga dianggap `int`. Untuk int, float, dan str, `type(example)` adalah fungsi yang kamu butuhkan, dan ia sudah menghasilkan ValueError sendiri.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if isinstance(example, ___):
    word = text.___
    if word in ("1", "true", "yes", "on"):
        return True
    if word in ("0", "false", "no", "off"):
        return ___
    raise ___(f"{text!r} is not yes or no")
if isinstance(example, list):
    return [part.strip() for part in text.split(",") if ___]
return type(example)(___)
```

</details>

## 3. load_settings

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 3. Mulai dari salinan defaults, timpa dengan isi file, lalu timpa lagi dengan environment. Yang terakhir menimpa adalah yang menang.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
result = dict(___)
for key, value in tomllib.loads(text).items():
    if key not in defaults:
        raise ValueError(f"unknown setting: {___}")
    if type(value) is not type(___):
        raise ValueError(f"wrong type for {key}")
    result[key] = ___
for key in defaults:
    name = "KANTIN_" + key.___
    if name in environment:
        result[key] = convert(environment[name], ___)
return result
```

</details>

## 4. make_logger

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 5. Tiga langkah: ambil logger dan atur level-nya ke DEBUG, bersihkan handler lama, lalu pasang dua handler baru dengan level dan format masing-masing.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
logger = logging.getLogger("kantin")
logger.setLevel(___)
for old in list(logger.handlers):
    logger.removeHandler(old)
    old.___

diary = logging.FileHandler(path, encoding="utf-8")
diary.setLevel(logging.DEBUG)
screen = logging.StreamHandler()
if loud:
    screen.setLevel(___)
else:
    screen.setLevel(___)
for handler in (diary, screen):
    handler.setFormatter(logging.Formatter("___"))
    logger.___
return logger
```

</details>

## 5. save_safely

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 6. Perhatikan indentasinya: `os.replace` harus di luar `with`, karena file-nya harus ditutup dulu. `finally` menghapus file sementara kalau masih ada.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
path = Path(path)
new = path.with_name(path.name + ".new")
try:
    with open(new, "w", encoding="utf-8") as file:
        json.dump(___, file)
    os.replace(new, ___)
finally:
    new.unlink(missing_ok=___)
```

</details>

## 6. upgrade

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 7. Data versi 1 butuh semua langkah, versi 2 melewati langkah pertama, dan seterusnya. Jadi mulai dari `steps[version - 1:]`.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
version = data.get("version", ___)
newest = ___
if version > newest:
    raise ValueError("please update the program")
result = copy.deepcopy(___)
for step in steps[___:]:
    result = ___
result["version"] = ___
return result
```

</details>

## 7. try_again

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 8. `return` di dalam `try` langsung keluar dari loop kalau berhasil. Di dalam `except`, tanyakan dulu apakah ini percobaan terakhir.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
for number in range(times):
    try:
        return ___
    except (ConnectionError, ___):
        if number == ___:
            raise
        sleep(___)
```

</details>

## 8. send_reminders

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 9. Lewati dulu tugas yang tidak perlu diingatkan dengan `continue`. `try` hanya membungkus pengiriman, dan tambah hitungannya setelah `send` berhasil.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
sent = 0
for task in tasks:
    left = task["due"] - ___
    if task["done"]:
        continue
    if left < timedelta(0) or left > ___:
        continue
    hours = left // timedelta(hours=1)
    try:
        send(task["name"], f"{task['title']}: {___} h left")
        ___
    except Exception as error:
        logger.___("no reminder for %s: %s", task["title"], error)
return sent
```

</details>

## 9. main

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 10. Hanya `parse_args` yang bisa menghasilkan SystemExit, jadi hanya itu yang perlu dibungkus `try`. Setelah itu satu `if` per perintah.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
parser = argparse.ArgumentParser(prog="kantin")
commands = parser.add_subparsers(dest="command", required=___)
add = commands.add_parser("add")
add.add_argument("name")
add.add_argument("price", type=___)
remove = commands.add_parser(___)
remove.add_argument("name")
commands.add_parser("list")
try:
    options = parser.parse_args(arguments)
except SystemExit as stop:
    return ___

if options.command == "add":
    if options.price <= 0:
        print("error: the price must be positive", file=___)
        return ___
    menu[options.name] = options.price
elif options.command == "remove":
    if options.name not in menu:
        print(f"error: {options.name} is not on the menu", file=sys.stderr)
        return 1
    ___
else:
    for name in sorted(menu):
        print(name, ___)
return ___
```

</details>

## 10. make_project

<details><summary>Petunjuk 1: cara berpikir</summary>

Materi bagian 11. Kumpulkan semua file di satu dict: path -> isi. Loop di akhir membuat foldernya dan menulis semuanya. Fungsi kecil `lines` menyambung baris-baris teks, jadi indentasi fungsimu tidak ikut masuk ke file.

</details>

<details><summary>Petunjuk 2: kerangka kode</summary>

```python
if folder.exists() and any(folder.iterdir()):
    raise ___(f"{folder} is not empty")
package = name.replace("-", ___)

def lines(*parts):
    return "\n".join(parts) + "\n"

files = {}
files["README.md"] = lines(f"# {name}")
files["pyproject.toml"] = lines(
    "[build-system]",
    'requires = ["setuptools>=77"]',
    'build-backend = "setuptools.build_meta"',
    "[project]",
    f'name = "{name}"',
    'version = "___"',
    'requires-python = ">=3.11"',
    "[project.scripts]",
    f'{name} = "{package}.___"',
)
files[f"src/{package}/__init__.py"] = ""
files[f"src/{package}/main.py"] = lines(
    "def main():",
    f'    print("Hello from {name}!")',
    "    return ___",
)
files[f"src/{package}/__main__.py"] = lines(
    "import sys",
    f"from {package}.main import main",
    "sys.exit(___)",
)
files["tests/test_main.py"] = lines(
    "import unittest",
    f"from {package}.main import main",
    "class TestMain(unittest.TestCase):",
    "    def test_exit_code(self):",
    "        self.assertEqual(___, 0)",
)
for file, text in files.items():
    path = folder / file
    path.parent.mkdir(parents=___, exist_ok=True)
    path.write_text(___, encoding="utf-8")
```

</details>
