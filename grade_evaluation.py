"""
Grade Evaluation System - Advanced Educational Management Tool
سیستم ارزیابی نمرات آموزشی
"""

import json
import csv
import os
import sys
from datetime import datetime
from statistics import mean, median, stdev
from collections import defaultdict

# ── ANSI colour helpers ────────────────────────────────────────────────────────
class C:
    RESET  = "\033[0m"
    BOLD   = "\033[1m"
    DIM    = "\033[2m"
    RED    = "\033[91m"
    GREEN  = "\033[92m"
    YELLOW = "\033[93m"
    BLUE   = "\033[94m"
    MAGENTA= "\033[95m"
    CYAN   = "\033[96m"
    WHITE  = "\033[97m"

    @staticmethod
    def disable():
        for attr in ("RESET","BOLD","DIM","RED","GREEN","YELLOW",
                     "BLUE","MAGENTA","CYAN","WHITE"):
            setattr(C, attr, "")

if not sys.stdout.isatty():
    C.disable()

# ── Constants ──────────────────────────────────────────────────────────────────
DATA_FILE   = "students_data.json"
EXPORT_DIR  = "exports"
MIN_PASS    = 60

GRADE_BANDS = [
    (90, 100, "A+", "بهترین هستید",            C.GREEN,   "★★★★★"),
    (80,  89, "A",  "خوب هستید",               C.CYAN,    "★★★★☆"),
    (70,  79, "B",  "می‌توانید بهتر باشید",    C.YELLOW,  "★★★☆☆"),
    (60,  69, "C",  "تجدید شده‌اید",           C.RED,     "★★☆☆☆"),
    ( 0,  59, "F",  "مردود شده‌اید",           C.RED,     "★☆☆☆☆"),
]

# ── Data layer ─────────────────────────────────────────────────────────────────
def load_data() -> dict:
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {"students": {}, "classes": {}}


def save_data(data: dict) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ── Grade logic ────────────────────────────────────────────────────────────────
def evaluate_grade(raw: str) -> tuple[float | None, str, str, str, str]:
    """Return (score, letter, message, colour, stars) or (None, '', error, C.RED, '')."""
    try:
        score = float(raw.strip())
    except ValueError:
        return None, "", "عدد وارد شده اشتباه است", C.RED, ""

    if score > 100:
        return None, "", "نمره وارد شده بیشتر از حد مجاز است", C.RED, ""
    if score < 0:
        return None, "", "نمره وارد شده کمتر از حد مجاز است", C.RED, ""

    for lo, hi, letter, msg, colour, stars in GRADE_BANDS:
        if lo <= score <= hi:
            return score, letter, msg, colour, stars

    return None, "", "عدد وارد شده اشتباه است", C.RED, ""


def passed(score: float) -> bool:
    return score >= MIN_PASS


# ── Pretty-print helpers ───────────────────────────────────────────────────────
WIDTH = 58

def banner(title: str) -> None:
    print(f"\n{C.BOLD}{C.BLUE}{'═' * WIDTH}{C.RESET}")
    print(f"{C.BOLD}{C.BLUE}  {title}{C.RESET}")
    print(f"{C.BOLD}{C.BLUE}{'═' * WIDTH}{C.RESET}")


def section(title: str) -> None:
    print(f"\n{C.BOLD}{C.CYAN}── {title} {'─' * (WIDTH - len(title) - 4)}{C.RESET}")


def row(label: str, value: str, colour: str = C.WHITE) -> None:
    dots = "." * (30 - len(label))
    print(f"  {C.DIM}{label}{dots}{C.RESET} {colour}{value}{C.RESET}")


def table_header(*cols: tuple[str, int]) -> None:
    line = "  "
    for label, width in cols:
        line += f"{C.BOLD}{C.CYAN}{label:<{width}}{C.RESET}"
    print(line)
    print(f"  {'─' * (WIDTH - 2)}")


