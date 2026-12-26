# Topic 74 — Sensors and Small Devices / Topik 74 — Sensor dan Perangkat Kecil

EN: What happens between a sensor and your phone: broken values, batteries, messages, and holding a temperature. You don't need any device.
ID: Apa yang terjadi di antara sensor dan ponselmu: nilai yang rusak, baterai, pesan, dan menjaga suhu. Kamu tidak butuh perangkat apa pun.

## Files / File

| File | Description (EN) | Deskripsi (ID) |
|------|-------------------|----------------|
| `sensor_basics.py` | Lesson code: ADC, debouncing, duty cycle, hysteresis, median filter, MQTT topics, Kalman filter, PID controller, peak detection, planning wake-up times | Kode pembelajaran: ADC, debouncing, duty cycle, hysteresis, median filter, topic MQTT, Kalman filter, PID controller, deteksi puncak, merencanakan waktu bangun |
| `sensor_exercises_unsolved.py` | 10 exercises, **unsolved**, with a built-in checker | 10 soal latihan, **belum dikerjakan**, dilengkapi checker otomatis |
| `sensor_exercises_solved.py` | My own solutions | Jawaban buatan saya sendiri |
| `HINTS.md` | Graded hints per exercise, to open only when stuck | Petunjuk bertingkat per soal, dibuka hanya kalau buntu |

## Before You Start / Sebelum Mulai

EN: You need Topic 10 (classes) and Topic 12 (intermediate Python). Nothing has to be installed or bought.
ID: Kamu butuh Topik 10 (class) dan Topik 12 (Python menengah). Tidak ada yang perlu diinstal atau dibeli.

## How to Run / Cara Menjalankan

```bash
python sensor_basics.py
python sensor_exercises_unsolved.py
```

EN: The checker calls your functions with several inputs and prints `[TODO]`, `[FAIL]`, `[PASS]` or `[RULE]` for each exercise. `[RULE]` means the answer is right, but you skipped a required tool or used a forbidden one. The exercises don't depend on each other.
ID: Checker memanggil fungsimu dengan beberapa input lalu mencetak `[TODO]`, `[FAIL]`, `[PASS]` atau `[RULE]` untuk setiap soal. `[RULE]` artinya jawabannya benar, tapi kamu melewatkan alat yang diwajibkan atau memakai yang dilarang. Soal-soalnya tidak saling bergantung.

## Heat a Cold Room / Panaskan Kamar Dingin

```bash
python sensor_exercises_solved.py --room
```

EN: Your thermostat (Exercise 4) and your PID controller (Exercise 8) heat the same room for four hours. Compare how often the heater clicks and how far the temperature is away from the target.
ID: Termostatmu (Soal 4) dan PID controller-mu (Soal 8) memanaskan kamar yang sama selama empat jam. Bandingkan seberapa sering pemanasnya klik dan seberapa jauh suhunya dari target.

## Exercises / Daftar Soal

| # | Task (EN) | Tugas (ID) | Concept / Konsep |
|---|-----------|------------|------------------|
| 1 | The sensor says 2048. Is that warm? | Sensornya berkata 2048. Apakah itu hangat? | ADC, broken cable |
| 2 | Pressed once, counted seven times | Ditekan sekali, dihitung tujuh kali | debouncing |
| 3 | Will the battery last until the harvest? | Apakah baterainya bertahan sampai panen? | duty cycle |
| 4 | The heater goes click, click, click | Pemanasnya klik, klik, klik | hysteresis |
| 5 | 21, 22, 850, 22 degrees | 21, 22, 850, 22 derajat | median filter |
| 6 | Who wants to know this? | Siapa yang ingin tahu ini? | MQTT topics |
| 7 | Do I believe the sensor or myself? | Aku percaya sensornya atau diriku sendiri? | Kalman filter |
| 8 | Not too much, not too little | Tidak terlalu banyak, tidak terlalu sedikit | PID controller |
| 9 | 10,000 steps a day (challenge) | 10.000 langkah sehari (tantangan) | peak detection |
| 10 | Wake up as rarely as possible (challenge) | Bangun sesedikit mungkin (tantangan) | greedy algorithm |

## Key Takeaways / Poin Penting

- Every sensor is wrong sometimes. Plan for it.
  Setiap sensor kadang salah. Siapkan rencananya.
- The median ignores spikes, the average doesn't.
  Median mengabaikan lonjakan, rata-rata tidak.
- Two limits are calmer than one.
  Dua batas lebih tenang daripada satu.
- Sleeping saves more battery than fast code.
  Tidur menghemat lebih banyak baterai daripada kode yang cepat.
- If the output is at its limit, stop adding up the error.
  Kalau tenaganya sudah di batas, berhenti menjumlahkan error.
