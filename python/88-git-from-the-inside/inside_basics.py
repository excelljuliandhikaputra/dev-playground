"""
Topic 88 - Git from the Inside
Topik 88 - Git dari Dalam
========================================
EN: Topics covered in this lesson file. Read it before inside_exercises_unsolved.py.
ID: Topik yang dibahas di file ini. Baca sebelum inside_exercises_unsolved.py.

    1. Git is a dictionary                | Git adalah sebuah dictionary
    2. The name of a content              | Nama sebuah isi
    3. A folder is also a content         | Folder juga sebuah isi
    4. A commit and its parents           | Commit dan parent-nya
    5. A branch is only a name            | Branch hanyalah sebuah nama
    6. Three lists                        | Tiga daftar
    7. Ahead, behind, rejected            | Ahead, behind, rejected
    8. The last common commit             | Commit bersama yang terakhir
    9. The three-way merge                | Three-way merge
   10. A conflict inside a file           | Konflik di dalam sebuah file
   11. .gitignore                         | .gitignore
   12. Common mistakes                    | Kesalahan umum

Run this file:  python inside_basics.py
EN: You need Topics 01 to 12, and Topic 37 (Git & Terminal), so that you know the commands from the outside.
    Nothing has to be installed.
ID: Kamu butuh Topik 01 sampai 12, dan Topik 37 (Git & Terminal), supaya kamu mengenal perintahnya dari luar.
    Tidak ada yang perlu diinstal.
"""

import difflib
import hashlib
import subprocess
import sys
from fnmatch import fnmatchcase


# ---------------------------------------------------------------------------
# 1. Git is a dictionary
# EN: Everything that git saves is in the folder .git/objects: the contents of files, folders, and commits.
#     Each has a name, and with the name you get the content back, as in a dictionary. That is all. Nothing in
#     it is ever changed, only new things are added. That is why something that you have committed is so hard
#     to lose: `git reflog` finds it again for weeks.
# ID: Semua yang disimpan git ada di folder .git/objects: isi file, folder, dan commit. Masing-masing punya
#     nama, dan dengan nama itu kamu mendapatkan isinya kembali, seperti di dictionary. Hanya itu. Tidak ada
#     isinya yang pernah diubah, hanya ditambah yang baru. Karena itu, sesuatu yang sudah kamu commit sangat
#     sulit hilang: `git reflog` masih bisa menemukannya selama berminggu-minggu.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 2. The name of a content
# EN: The name is calculated from the content itself: a hash. Two equal files have the same name and are saved
#     only once, no matter what they are called. One changed letter gives a completely different name. A text
#     must first become bytes (encode); b"\0" is one byte with the number 0.
# ID: Namanya dihitung dari isinya sendiri: sebuah hash. Dua file yang sama punya nama yang sama dan hanya
#     disimpan sekali, apa pun nama filenya. Satu huruf yang berubah memberi nama yang sama sekali berbeda.
#     Teks harus dijadikan bytes dulu (encode); b"\0" adalah satu byte dengan angka 0.
# ---------------------------------------------------------------------------
print(hashlib.sha1(b"kopi").hexdigest()[:12], hashlib.sha1(b"Kopi").hexdigest()[:12])  # 11472c3166e6 05a534cedfc9
print(b"size " + str(len(b"kopi")).encode() + b"\0" + b"kopi", len("é"), len("é".encode()))  # b'size 4\x00kopi' 1 2


# ---------------------------------------------------------------------------
# 3. A folder is also a content
# EN: A folder is saved as a list: name of each file, and the name of its content. This list has a hash as
#     well. So if a single letter in a single file changes, the name of its folder changes too, and the one
#     above it, up to the top. Two equal folder names mean: everything inside is the same. partition cuts a
#     path at the first /.
# ID: Sebuah folder disimpan sebagai daftar: nama setiap file, dan nama isinya. Daftar ini juga punya hash.
#     Jadi kalau satu huruf di satu file berubah, nama foldernya ikut berubah, juga folder di atasnya, sampai
#     paling atas. Dua nama folder yang sama berarti: semua di dalamnya sama. partition memotong path di /
#     yang pertama.
# ---------------------------------------------------------------------------
print("app/data/x.csv".partition("/"), "x.csv".partition("/"), bytes.fromhex("ff10"))  # ('app', '/', 'data/x.csv') ('x.csv', '', '') b'\xff\x10'
print(sorted([b"app.py", b"app"]), sorted([b"app.py", b"app/"]))  # a folder counts as "app/" / folder dihitung sebagai "app/"  # [b'app', b'app.py'] [b'app.py', b'app/']


