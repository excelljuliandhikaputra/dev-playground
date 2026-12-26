"""
Topic 37 - Git & Terminal Practice / Latihan Git & Terminal
===========================================================
EN: Ten missions in a practice folder next to dev-playground. "GitHub" is only a folder there, so nothing goes online
    and your real repositories can't break. This program never deletes anything: a new try gets a new folder.
ID: Sepuluh misi di folder latihan di sebelah dev-playground. "GitHub" di sana hanya sebuah folder, jadi tidak
    ada yang masuk internet dan repo aslimu tidak mungkin rusak. Program ini tidak pernah menghapus apa pun:
    percobaan baru mendapat folder baru.

    python git_practice.py            your progress / kemajuanmu
    python git_practice.py 1          start mission 1 / mulai misi 1
    python git_practice.py check      check the mission you started last / periksa misi yang terakhir kamu mulai

Stuck? Open HINTS.md. / Buntu? Buka HINTS.md.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = Path(os.environ.get("GIT_PRACTICE", HERE.parents[2] / "git-practice"))
MEMORY = BASE / "git_practice.json"
# EN: The program itself ignores your git settings. Your own commands do use them.
# ID: Program ini mengabaikan pengaturan git-mu. Perintahmu sendiri tetap memakainya.
CLEAN = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
CLEAN.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_EDITOR="true", GIT_TERMINAL_PROMPT="0")


def git(place, *arguments):
    """Run a git command in a folder. Return its output, or None if it failed."""
    done = subprocess.run(["git", *arguments], cwd=place, env=CLEAN, capture_output=True, encoding="utf-8", errors="replace")
    return done.stdout.strip() if done.returncode == 0 else None


def write(place, files):
    for name, text in files.items():
        path = place / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


def read(path):
    return path.read_text(encoding="utf-8").strip() if path.is_file() else None


def commit(place, message, files, push=True):
    write(place, files)
    git(place, "add", "--", *files)
    git(place, "commit", "-m", message)
    if push:
        git(place, "push", "origin", "main")


def clone(scene, name):
    git(scene, "clone", "github.git", name)
    for key, value in (("user.name", "Practice"), ("user.email", "practice@example.com"), ("core.autocrlf", "false"), ("commit.gpgsign", "false")):
        git(scene / name, "config", key, value)


def make_scene(scene, files, laptop=False):
    """github.git plays GitHub, pc and laptop are two computers."""
    git(scene, "init", "--bare", "--initial-branch=main", "github.git")
    clone(scene, "pc")
    git(scene / "pc", "switch", "-c", "main")
    write(scene / "pc", files)
    git(scene / "pc", "add", ".")
    git(scene / "pc", "commit", "-m", "First version")
    git(scene / "pc", "push", "-u", "origin", "main")
    if laptop:
        clone(scene, "laptop")


# ---------------------------------------------------------------------------
# Small questions for the checks / Pertanyaan kecil untuk pemeriksaan
# ---------------------------------------------------------------------------

def head(scene):
    return git(scene / "pc", "rev-parse", "HEAD")


def online(scene, name=None):
    """The newest commit on "GitHub", or the text of a file in it."""
    return git(scene / "github.git", "rev-parse", "main") if name is None else git(scene / "github.git", "show", f"main:{name}")


def messages(scene, place="github.git"):
    return (git(scene / place, "log", "--format=%s", "main") or "").splitlines()


def files_in(scene, revision="HEAD"):
    return (git(scene / "pc", "show", "--name-only", "--format=", revision) or "").splitlines()


def changes(scene):
    return (git(scene / "pc", "status", "--porcelain", "--untracked-files=all") or "").splitlines()


def busy(scene):
    """A rebase or merge that isn't finished. / Rebase atau merge yang belum selesai."""
    folder = scene / "pc" / ".git"
    if (folder / "rebase-merge").exists() or (folder / "rebase-apply").exists():
        return "The rebase isn't finished: git status tells you what to do. / Rebase belum selesai: git status memberi tahu langkahnya."
    if (folder / "MERGE_HEAD").exists():
        return "The merge isn't finished: git add, then git commit. / Merge belum selesai: git add, lalu git commit."
    return None


