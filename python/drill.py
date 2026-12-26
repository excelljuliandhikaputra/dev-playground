"""
Five-Minute Drill / Latihan Lima Menit
======================================
EN: One small function to write per day. The tasks get slowly harder and lead to the project in Topic 11.
ID: Satu fungsi kecil untuk ditulis setiap hari. Soalnya makin lama makin sulit dan menuju proyek di Topik 11.

    python drill.py          a new task, or check your answer / soal baru, atau periksa jawabanmu
                             (in VS Code, the Run button in drill_today.py does the same / tombol Run di drill_today.py juga)
    python drill.py hint     a hint / petunjuk
    python drill.py skip     another task, this one comes back at the end / soal lain, yang ini kembali di akhir

EN: You write in drill_today.py. Right answers are collected in drill_answers.py. The tasks are in drill_tasks.txt.
ID: Kamu menulis di drill_today.py. Jawaban yang benar dikumpulkan di drill_answers.py. Soalnya ada di drill_tasks.txt.
"""

import ast
import contextlib
import io
import os
import re
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASKS = HERE / "drill_tasks.txt"
TODAY = HERE / "drill_today.py"
ANSWERS = HERE / "drill_answers.py"
SECONDS = 5
FOOTER = "\n\nif __name__ == \"__main__\":      # the Run button checks your answer / tombol Run memeriksa jawabanmu\n    import drill\n    drill.main()\n"


def load_tasks():
    """Return a list of dictionaries, one for each task."""
    tasks = []
    for line in TASKS.read_text(encoding="utf-8").splitlines():
        start = re.fullmatch(r"# (\d\d) \| (\w+)", line)
        if start:
            tasks.append({"topic": start[1], "name": start[2], "files": {}, "code": [], "cases": []})
        elif not tasks or not line.strip():
            continue
        elif line.startswith(("EN: ", "ID: ", "HINT: ")):
            key, text = line.split(": ", 1)
            tasks[-1][key] = text
        elif line.startswith("FILE "):
            name, text = line[5:].split(": ", 1)
            tasks[-1]["files"][name] = text.replace("\\n", "\n")
        elif line.startswith(">>> "):
            tasks[-1]["cases"].append(tuple(line[4:].rsplit(" => ", 1)))
        else:
            tasks[-1]["code"].append(line)
    return tasks


def marked(word):
    """Return the names of the tasks that are marked with this word in drill_answers.py."""
    text = ANSWERS.read_text(encoding="utf-8") if ANSWERS.exists() else ""
    return re.findall(rf"^# {word}: (\w+)", text, re.M)


def next_task(tasks):
    done, skipped = marked("selesai"), marked("dilewati")
    left = [task for task in tasks if task["name"] not in done]
    left.sort(key=lambda task: skipped.count(task["name"]))
    return left[0] if left else None


def file_text(task, tasks):
    example, result = task["cases"][0]
    return "\n".join(['"""', f"Soal {tasks.index(task) + 1} dari {len(tasks)}: {task['name']} (Topik {task['topic']})", "", f"EN: {task['EN']}", f"ID: {task['ID']}",
                      f"Contoh: {example}  ->  {result}", "", "Ganti `pass`, simpan dengan Ctrl + S, lalu klik tombol Run (atau: python drill.py)", '"""', "", "", *task["code"], ""]) + FOOTER


def current_task(tasks):
    """Return the task in drill_today.py, or None if there is none or if it is finished."""
    if not TODAY.exists():
        return None
    found = re.search(r"^Soal \d+ dari \d+: (\w+)", TODAY.read_text(encoding="utf-8"), re.M)
    task = next((task for task in tasks if found and task["name"] == found[1]), None)
    if task is None:
        raise SystemExit("drill_today.py tidak berisi soal yang kukenal. Pindahkan atau hapus file itu, lalu coba lagi.")
    return None if task["name"] in marked("selesai") else task


def written_code():
    """Return only the code between the text at the top and the last lines."""
    return TODAY.read_text(encoding="utf-8").split('"""', 2)[-1].split("\nif __name__ ==")[0].strip()