# ---------------------------------------------------------------------------
# 4. A commit and its parents
# EN: A commit contains the name of the top folder, the author, the time, the message, and the names of its
#     parents (the commits before it). So a commit is a photo of the whole project, not a list of changes. If
#     you follow the parents, you get the history. A merge has two parents, so remember what you have already
#     seen, otherwise you count things twice.
# ID: Sebuah commit berisi nama folder paling atas, penulis, waktu, pesan, dan nama parent-nya (commit
#     sebelumnya). Jadi commit adalah foto seluruh proyek, bukan daftar perubahan. Kalau kamu mengikuti
#     parent-nya, kamu mendapat riwayatnya. Merge punya dua parent, jadi ingat apa yang sudah kamu lihat,
#     kalau tidak kamu menghitung dua kali.
# ---------------------------------------------------------------------------
commits = {"first": (1, []), "mine": (2, ["first"]), "theirs": (3, ["first"]), "merge": (4, ["mine", "theirs"])}
time, parents = commits["merge"]
print(parents, [commits[parent][1] for parent in parents])  # ['mine', 'theirs'] [['first'], ['first']]
print(sorted(commits, key=lambda name: commits[name][0], reverse=True))  # ['merge', 'theirs', 'mine', 'first']


# ---------------------------------------------------------------------------
# 5. A branch is only a name
# EN: A branch is a tiny file with the name of one commit in it. `git commit` writes the new commit and puts
#     its name into this file. That's why a new branch costs nothing, and why a commit without any branch
#     looks lost, although it is still there. `git push` asks GitHub to change its file.
# ID: Branch adalah file kecil yang berisi nama satu commit. `git commit` menulis commit baru dan memasukkan
#     namanya ke file ini. Karena itu branch baru tidak memakan apa-apa, dan commit tanpa branch terlihat
#     hilang, padahal masih ada. `git push` meminta GitHub mengubah filenya.
# ---------------------------------------------------------------------------
branches = {"main": "mine"}
branches["try"] = branches["main"]      # git branch try
branches["main"] = "merge"              # git commit / git merge
print(branches)                                         # {'main': 'merge', 'try': 'mine'}


# ---------------------------------------------------------------------------
# 6. Three lists
# EN: The last commit (HEAD), the index (what you have added with git add), and your folder. `git status` only
#     compares them: HEAD with the index is green ("to be committed"), the index with the folder is red ("not
#     staged"). If you add a file and then change it again, it is both. With | you get all keys of two
#     dictionaries, with - those that are only in the first.
# ID: Commit terakhir (HEAD), index (yang sudah kamu tambahkan dengan git add), dan foldermu. `git status`
#     hanya membandingkannya: HEAD dengan index berwarna hijau ("to be committed"), index dengan folder
#     berwarna merah ("not staged"). Kalau kamu menambahkan file lalu mengubahnya lagi, ia ada di keduanya.
#     Dengan | kamu mendapat semua key dari dua dictionary, dengan - yang hanya ada di yang pertama.
# ---------------------------------------------------------------------------
head, index = {"a.py": 1, "b.py": 1}, {"b.py": 2, "c.py": 1}
print(sorted(head.keys() | index.keys()), sorted(index.keys() - head.keys()), head.get("c.py"))  # ['a.py', 'b.py', 'c.py'] ['c.py'] None


# ---------------------------------------------------------------------------
# 7. Ahead, behind, rejected
# EN: "Ahead 2" means: two commits are in your history, but not in GitHub's. "Behind 1" is the other
#     direction. If you are only ahead, GitHub can simply move its branch forward (fast-forward). If you are
#     also behind, moving would throw away what is there: rejected. The way out is `git pull`: get their
#     commits, merge, and then push. `git push --force` really throws them away.
# ID: "Ahead 2" berarti: dua commit ada di riwayatmu, tapi tidak di riwayat GitHub. "Behind 1" adalah arah
#     sebaliknya. Kalau kamu hanya ahead, GitHub bisa langsung memajukan branch-nya (fast-forward). Kalau kamu
#     juga behind, memindahkannya akan membuang apa yang ada di sana: rejected. Jalan keluarnya `git pull`:
#     ambil commit mereka, merge, lalu push. `git push --force` benar-benar membuangnya.
# ---------------------------------------------------------------------------
laptop, github = {"first", "a", "b"}, {"first", "c"}
print(len(laptop - github), len(github - laptop), laptop & github)  # 2 1 {'first'}


# ---------------------------------------------------------------------------
# 8. The last common commit
# EN: Two branches were once the same. The place where they separated is the merge base. Many commits are
#     common, all the way back to the first one, but only the last one is interesting: the one that no other
#     common commit has behind it. If both branches have already merged each other, there can even be two.
# ID: Dua branch pernah sama. Tempat keduanya berpisah disebut merge base. Banyak commit yang bersama, sampai
#     ke yang pertama, tapi hanya yang terakhir yang menarik: yang tidak ada di riwayat commit bersama
#     lainnya. Kalau kedua branch sudah pernah saling merge, bahkan bisa ada dua.
# ---------------------------------------------------------------------------
common = {"first", "second"}
behind = {"first": set(), "second": {"first"}}      # the history of each, without itself / riwayat masing-masing, tanpa dirinya
print(common - behind["first"] - behind["second"])      # {'second'}