def in_sync(scene):
    if changes(scene):
        return f"There are still changes without a commit / Masih ada perubahan yang belum di-commit: {changes(scene)}"
    if head(scene) != online(scene):
        return "pc and GitHub are not the same yet. / pc dan GitHub belum sama."
    return None


# ---------------------------------------------------------------------------
# The missions: a function that builds the scene, and one that checks it
# ---------------------------------------------------------------------------

def scene_1(scene):
    write(scene / "pc", {"todo.txt": "buy rice\ncall mom\n", "fotto.txt": "a holiday photo\n"})


def check_1(scene):
    pc = scene / "pc"
    if not (pc / "notes").is_dir():
        return "There is no folder `notes` in `pc`. / Belum ada folder `notes` di dalam `pc`."
    if read(pc / "notes" / "monday.txt") != "buy rice\ncall mom":
        return "notes/monday.txt should be a copy of todo.txt. / notes/monday.txt harus berupa salinan todo.txt."
    if read(pc / "todo.txt") != "buy rice\ncall mom":
        return "todo.txt should still be there: copy it, don't move it. / todo.txt harus tetap ada: salin, jangan pindahkan."
    if (pc / "fotto.txt").exists() or read(pc / "foto.txt") != "a holiday photo":
        return "Rename fotto.txt to foto.txt. / Ganti nama fotto.txt menjadi foto.txt."
    return None


def scene_2(scene):
    make_scene(scene, {"about.txt": "Name: ???\nCity: Surabaya\n"})


def check_2(scene):
    text = read(scene / "pc" / "about.txt") or ""
    if "???" in text or not text.startswith("Name: "):
        return "Replace ??? in about.txt with a name, and save the file. / Ganti ??? di about.txt dengan sebuah nama, lalu simpan."
    if changes(scene):
        return "The change is not in a commit yet: git add, then git commit. / Perubahannya belum masuk commit: git add, lalu git commit."
    if len(messages(scene, "pc")) != 2:
        return "Make exactly one new commit. / Buat tepat satu commit baru."
    return None


def scene_3(scene):
    make_scene(scene, {"README.md": "# My exercises\n"})
    write(scene / "pc", {"exercise.py": "print('done')\n", ".vscode/settings.json": "{}\n", "try_out.py": "print('test')\n"})


def check_3(scene):
    if len(messages(scene, "pc")) < 2:
        return "There is no new commit yet. / Belum ada commit baru."
    found = [name for number in range(len(messages(scene, "pc")) - 1) for name in files_in(scene, f"HEAD~{number}")]
    if sorted(set(found)) != ["exercise.py"]:
        return f"Only exercise.py should be in the commit / Hanya exercise.py yang boleh masuk commit. Now / Sekarang: {found}"
    if read(scene / "pc" / ".vscode" / "settings.json") is None or read(scene / "pc" / "try_out.py") is None:
        return "Don't delete the other files, just leave them out. / Jangan hapus file lainnya, cukup jangan diikutkan."
    if len(changes(scene)) != 2:
        return "The other two files should be untracked (red in git status). / Dua file lainnya harus tetap untracked (merah di git status)."
    if head(scene) != online(scene):
        return "Commit is right. Now push it. / Commit-nya sudah benar. Sekarang push."
    return None


def scene_4(scene):
    make_scene(scene, {"report.py": "print('report')\n"})
    write(scene / "pc", {"report.py": "print('better report')\n", "passwords.txt": "bank: 1234\n"})
    git(scene / "pc", "add", ".")


def check_4(scene):
    if any("passwords.txt" in (git(scene / "pc", "show", "--name-only", "--format=", commit_id) or "") for commit_id in (git(scene / "pc", "log", "--format=%H") or "").split()):
        return "passwords.txt is in a commit now! Start this mission again. / passwords.txt sudah masuk commit! Ulangi misi ini."
    if read(scene / "pc" / "passwords.txt") is None:
        return "Don't delete passwords.txt, only take it out of the staging area. / Jangan hapus passwords.txt, cukup keluarkan dari staging area."
    if len(messages(scene, "pc")) != 2 or files_in(scene) != ["report.py"]:
        return "Make one commit with only report.py. / Buat satu commit yang hanya berisi report.py."
    if changes(scene) != ["?? passwords.txt"]:
        return f"git status should only show passwords.txt in red / git status harus hanya menampilkan passwords.txt berwarna merah: {changes(scene)}"
    return None


