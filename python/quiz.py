"""
Five-Minute Quiz / Kuis Lima Menit
==================================
EN: Shows a few short programs. You predict what they print. Right answers come back later and later (after 1, 3, 7,
    14, and 30 days), wrong answers come back the next time.
ID: Menampilkan beberapa program pendek. Kamu menebak apa yang tercetak. Soal yang benar muncul lagi makin lama (setelah
    1, 3, 7, 14, dan 30 hari), soal yang salah muncul lagi di kuis berikutnya.

    python quiz.py          5 questions / 5 soal
    python quiz.py 10       10 questions / 10 soal

EN: Only topics that you have started (a *_solved.py file exists). The questions are in quiz_questions.txt.
ID: Hanya topik yang sudah kamu mulai (ada file *_solved.py). Soalnya ada di quiz_questions.txt.
"""

import contextlib
import io
import json
import random
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = HERE / "quiz_questions.txt"
MEMORY = HERE / "quiz_progress.json"
WAIT = (0, 1, 3, 7, 14, 30)      # days until a question comes back / hari sampai soalnya muncul lagi


def load_questions():
    """Return a list of (topic, explanation, code)."""
    questions = []
    for line in QUESTIONS.read_text(encoding="utf-8").splitlines():
        if line.startswith("# ") and line[2:4].isdigit() and "|" in line:
            topic, explanation = line[2:].split("|", 1)
            questions.append([int(topic), explanation.strip(), []])
        elif questions:
            questions[-1][2].append(line)
    return [(topic, explanation, "\n".join(code).strip()) for topic, explanation, code in questions]


def run(code):
    """Run the code and return what it prints, or the name of the error."""
    output = io.StringIO()
    try:
        with contextlib.redirect_stdout(output):
            exec(code, {"__name__": "quiz"})
    except Exception as error:
        return type(error).__name__
    return output.getvalue().strip()


def same(answer, output):
    """Extra spaces and the kind of quotes don't matter. / Spasi berlebih dan jenis tanda kutip tidak berpengaruh."""
    def clean(text):
        text = " ".join(text.replace(",", ", ").split()).replace('"', "'").lower()
        for bracket in "[(":
            text = text.replace(bracket + " ", bracket)
        for bracket in "])":
            text = text.replace(" " + bracket, bracket)
        return text
    return clean(answer) == clean(output)


def started(topic):
    return topic <= 10 or any(HERE.glob(f"{topic:02}-*/*_solved.py"))


def main():
    amount = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 5
    memory = json.loads(MEMORY.read_text(encoding="utf-8")) if MEMORY.exists() else {}
    today = date.today()
    due = [question for question in load_questions() if started(question[0])
           and memory.get(question[2], {"next": ""})["next"] <= today.isoformat()]
    if not due:
        print("Tidak ada soal untuk hari ini.")
        return
    random.shuffle(due)
    due.sort(key=lambda question: question[2] not in memory)      # first the ones you have seen before
    right = asked = 0
    for topic, explanation, code in due[:amount]:
        print(f"\n--- Topik {topic:02} " + "-" * 50 + f"\n{code}\n")
        try:
            answer = input("Apa yang tercetak? (nama error kalau error, q = berhenti) ")
        except EOFError:
            break
        if answer.strip().lower() == "q":
            break
        output, asked = run(code), asked + 1
        box = memory.get(code, {"box": 0})["box"]
        if same(answer, output):
            right, box = right + 1, min(box + 1, len(WAIT) - 1)
            print("Benar!")
        else:
            box = 0
            print(f"Belum tepat. Yang tercetak: {output}")
        print(explanation)
        memory[code] = {"box": box, "next": (today + timedelta(days=WAIT[box])).isoformat()}
        MEMORY.write_text(json.dumps(memory, indent=1), encoding="utf-8")
    print(f"\nSkor: {right} dari {asked}")


if __name__ == "__main__":
    main()
