# 📊 سیستم مدیریت و ارزیابی نمرات آموزشی
**Educational Grade Management System — v2.0**

A fully-featured, terminal-based grade management application for educational units, written in pure Python with zero external dependencies.

---

## ✨ Features

| Feature | Description |
|---|---|
| **Grade Evaluation** | Instant letter-grade + Persian feedback for any score |
| **Student Profiles** | Track full grade history per student |
| **Class Management** | Group students into named classes |
| **Statistics Engine** | Mean, median, std-dev, pass rate per class |
| **Grade Distribution** | Visual bar chart of A+/A/B/C/F spread |
| **Leaderboard** | Ranked table of top students with medal icons |
| **CSV Export** | One-click export of any class to `.csv` |
| **Persistent Storage** | All data saved automatically to `students_data.json` |
| **Colour UI** | ANSI-coloured terminal interface, degrades gracefully |
| **Quick Check** | Fast single-score lookup without saving |

---

## 🏆 Grading Scale

| Score | Letter | Persian Feedback | Status |
|-------|--------|-----------------|--------|
| 90 – 100 | A+ | شما بهترین هستید | ✅ Pass |
| 80 – 89  | A  | شما خوب هستید | ✅ Pass |
| 70 – 79  | B  | شما می‌توانید بهتر باشید | ✅ Pass |
| 60 – 69  | C  | شما تجدید شده‌اید | ✅ Pass |
| 0  – 59  | F  | شما مردود شده‌اید | ❌ Fail |
| > 100   | —  | نمره بیشتر از حد مجاز است | ⚠ Error |
| < 0     | —  | نمره کمتر از حد مجاز است | ⚠ Error |
| Non-numeric | — | عدد وارد شده اشتباه است | ⚠ Error |

---

## 🚀 Getting Started

### Requirements

- Python **3.10+** (uses structural pattern features)
- No external packages — standard library only

### Run

```bash
python grade_evaluation.py
```

---

## 🖥️ Menu Overview

```
══════════════════════════════════════════════════════════
  سیستم مدیریت و ارزیابی نمرات آموزشی  v2.0
══════════════════════════════════════════════════════════
  Educational Grade Management System

  [1]  ثبت نمره جدید          → Add a grade for a student
  [2]  پرونده دانش‌آموز       → View a student's full history
  [3]  گزارش و آمار کلاس     → Class statistics + export
  [4]  جدول رتبه‌بندی         → Leaderboard of all students
  [5]  بررسی سریع نمره        → Quick score check (no save)
  [6]  حذف دانش‌آموز          → Delete a student's records
  [0]  خروج                   → Exit
```

---

## 📁 Project Structure

```
Digital-4/
├── grade_evaluation.py   # Main application
├── students_data.json    # Auto-created on first run (persistent storage)
├── exports/              # Auto-created on first CSV export
│   └── ClassName_YYYYMMDD_HHMMSS.csv
└── README.md
```

---

## 📋 Example CSV Export

```csv
نام,نمره,حرف,وضعیت,تاریخ
علی رضایی,92.0,A+,قبول,2026-05-12 14:30
مریم احمدی,78.5,B,قبول,2026-05-12 14:32
رضا کریمی,55.0,F,مردود,2026-05-12 14:35
```

---

## 🔒 Data Storage

Student data is stored locally in `students_data.json` with this structure:

```json
{
  "students": {
    "علی رضایی": [
      { "name": "علی رضایی", "score": 92.0, "class": "ریاضی", "date": "2026-05-12 14:30" }
    ]
  },
  "classes": {
    "ریاضی": [ ... ]
  }
}
```

---

## 📜 License

MIT — free to use and modify for educational purposes.