def scene_5(scene):
    make_scene(scene, {"bill.py": "price = 12000\nprint(price * 2)\n", "notes.txt": "first note\n"})
    write(scene / "pc", {"bill.py": "price = \nprnt(price * \n", "notes.txt": "first note\na useful new note\n"})


def check_5(scene):
    if read(scene / "pc" / "bill.py") != "price = 12000\nprint(price * 2)":
        return "bill.py isn't the version of the last commit yet. / bill.py belum kembali ke versi commit terakhir."
    if read(scene / "pc" / "notes.txt") != "first note\na useful new note":
        return "The new note is gone! Only bill.py should go back. Start again. / Catatan barunya hilang! Hanya bill.py yang boleh kembali. Ulangi."
    return None


def scene_6(scene):
    make_scene(scene, {"loops.py": "print('loops')\n"}, laptop=True)
    commit(scene / "laptop", "Laptop: add functions", {"functions.py": "print('functions')\n"})


def check_6(scene):
    if read(scene / "pc" / "functions.py") is None:
        return "functions.py from the laptop isn't on the pc yet. / functions.py dari laptop belum ada di pc."
    if "Laptop: add functions" not in messages(scene, "pc"):
        return "Get the file with git, don't copy it yourself. / Ambil file-nya dengan git, jangan disalin sendiri."
    return busy(scene) or in_sync(scene)


def scene_7(scene):
    make_scene(scene, {"loops.py": "print('loops')\n"}, laptop=True)
    commit(scene / "laptop", "Laptop: add functions", {"functions.py": "print('functions')\n"})
    commit(scene / "pc", "PC: add strings", {"strings.py": "print('strings')\n"}, push=False)


def check_7(scene):
    if busy(scene):
        return busy(scene)
    if "Laptop: add functions" not in messages(scene):
        return "The commit of the laptop is gone from GitHub! Never use --force here. Start again. / Commit dari laptop hilang dari GitHub! Jangan pernah pakai --force di sini. Ulangi."
    if "PC: add strings" not in messages(scene):
        return "Your commit isn't on GitHub yet. / Commit-mu belum ada di GitHub."
    return in_sync(scene)


def scene_8(scene):
    make_scene(scene, {"scores.txt": "ani: 80\nbudi: 70\n", "plan.txt": "Monday: loops\n"}, laptop=True)
    commit(scene / "laptop", "Laptop: new score", {"scores.txt": "ani: 95\nbudi: 70\n"})
    write(scene / "pc", {"scores.txt": "ani: 80\nbudi: 70\ncitra: 88\n", "plan.txt": "Monday: loops\nTuesday: functions\n"})


def check_8(scene):
    if busy(scene):
        return busy(scene)
    if "Laptop: new score" not in messages(scene, "pc"):
        return "The new score from the laptop isn't here yet. / Nilai baru dari laptop belum ada di sini."
    if read(scene / "pc" / "scores.txt") != "ani: 95\nbudi: 70\ncitra: 88":
        return "scores.txt needs ani: 95 (laptop) AND citra: 88 (pc). / scores.txt harus berisi ani: 95 (laptop) DAN citra: 88 (pc)."
    if read(scene / "pc" / "plan.txt") != "Monday: loops\nTuesday: functions":
        return "Your line about Tuesday is gone. Start again. / Barismu tentang Tuesday hilang. Ulangi."
    return in_sync(scene)


def scene_9(scene):
    make_scene(scene, {"project.txt": "title: Grade Manager\nstatus: started\nauthor: me\n"}, laptop=True)
    commit(scene / "laptop", "Laptop: update status", {"project.txt": "title: Grade Manager\nstatus: 15 of 21 checks\nauthor: me\n"})
    commit(scene / "pc", "PC: update status", {"project.txt": "title: Grade Manager\nstatus: 18 of 21 checks\nauthor: me\n"}, push=False)


