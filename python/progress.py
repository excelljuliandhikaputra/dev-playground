"""
Progress / Kemajuan Belajar
===========================
EN: Runs all your *_solved.py files (from Topic 06 on, and the checkpoints) and the JavaScript topics you have
    started, shows the scores, and tells you what to do next.
ID: Menjalankan semua file *_solved.py milikmu (mulai Topik 06, dan checkpoint) dan topik JavaScript yang
    sudah dimulai, menampilkan skornya, dan memberi tahu apa yang harus dikerjakan berikutnya.

    python progress.py            all topics / semua topik
    python progress.py --short    the short path of STUDY_PLAN.md / jalur singkat di STUDY_PLAN.md

EN: It never changes your answers. / ID: Program ini tidak pernah mengubah jawabanmu.
"""

import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECTS = (11, 18, 22, 28, 33, 40, 50)      # these need every check, and the option --check
SHORT_PATH = {11: None, 12: (1, 3, 5, 8), 13: (1, 5, 6, 7), 14: (4, 6, 7, 8), 15: (3, 5, 6, 8),
              20: (1, 2, 3, 5, 6), 21: (2, 3, 4, 6, 7), 22: None}      # None = all exercises / semua soal
EARLY = {"36": "11-z1", "37": "11-z2"}      # best right after Topic 11 / paling baik setelah Topik 11
JAVASCRIPT = HERE.parent / "javascript"
ON_A_PAGE = ("04", "05")      # their checkers run in the browser / checker-nya berjalan di browser
ENVIRONMENT = {**os.environ, "PYTHONIOENCODING": "utf-8", "MPLBACKEND": "Agg"}


def run_checker(file, topic):
    """Run one file. Return {exercise number: (status, name)}, or a text if it crashed."""
    program = sys.executable if file.suffix == ".py" else shutil.which("node")
    if program is None:
        return "Node.js belum terinstal di komputer ini"
    command = [program, file.name] + (["--check"] if topic in PROJECTS else [])
    try:
        done = subprocess.run(command, cwd=file.parent, env=ENVIRONMENT, stdin=subprocess.DEVNULL,
                              capture_output=True, encoding="utf-8", errors="replace", timeout=120)
    except subprocess.TimeoutExpired:
        return "lebih dari 2 menit: mungkin ada loop tanpa akhir"
    found = re.findall(r"^\[(TODO|FAIL|PASS|RULE)\]\s*(?:Exercise\s+)?(\d+)[.:]\s*(.*)$", done.stdout, flags=re.MULTILINE)
    if not found:
        lines = [line for line in (done.stderr or done.stdout).splitlines() if line.strip(" =")]
        errors = [line for line in lines if re.match(r"\w*Error\b", line)]      # Node.js prints its version after the error
        return (errors or lines or ["tidak ada output"])[-1]
    return {int(number): (status, name.strip()) for status, number, name in found}


def find_topics(short):
    """Return a list of (topic number or None, title, unsolved file)."""
    topics = []
    files = [*HERE.glob("[0-9][0-9]-*/*_unsolved.py"), *HERE.glob("37-*/git_practice.py")]
    for file in sorted(files, key=lambda file: EARLY.get(file.parent.name[:2], file.parent.name)):
        topic = int(file.parent.name[:2])
        if topic >= 6 and (not short or topic in SHORT_PATH):
            topics.append((topic, file.parent.name, file))
    if not short:
        topics += [(None, file.stem.replace("_unsolved", ""), file) for file in sorted(HERE.glob("checkpoints/*_unsolved.py"), key=lambda file: (len(file.name), file.name))]
    return topics


def show_javascript():
    """Show the JavaScript topics that have been started."""
    files = [file for file in sorted(JAVASCRIPT.glob("[0-9][0-9]-*/*_solved.*")) if file.suffix in (".js", ".ts")]
    if files:
        print("\nJavaScript")
    for file in files:
        title = file.parent.name
        if title[:2] in ON_A_PAGE:
            print(f"  {'browser':>7}  {title}: skornya ada di halamannya (node serve.js)")
            continue
        result = run_checker(file, None)
        if isinstance(result, str):
            print(f"  {'ERROR':>7}  {title}: {result}")
        else:
            right = sum(status == "PASS" for status, name in result.values())
            print(f"  {right:>2} / {len(result):<2}  {title:<32}{'selesai' if right == len(result) else ''}".rstrip())


def git_lines(*arguments):
    """Return the output lines of a git command, or [] if git doesn't work here."""
    try:
        done = subprocess.run(["git", *arguments], cwd=HERE, capture_output=True, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return []
    return done.stdout.splitlines() if done.returncode == 0 else []


def main():
    short = "--short" in sys.argv
    topics = find_topics(short)
    solved = [file.with_name(file.name.replace("_unsolved", "_solved")) for topic, title, file in topics]
    print("Menjalankan checker, tunggu sebentar...\n")
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(lambda pair: run_checker(pair[0], pair[1][0]) if pair[0].exists() else None, zip(solved, topics)))

    next_step = None
    for (topic, title, file), answer, result in zip(topics, solved, results):
        if result is None:
            print(f"  {'-':>7}  {title}")
            step = f"mulai {title}: python start.py {topic}"
            finished = False
        elif isinstance(result, str):
            print(f"  {'ERROR':>7}  {title}: {result}")
            step = f"perbaiki error di {title}/{answer.name}"
            finished = False
        else:
            wanted = (SHORT_PATH[topic] if short else None) or sorted(result)
            right = [number for number in wanted if result.get(number, ("TODO",))[0] == "PASS"]
            needed = len(wanted) if short or topic in PROJECTS else 0.8 * len(wanted)
            finished = len(right) >= needed
            mark = "selesai" if len(right) == len(wanted) else "boleh lanjut" if finished else ""
            print(f"  {len(right):>2} / {len(wanted):<2}  {title:<30}{mark}".rstrip())
            todo = [number for number in wanted if number not in right]
            step = f"{title}, soal {todo[0]}: {result.get(todo[0], ('', '?'))[1]}" if todo else ""
        if next_step is None and not finished and topic is not None:
            next_step = step

    if not short:
        show_javascript()
    print(f"\nBerikutnya: {next_step or 'skormu di semua topik ini sudah cukup. Coba lagi soal yang belum [PASS].'}")
    changed = [line[3:].strip('"') for line in git_lines("status", "--porcelain", "--untracked-files=all") if line.endswith(("_solved.py", "_solved.js", "_solved.ts"))]
    commits = git_lines("rev-list", "@{upstream}..HEAD")
    if changed or commits:
        print("Belum di-push: " + ", ".join(changed + ([f"{len(commits)} commit"] if commits else [])))


if __name__ == "__main__":
    main()