def grade_card(name: str, score: float, letter: str,
               msg: str, colour: str, stars: str) -> None:
    status = f"{C.GREEN}قبول ✓" if passed(score) else f"{C.RED}مردود ✗"
    print(f"\n  {'─' * (WIDTH - 2)}")
    print(f"  {C.BOLD}{C.WHITE}دانش‌آموز : {C.YELLOW}{name}{C.RESET}")
    print(f"  {'─' * (WIDTH - 2)}")
    row("نمره",    f"{score:.1f} / 100")
    row("حرف",     letter)
    row("وضعیت",   status + C.RESET)
    row("ارزیابی", f"{colour}{msg}{C.RESET}")
    row("رتبه‌بندی", f"{colour}{stars}{C.RESET}")
    print(f"  {'─' * (WIDTH - 2)}")


# ── Statistics ─────────────────────────────────────────────────────────────────
def class_stats(scores: list[float]) -> dict:
    n = len(scores)
    passed_list = [s for s in scores if passed(s)]
    return {
        "count":      n,
        "average":    mean(scores) if n else 0,
        "median":     median(scores) if n else 0,
        "std_dev":    stdev(scores) if n > 1 else 0,
        "highest":    max(scores) if n else 0,
        "lowest":     min(scores) if n else 0,
        "pass_count": len(passed_list),
        "fail_count": n - len(passed_list),
        "pass_rate":  (len(passed_list) / n * 100) if n else 0,
    }


def letter_distribution(scores: list[float]) -> dict:
    dist = defaultdict(int)
    for s in scores:
        for lo, hi, letter, *_ in GRADE_BANDS:
            if lo <= s <= hi:
                dist[letter] += 1
                break
    return dict(dist)


# ── Export ─────────────────────────────────────────────────────────────────────
def export_class_csv(class_name: str, records: list[dict]) -> str:
    os.makedirs(EXPORT_DIR, exist_ok=True)
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(EXPORT_DIR, f"{class_name}_{ts}.csv")

    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["نام", "نمره", "حرف", "وضعیت", "تاریخ"])
        writer.writeheader()
        for r in records:
            score  = r["score"]
            *_, letter, _, _, _ = evaluate_grade(str(score))
            writer.writerow({
                "نام":    r["name"],
                "نمره":   score,
                "حرف":    letter,
                "وضعیت": "قبول" if passed(score) else "مردود",
                "تاریخ":  r.get("date", ""),
            })
    return path