def check_9(scene):
    text = read(scene / "pc" / "project.txt") or ""
    if any(mark in text for mark in ("<<<<<<<", "=======", ">>>>>>>")):
        return "The marker lines are still in project.txt. / Baris penandanya masih ada di project.txt."
    if busy(scene):
        return busy(scene)
    if text != "title: Grade Manager\nstatus: 18 of 21 checks\nauthor: me":
        return "project.txt should have three lines, with status: 18 of 21 checks. / project.txt harus berisi tiga baris, dengan status: 18 of 21 checks."
    if "Laptop: update status" not in messages(scene):
        return "The commit of the laptop is missing on GitHub. / Commit dari laptop tidak ada di GitHub."
    return in_sync(scene)


def scene_10(scene):
    make_scene(scene, {"app.py": "print('it works')\n"})
    commit(scene / "pc", "Add a new menu", {"menu.py": "print('menu')\n"})
    commit(scene / "pc", "Make it faster", {"app.py": "print('it works'\n"})


def check_10(scene):
    if "Make it faster" not in messages(scene):
        return "Don't remove a commit that is already on GitHub: add a new one that undoes it. / Jangan menghapus commit yang sudah ada di GitHub: tambahkan commit baru yang membatalkannya."
    if online(scene, "app.py") != "print('it works')":
        return "app.py on GitHub is still broken. / app.py di GitHub masih rusak."
    if online(scene, "menu.py") is None:
        return "menu.py was fine and must stay. / menu.py tidak bermasalah dan harus tetap ada."
    if not any(message.startswith("Revert") for message in messages(scene)):
        return "It works again, but use git for it, not your editor. / Sudah benar, tapi pakai git untuk ini, bukan editormu."
    return in_sync(scene)


MISSIONS = {
    1: ("Find your way in the terminal", "Mengenal terminal", scene_1, check_1,
        "In `pc`: make a folder `notes`, copy todo.txt into it as monday.txt, and rename fotto.txt to foto.txt. Only with commands.",
        "Di `pc`: buat folder `notes`, salin todo.txt ke dalamnya sebagai monday.txt, dan ganti nama fotto.txt menjadi foto.txt. Hanya dengan perintah."),
    2: ("Your first commit", "Commit pertamamu", scene_2, check_2,
        "In `pc`: write a name instead of ??? in about.txt (code about.txt), and save this change in one commit. No push needed.",
        "Di `pc`: tulis sebuah nama sebagai ganti ??? di about.txt (code about.txt), lalu simpan perubahan ini dalam satu commit. Tidak perlu push."),
    3: ("Only the right file", "Hanya file yang benar", scene_3, check_3,
        "In `pc` there are three new files. Commit and push only exercise.py.",
        "Di `pc` ada tiga file baru. Commit dan push hanya exercise.py."),
    4: ("Oops, git add .", "Aduh, git add .", scene_4, check_4,
        "In `pc` somebody ran `git add .`, and passwords.txt is staged too. Take it out, and commit only report.py. No push needed.",
        "Di `pc` seseorang menjalankan `git add .`, jadi passwords.txt ikut masuk staging. Keluarkan, lalu commit hanya report.py. Tidak perlu push."),
    5: ("I broke my file", "File-ku rusak", scene_5, check_5,
        "In `pc` bill.py is broken and has no commit yet. Bring back the last version. Your new line in notes.txt must stay.",
        "Di `pc` bill.py rusak dan belum di-commit. Kembalikan versi terakhirnya. Baris barumu di notes.txt harus tetap ada."),
    6: ("Work from the laptop", "Pekerjaan dari laptop", scene_6, check_6,
        "Yesterday you pushed from the laptop. Get that work on the `pc`.",
        "Kemarin kamu push dari laptop. Ambil pekerjaan itu di `pc`."),
    7: ("rejected", "rejected", scene_7, check_7,
        "In `pc` there is a commit that you want to push. Try git push, read the message, and solve it. Both commits must be on GitHub.",
        "Di `pc` ada commit yang mau kamu push. Coba git push, baca pesannya, lalu selesaikan. Kedua commit harus ada di GitHub."),
    8: ("would be overwritten", "would be overwritten", scene_8, check_8,
        "In `pc` you changed two files without a commit. The laptop has pushed a new score. Get it, keep your own changes, and push.",
        "Di `pc` kamu mengubah dua file tanpa commit. Laptop sudah push nilai baru. Ambil nilai itu, pertahankan perubahanmu, lalu push."),
    9: ("CONFLICT", "CONFLICT", scene_9, check_9,
        "pc and laptop changed the same line. Get the work of the laptop, keep the status of the pc (18 of 21 checks), and push.",
        "pc dan laptop mengubah baris yang sama. Ambil pekerjaan laptop, pertahankan status dari pc (18 of 21 checks), lalu push."),
    10: ("The broken version is online", "Versi yang rusak sudah online", scene_10, check_10,
         "The last commit (Make it faster) broke app.py, and it is already on GitHub. Undo that commit without removing history, and push.",
         "Commit terakhir (Make it faster) merusak app.py, dan sudah ada di GitHub. Batalkan commit itu tanpa menghapus riwayat, lalu push."),
}


