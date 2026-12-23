"""
campus_tools - a small helper module for Topic 12
campus_tools - modul pembantu kecil untuk Topik 12
===================================================
EN: A MODULE is simply a .py file whose functions and variables other
    files can import. This one is FINISHED: you only use it, you don't
    need to change it. intermediate_basics.py and
    intermediate_exercises_unsolved.py import it like this:
        from campus_tools import score_to_grade
    Python finds it because it is in the SAME folder as those files.
ID: MODUL hanyalah file .py yang fungsi dan variabelnya bisa di-import
    oleh file lain. Modul ini sudah SELESAI: kamu cukup memakainya, tidak
    perlu mengubahnya. intermediate_basics.py dan
    intermediate_exercises_unsolved.py meng-import-nya seperti ini:
        from campus_tools import score_to_grade
    Python bisa menemukannya karena ada di folder yang SAMA dengan file-file itu.

Run this file:  python campus_tools.py   (shows a short demo / menampilkan demo singkat)
"""

CAMPUS = "UNAIR"
PASSING_SCORE = 65              # C or better / C atau lebih baik
GRADE_POINTS: dict[str, float] = {
    "A": 4.0, "AB": 3.5, "B": 3.0, "BC": 2.5, "C": 2.0, "D": 1.0, "E": 0.0,
}


def score_to_grade(score: float) -> str:
    """
    EN: Convert a score (0-100, decimals allowed) to a UNAIR letter grade.
    ID: Mengubah nilai (0-100, boleh desimal) menjadi huruf mutu UNAIR.
        score_to_grade(88)   -> "A"
        score_to_grade(84.5) -> "AB"
        score_to_grade(62)   -> "D"
    """
    if score >= 85:
        return "A"
    elif score >= 80:
        return "AB"
    elif score >= 75:
        return "B"
    elif score >= 70:
        return "BC"
    elif score >= 65:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "E"


def grade_points(grade: str) -> float:
    """
    EN: The grade points (bobot) of a letter grade.
    ID: Bobot nilai dari sebuah huruf mutu.
        grade_points("AB") -> 3.5
    """
    return GRADE_POINTS[grade]


def is_passing(score: float) -> bool:
    """
    EN: True if the score is C or better (>= 65).
    ID: True jika nilainya C atau lebih baik (>= 65).
        is_passing(65) -> True
        is_passing(64) -> False
    """
    return score >= PASSING_SCORE


def average(scores: list[float]) -> float:
    """
    EN: The average of a list of scores, or 0.0 for an empty list.
    ID: Rata-rata dari list nilai, atau 0.0 untuk list kosong.
        average([88, 72, 95]) -> 85.0
        average([])           -> 0.0
    """
    if len(scores) == 0:
        return 0.0
    return sum(scores) / len(scores)


# ---------------------------------------------------------------------------
# DEMO
# EN: This block only runs when you start THIS file directly
#     (python campus_tools.py). Then Python sets __name__ to "__main__".
#     When another file imports campus_tools, __name__ is "campus_tools",
#     so the demo is skipped and the import stays quiet.
# ID: Blok ini hanya jalan kalau file INI yang dijalankan langsung
#     (python campus_tools.py). Saat itu Python mengisi __name__ dengan
#     "__main__". Kalau file lain meng-import campus_tools, __name__ berisi
#     "campus_tools", jadi demo ini dilewati dan import-nya tetap senyap.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(f"campus_tools demo ({CAMPUS})")
    print(f"__name__ is {__name__}")
    for demo_score in [92, 81, 77, 70, 66, 55, 30]:
        letter = score_to_grade(demo_score)
        print(f"{demo_score:>3} -> {letter:<2} {grade_points(letter)}  passing: {is_passing(demo_score)}")
    print(f"average([88, 72, 95]) = {average([88, 72, 95])}")