# ── Menus ──────────────────────────────────────────────────────────────────────
def menu_add_grade(data: dict) -> None:
    banner("ثبت نمره جدید")

    name = input(f"  {C.YELLOW}نام دانش‌آموز : {C.RESET}").strip()
    if not name:
        print(f"  {C.RED}نام نمی‌تواند خالی باشد.{C.RESET}")
        return

    cls = input(f"  {C.YELLOW}نام کلاس      : {C.RESET}").strip() or "عمومی"

    raw = input(f"  {C.YELLOW}نمره (۰–۱۰۰)  : {C.RESET}").strip()
    score, letter, msg, colour, stars = evaluate_grade(raw)

    if score is None:
        print(f"\n  {C.RED}⚠  {msg}{C.RESET}")
        return

    grade_card(name, score, letter, msg, colour, stars)

    record = {
        "name":  name,
        "score": score,
        "class": cls,
        "date":  datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    data["students"].setdefault(name, []).append(record)
    data["classes"].setdefault(cls, []).append(record)
    save_data(data)
    print(f"\n  {C.GREEN}✓ نمره با موفقیت ذخیره شد.{C.RESET}")


def menu_view_student(data: dict) -> None:
    banner("پرونده دانش‌آموز")

    name = input(f"  {C.YELLOW}نام دانش‌آموز : {C.RESET}").strip()
    records = data["students"].get(name)

    if not records:
        print(f"  {C.RED}دانش‌آموزی با این نام یافت نشد.{C.RESET}")
        return

    scores = [r["score"] for r in records]
    stats  = class_stats(scores)

    section(f"تاریخچه نمرات — {name}")
    table_header(("ردیف", 6), ("نمره", 10), ("حرف", 6),
                 ("وضعیت", 10), ("کلاس", 12), ("تاریخ", 18))

    for i, r in enumerate(records, 1):
        s = r["score"]
        *_, letter, _, colour, _ = evaluate_grade(str(s))
        status = f"{C.GREEN}قبول{C.RESET}" if passed(s) else f"{C.RED}مردود{C.RESET}"
        print(f"  {i:<6}{colour}{s:<10.1f}{letter:<6}{C.RESET}"
              f"{status:<10}{r['class']:<12}{r.get('date','')}")

    section("آمار")
    row("تعداد نمرات",   str(stats["count"]))
    row("میانگین",        f"{stats['average']:.2f}")
    row("میانه",          f"{stats['median']:.2f}")
    row("بهترین نمره",    f"{stats['highest']:.1f}")
    row("ضعیف‌ترین نمره", f"{stats['lowest']:.1f}")
    row("نرخ قبولی",      f"{stats['pass_rate']:.1f}%",
        C.GREEN if stats["pass_rate"] >= 50 else C.RED)


def menu_class_report(data: dict) -> None:
    banner("گزارش کلاس")

    if not data["classes"]:
        print(f"  {C.RED}هیچ کلاسی ثبت نشده است.{C.RESET}")
        return

    section("کلاس‌های موجود")
    classes = list(data["classes"].keys())
    for i, c in enumerate(classes, 1):
        n = len(data["classes"][c])
        print(f"  {C.CYAN}{i}.{C.RESET} {c}  ({n} دانش‌آموز)")

    choice = input(f"\n  {C.YELLOW}شماره کلاس را وارد کنید : {C.RESET}").strip()
    try:
        cls = classes[int(choice) - 1]
    except (ValueError, IndexError):
        print(f"  {C.RED}انتخاب نامعتبر.{C.RESET}")
        return

    records = data["classes"][cls]
    scores  = [r["score"] for r in records]
    stats   = class_stats(scores)
    dist    = letter_distribution(scores)

    section(f"آمار کلاس — {cls}")
    row("تعداد دانش‌آموزان", str(stats["count"]))
    row("میانگین",            f"{stats['average']:.2f}")
    row("میانه",              f"{stats['median']:.2f}")
    row("انحراف معیار",       f"{stats['std_dev']:.2f}")
    row("بالاترین نمره",      f"{stats['highest']:.1f}")
    row("پایین‌ترین نمره",    f"{stats['lowest']:.1f}")
    row("قبول شده‌ها",        str(stats["pass_count"]), C.GREEN)
    row("مردودی‌ها",          str(stats["fail_count"]), C.RED)
    row("نرخ قبولی",          f"{stats['pass_rate']:.1f}%",
        C.GREEN if stats["pass_rate"] >= 50 else C.RED)

    section("توزیع نمرات")
    for letter in ["A+", "A", "B", "C", "F"]:
        count = dist.get(letter, 0)
        bar   = "█" * count
        print(f"  {C.BOLD}{letter:<3}{C.RESET} {bar} {count}")

    export = input(f"\n  {C.YELLOW}خروجی CSV بگیرید؟ (y/n) : {C.RESET}").strip().lower()
    if export == "y":
        named = [{"name": r["name"], "score": r["score"],
                  "date": r.get("date", "")} for r in records]
        path = export_class_csv(cls, named)
        print(f"  {C.GREEN}✓ ذخیره شد : {path}{C.RESET}")


def menu_leaderboard(data: dict) -> None:
    banner("جدول رتبه‌بندی")

    all_records: list[tuple[str, float]] = []
    for name, records in data["students"].items():
        if records:
            best = max(r["score"] for r in records)
            all_records.append((name, best))

    if not all_records:
        print(f"  {C.RED}هیچ داده‌ای ثبت نشده است.{C.RESET}")
        return

    all_records.sort(key=lambda x: x[1], reverse=True)

    section("برترین دانش‌آموزان")
    table_header(("رتبه", 7), ("نام", 22), ("بهترین نمره", 14), ("وضعیت", 10))

    medals = {1: "🥇", 2: "🥈", 3: "🥉"}
    for rank, (name, score) in enumerate(all_records, 1):
        medal  = medals.get(rank, f"{rank:>2}.")
        *_, letter, _, colour, _ = evaluate_grade(str(score))
        status = f"{C.GREEN}قبول{C.RESET}" if passed(score) else f"{C.RED}مردود{C.RESET}"
        print(f"  {medal:<7}{name:<22}{colour}{score:<14.1f}{C.RESET}{status}")


def menu_quick_check() -> None:
    banner("بررسی سریع نمره")
    print(f"  {C.DIM}(برای بازگشت خالی بگذارید){C.RESET}\n")

    while True:
        raw = input(f"  {C.YELLOW}نمره : {C.RESET}").strip()
        if not raw:
            break
        score, letter, msg, colour, stars = evaluate_grade(raw)
        if score is None:
            print(f"  {C.RED}⚠  {msg}{C.RESET}\n")
        else:
            status = f"{C.GREEN}قبول ✓" if passed(score) else f"{C.RED}مردود ✗"
            print(f"  {colour}{stars}  {letter}  —  {msg}{C.RESET}  |  {status}{C.RESET}\n")


def menu_delete_student(data: dict) -> None:
    banner("حذف دانش‌آموز")

    name = input(f"  {C.YELLOW}نام دانش‌آموز : {C.RESET}").strip()
    if name not in data["students"]:
        print(f"  {C.RED}دانش‌آموزی با این نام یافت نشد.{C.RESET}")
        return

    confirm = input(f"  {C.RED}آیا مطمئن هستید؟ (yes برای تأیید) : {C.RESET}").strip()
    if confirm.lower() != "yes":
        print(f"  {C.DIM}لغو شد.{C.RESET}")
        return

    del data["students"][name]
    for cls in data["classes"]:
        data["classes"][cls] = [r for r in data["classes"][cls] if r["name"] != name]
    save_data(data)
    print(f"  {C.GREEN}✓ {name} حذف شد.{C.RESET}")


# ── Main ───────────────────────────────────────────────────────────────────────
MENU_ITEMS = [
    ("1", "ثبت نمره جدید",         "green"),
    ("2", "پرونده دانش‌آموز",      "cyan"),
    ("3", "گزارش و آمار کلاس",     "cyan"),
    ("4", "جدول رتبه‌بندی",        "cyan"),
    ("5", "بررسی سریع نمره",       "yellow"),
    ("6", "حذف دانش‌آموز",         "red"),
    ("0", "خروج",                   "dim"),
]

_COLOUR_MAP = {
    "green": C.GREEN, "cyan": C.CYAN,
    "yellow": C.YELLOW, "red": C.RED, "dim": C.DIM,
}


def main_menu() -> None:
    banner("سیستم مدیریت و ارزیابی نمرات آموزشی  v2.0")
    print(f"  {C.DIM}Educational Grade Management System{C.RESET}\n")

    for key, label, colour in MENU_ITEMS:
        clr = _COLOUR_MAP.get(colour, C.WHITE)
        print(f"  {C.BOLD}{C.WHITE}[{key}]{C.RESET}  {clr}{label}{C.RESET}")
    print()


def main() -> None:
    data = load_data()

    while True:
        main_menu()
        choice = input(f"  {C.YELLOW}انتخاب شما : {C.RESET}").strip()

        if   choice == "1": menu_add_grade(data)
        elif choice == "2": menu_view_student(data)
        elif choice == "3": menu_class_report(data)
        elif choice == "4": menu_leaderboard(data)
        elif choice == "5": menu_quick_check()
        elif choice == "6": menu_delete_student(data)
        elif choice == "0":
            print(f"\n  {C.GREEN}خروج از برنامه. موفق باشید!{C.RESET}\n")
            break
        else:
            print(f"  {C.RED}گزینه نامعتبر است.{C.RESET}")

        input(f"\n  {C.DIM}← برای ادامه Enter بزنید…{C.RESET}")


if __name__ == "__main__":
    main()