def load():
    if BASE.exists() and not MEMORY.exists() and any(BASE.iterdir()):
        print(f"{BASE} already exists and isn't from this program. Rename it first.")
        print(f"{BASE} sudah ada dan bukan buatan program ini. Ganti dulu namanya.")
        raise SystemExit(1)
    return json.loads(MEMORY.read_text(encoding="utf-8")) if MEMORY.exists() else {"done": [], "mission": None, "folder": None}


def save(memory):
    BASE.mkdir(parents=True, exist_ok=True)
    MEMORY.write_text(json.dumps(memory, indent=1), encoding="utf-8")


def start(number, memory):
    title_en, title_id, build, check, story_en, story_id = MISSIONS[number]
    folder = next(name for name in (f"mission-{number:02}" + (f"-{n}" if n > 1 else "") for n in range(1, 1000)) if not (BASE / name).exists())
    save({**memory, "mission": number, "folder": folder})
    (BASE / folder).mkdir(parents=True)
    build(BASE / folder)
    print(f"\nMission {number}: {title_en} / Misi {number}: {title_id}\n\nEN: {story_en}\nID: {story_id}\n")
    print(f'    cd "{BASE / folder / "pc"}"\n')
    print(f'Ready? / Selesai?\n\n    python "{Path(__file__).resolve()}" check\n')


def check_last(memory):
    number = memory["mission"]
    if number is None:
        print("Start a mission first / Mulai dulu sebuah misi: python git_practice.py 1")
        return
    problem = MISSIONS[number][3](BASE / memory["folder"])
    if problem:
        print(f"[FAIL] Mission / Misi {number}: {problem}")
        print(f"       New try / Coba dari awal: python git_practice.py {number}")
        return
    save({**memory, "done": sorted({*memory["done"], number})})
    print(f"[PASS] Mission / Misi {number}: {MISSIONS[number][0]}")


def overview(memory):
    print("Topic 37 - Git & Terminal Practice\n")
    for number, (title_en, title_id, *rest) in MISSIONS.items():
        title = title_en if title_en == title_id else f"{title_en} / {title_id}"
        print(f"[{'PASS' if number in memory['done'] else 'TODO'}] {number:>2}. {title}")
    print(f"\n  Score: {len(memory['done'])} / {len(MISSIONS)}")


def main():
    if git(HERE, "--version") is None:
        print("git doesn't work in this terminal. / git tidak jalan di terminal ini.")
        return
    memory, word = load(), sys.argv[1] if len(sys.argv) > 1 else ""
    if word == "check":
        check_last(memory)
    elif word.isdigit() and int(word) in MISSIONS:
        start(int(word), memory)
    else:
        overview(memory)


if __name__ == "__main__":
    main()
