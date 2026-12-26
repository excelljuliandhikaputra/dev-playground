"""
Start / Mulai Belajar
=====================
EN: Checks this computer, or prepares the answer file of a topic. It never overwrites your answers.
ID: Memeriksa komputer ini, atau menyiapkan file jawaban untuk sebuah topik. Jawabanmu tidak pernah tertimpa.

    python start.py         is this computer ready? / apakah komputer ini siap?
    python start.py 12      prepare Topic 12 / siapkan Topik 12
    python start.py c3      prepare Checkpoint 3 / siapkan Checkpoint 3
    python start.py js1     prepare JavaScript 01 / siapkan JavaScript 01
"""

import importlib.util
import re
import shutil
import subprocess
import sys

from progress import HERE, JAVASCRIPT, PROJECTS, git_lines

PACKAGES = {"numpy": "numpy", "pandas": "pandas", "matplotlib": "matplotlib", "sklearn": "scikit-learn"}      # import name: pip name


def find_exercises(text):
    """Return the unsolved files for "12", "c3" or "js1"."""
    match = re.fullmatch(r"(js|c|)(\d{1,2})", text.lower())
    if match is None:
        return []
    kind, number = match[1], int(match[2])
    if kind == "c":
        return list(HERE.glob(f"checkpoints/checkpoint_{number}_unsolved.py"))
    return list((JAVASCRIPT if kind else HERE).glob(f"{number:02}-*/*_unsolved.*"))


def content(file):
    return file.read_bytes().replace(b"\r\n", b"\n")


def is_untouched(answer, exercise):
    """Is the answer file only a copy of an older version of the exercises, without any work in it?"""
    for commit in git_lines("log", "--format=%h", "--", str(exercise)):
        old = subprocess.run(["git", "show", f"{commit}:./{exercise.name}"], cwd=exercise.parent, capture_output=True)
        if old.returncode == 0 and old.stdout.replace(b"\r\n", b"\n") == content(answer):
            return True
    return False


def prepare(exercise):
    """Create the answer file, if there isn't one with work in it."""
    answer = exercise.with_name(exercise.name.replace("_unsolved", "_solved"))
    if not answer.exists():
        shutil.copyfile(exercise, answer)
        print(f"Dibuat: {answer.name}")
    elif content(answer) == content(exercise):
        print(f"{answer.name} sudah ada dan masih kosong. Tinggal diisi.")
    elif is_untouched(answer, exercise):
        shutil.copyfile(exercise, answer)
        print(f"{answer.name} masih kosong, jadi diganti dengan versi soal yang terbaru.")
    else:
        print(f"{answer.name} sudah berisi pekerjaanmu. Tidak ada yang diubah.")

    folder = answer.parent
    for lesson in sorted(folder.glob("*_basics.*")):
        print(f"Baca dulu:   {lesson.name}")
    print(f"Folder:      {folder}")
    if answer.suffix == ".py":
        option = " --check" if folder.name[:2].isdigit() and int(folder.name[:2]) in PROJECTS else ""
        print(f'Cek jawaban: python "{answer}"{option}')
    else:
        print("Cek jawaban: lihat README.md di folder itu")


def check_computer():
    """Print what is ready and what is missing. Installs nothing."""
    ready = True
    version = ".".join(map(str, sys.version_info[:3]))
    if sys.version_info >= (3, 11):
        print(f"[OK]     Python {version}")
    else:
        ready = False
        print(f"[KURANG] Python {version} terlalu lama. Instal Python 3.12 dari python.org")
    missing = [pip for name, pip in PACKAGES.items() if importlib.util.find_spec(name) is None]
    if missing:
        ready = False
        print(f"[KURANG] Library belum ada: {', '.join(missing)}. Dibutuhkan mulai Topik 14.")
        print(f'         Instal untuk Python ini: & "{sys.executable}" -m pip install {" ".join(missing)}')
    else:
        print("[OK]     numpy, pandas, matplotlib, scikit-learn")

    if not git_lines("rev-parse", "HEAD"):
        print("[KURANG] git tidak ditemukan, atau folder ini bukan hasil git clone")
        return False
    try:
        online = subprocess.run(["git", "fetch", "--quiet"], cwd=HERE, stdin=subprocess.DEVNULL, capture_output=True, timeout=30).returncode == 0
    except subprocess.TimeoutExpired:
        online = False
    behind, ahead = len(git_lines("rev-list", "HEAD..@{upstream}")), len(git_lines("rev-list", "@{upstream}..HEAD"))
    if not online:
        print("[?]      GitHub tidak bisa dihubungi. Aku tidak tahu apakah ada yang baru.")
    if behind:
        ready = False
        print(f"[KURANG] Ada {behind} commit baru di GitHub. Jalankan: git pull")
    elif online:
        print("[OK]     sudah sama dengan GitHub")
    if ahead:
        print(f"[INGAT]  {ahead} commit belum di-push")
    changed = [line[3:] for line in git_lines("status", "--porcelain", "--untracked-files=all") if "_solved." in line]
    if changed:
        print(f"[INGAT]  Jawaban yang baru ada di komputer ini: {', '.join(changed)}")
    return ready


def main():
    if len(sys.argv) == 1:
        ready = check_computer()
        print("\nSiap. Lihat soal berikutnya dengan: python progress.py --short" if ready else "\nBereskan dulu yang [KURANG], lalu jalankan lagi.")
        return
    exercises = find_exercises(sys.argv[1])
    if not exercises:
        print(f"Tidak ada soal untuk {sys.argv[1]!r}. Contoh yang benar: 12, c3, js1.")
        if sys.argv[1] == "37":
            print("Topik 37 tidak punya file jawaban. Jalankan git_practice.py di foldernya.")
        sys.exit(1)
    for exercise in exercises:
        prepare(exercise)


if __name__ == "__main__":
    main()