def add_answer(text):
    if not ANSWERS.exists():
        ANSWERS.write_text('"""Jawabanku dari drill.py. Baris "# selesai:" dan "# dilewati:" dipakai program itu."""\n', encoding="utf-8")
    with ANSWERS.open("a", encoding="utf-8") as file:
        file.write(text)


def same(got, expected):
    if isinstance(got, bool) != isinstance(expected, bool):
        return False
    if isinstance(got, float) and isinstance(expected, (int, float)):
        return abs(got - expected) < 1e-9
    return got == expected


def judge(task, source):
    """Run all examples in the current folder. Return "" if everything is right, otherwise the message."""
    for example, result in task["cases"]:
        for name, text in task["files"].items():
            Path(name).write_text(text, encoding="utf-8")
        expected = eval(result)
        space = {"__name__": "drill_today"}
        *before, last = ast.parse(example).body
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(source, "drill_today.py", "exec"), space)
                exec(compile(ast.Module(before, []), "example", "exec"), space)
                got = eval(compile(ast.Expression(last.value), "example", "eval"), space)
        except (Exception, SystemExit) as error:
            if isinstance(expected, type) and type(error) is expected:
                continue
            lines = [frame.lineno for frame in traceback.extract_tb(error.__traceback__) if frame.filename == "drill_today.py"]
            line = error.lineno if isinstance(error, SyntaxError) else lines[-1] if lines else None
            return f"Ada error{f' di baris {line}' if line else ''}: {type(error).__name__}: {error}\n  saat menjalankan: {example}"
        if isinstance(expected, type):
            return f"Belum tepat.\n  {example}\n  seharusnya: error {result}\n  hasilmu:    {got!r}"
        if not same(got, expected):
            return f"Belum tepat.\n  {example}\n  seharusnya: {expected!r}\n  hasilmu:    {got!r}" + ("   (lupa `return`?)" if got is None else "")
    return ""


def check(task):
    """Run judge() in another process, so that an endless loop can be stopped."""
    with tempfile.TemporaryDirectory() as folder:
        try:
            done = subprocess.run([sys.executable, str(HERE / "drill.py"), "--judge", task["name"]], cwd=folder, stdin=subprocess.DEVNULL, capture_output=True,
                                  text=True, encoding="utf-8", timeout=SECONDS, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        except subprocess.TimeoutExpired:
            return "Programnya tidak selesai. Apakah ada loop yang tidak pernah berhenti?"
    return (done.stdout + done.stderr).strip()


def main():
    sys.stdout.reconfigure(errors="replace")
    tasks = load_tasks()
    word = sys.argv[1] if len(sys.argv) > 1 else ""
    if word == "--judge":
        task = next(task for task in tasks if task["name"] == sys.argv[2])
        print(judge(task, TODAY.read_text(encoding="utf-8")))
        return
    if word not in ("", "hint", "skip"):
        raise SystemExit("Pakai: python drill.py, python drill.py hint, atau python drill.py skip")
    task = current_task(tasks)
    if task and word == "hint":
        print("Petunjuk:", task["HINT"])
        return
    if task and word == "skip":
        add_answer(f"\n# dilewati: {task['name']}\n")
        task = None
    if task is None:
        task = next_task(tasks)
        if task is None:
            print(f"Semua {len(tasks)} soal sudah selesai. Hebat!")
            return
        TODAY.write_text(file_text(task, tasks), encoding="utf-8")
        print(TODAY.read_text(encoding="utf-8").split('"""')[1].strip())
        print(f"\nBuka file ini di VS Code: {TODAY}\nButuh petunjuk? python drill.py hint")
        return
    code = written_code()
    if code == "\n".join(task["code"]).strip():
        print(f"{TODAY.name} belum diisi (atau belum disimpan: Ctrl + S). Soalnya: {task['name']}\n\nID: {task['ID']}\nContoh: {'  ->  '.join(task['cases'][0])}\n\nButuh petunjuk? python drill.py hint")
        return
    problem = check(task)
    if problem:
        print(problem)
        return
    add_answer(f"\n\n# selesai: {task['name']}\n{code}\n")
    print(f"Benar! {len(set(marked('selesai')))} dari {len(tasks)} soal selesai.\nCukup untuk hari ini, atau jalankan lagi untuk soal berikutnya.")


if __name__ == "__main__":
    main()