# ---------------------------------------------------------------------------
# 9. The three-way merge
# EN: On your side a line is "x = 1", on the other side "x = 2". Who is right? You can't know, until you look
#     at the common commit. If it says "x = 1" there, then only the other side has changed something, and "x =
#     2" wins. That's why git needs three versions and not two. Only if both have changed it, a human must
#     decide.
# ID: Di sisimu sebuah baris berisi "x = 1", di sisi lain "x = 2". Siapa yang benar? Kamu tidak bisa tahu,
#     sampai kamu melihat commit bersamanya. Kalau di sana tertulis "x = 1", maka hanya sisi lain yang
#     mengubah sesuatu, dan "x = 2" menang. Karena itu git butuh tiga versi, bukan dua. Hanya kalau keduanya
#     mengubahnya, manusia harus memutuskan.
# ---------------------------------------------------------------------------
for old, left, right in [(1, 1, 2), (1, 3, 1), (1, 2, 2), (1, 2, 3)]:
    print(right if left == old else left if right in (old, left) else "CONFLICT", end="  ")
print()


# ---------------------------------------------------------------------------
# 10. A conflict inside a file
# EN: The same idea works line by line. First find the lines that are still there on both sides: they are like
#     pegs. Between two pegs there is a small piece with three versions, and you know how to merge three
#     versions. get_matching_blocks gives you tuples (place in the old one, place in the new one, how many
#     lines), and at the end one with the size 0.
# ID: Ide yang sama berlaku baris demi baris. Pertama cari baris yang masih ada di kedua sisi: mereka seperti
#     patok. Di antara dua patok ada potongan kecil dengan tiga versi, dan kamu sudah tahu cara menggabungkan
#     tiga versi. get_matching_blocks memberimu tuple (tempat di yang lama, tempat di yang baru, berapa
#     baris), dan di akhir satu dengan ukuran 0.
# ---------------------------------------------------------------------------
old, new = ["a", "b", "c", "d"], ["a", "X", "c", "d"]
print([tuple(block) for block in difflib.SequenceMatcher(None, old, new, autojunk=False).get_matching_blocks()])  # [(0, 0, 1), (2, 2, 2), (4, 4, 0)]


# ---------------------------------------------------------------------------
# 11. .gitignore
# EN: "*.log" is for every folder, "/x.log" only for the top one, "build/" only for folders. The last rule
#     that fits counts, and ! takes a rule back. But if a folder is ignored, git doesn't even look into it, so
#     you can't get back a single file from it. And .gitignore only helps for files that git doesn't know yet:
#     a file that is already committed stays. fnmatchcase compares a name with a pattern.
# ID: "*.log" berlaku untuk setiap folder, "/x.log" hanya untuk yang paling atas, "build/" hanya untuk folder.
#     Aturan terakhir yang cocok berlaku, dan ! membatalkan sebuah aturan. Tapi kalau sebuah folder diabaikan,
#     git bahkan tidak melihat ke dalamnya, jadi kamu tidak bisa mendapatkan kembali satu file dari dalamnya.
#     Dan .gitignore hanya membantu untuk file yang belum dikenal git: file yang sudah di-commit tetap ada.
#     fnmatchcase membandingkan nama dengan pola.
# ---------------------------------------------------------------------------
print(fnmatchcase("x.log", "*.log"), fnmatchcase("x.log", "?.py"), "!keep.log".removeprefix("!"), "/x.log".removeprefix("/").split("/"))  # True False keep.log ['x.log']


# ---------------------------------------------------------------------------
# 12. Common mistakes
# EN: - Thinking that deleting a file in a new commit removes it from the history. A password that was pushed
#     once is public: change it.
#     - Counting characters instead of bytes for the name of a content.
#     - Forgetting that a merge has two parents.
#     - Using --force because a push was rejected, without looking at what is there.
#     - Deleting only one of the three markers <<<<<<<, =======, >>>>>>> when solving a conflict.
# ID: - Mengira bahwa menghapus file di commit baru juga menghapusnya dari riwayat. Password yang pernah
#     di-push sudah publik: ganti.
#     - Menghitung karakter, bukan byte, untuk nama sebuah isi.
#     - Lupa bahwa merge punya dua parent.
#     - Memakai --force karena push ditolak, tanpa melihat apa yang ada di sana.
#     - Hanya menghapus satu dari tiga tanda <<<<<<<, =======, >>>>>>> saat menyelesaikan konflik.
# EN: The --look demo starts git with subprocess.run: cwd is the folder, capture_output keeps what it prints,
#     and returncode 0 means that it worked.
# ID: Demo --look menjalankan git dengan subprocess.run: cwd adalah foldernya, capture_output menyimpan hasil
#     cetaknya, dan returncode 0 berarti berhasil.
# ---------------------------------------------------------------------------
done = subprocess.run([sys.executable, "-c", "print('hello')"], capture_output=True, cwd=".")
print(done.returncode, done.stdout.split())             # 0 [b'hello']
