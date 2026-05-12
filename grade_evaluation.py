def evaluate_grade(grade_input):
    try:
        grade = float(grade_input)
    except ValueError:
        return "عدد وارد شده اشتباه است"

    if grade > 100:
        return "نمره وارد شده بیشتر از حد مجاز است"
    elif grade < 0:
        return "نمره وارد شده کمتر از حد مجاز است"
    elif grade >= 90:
        return "شما بهترین هستید"
    elif grade >= 80:
        return "شما خوب هستید"
    elif grade >= 70:
        return "شما می‌توانید بهتر باشید"
    elif grade >= 60:
        return "شما تجدید شده اید"
    else:
        return "عدد وارد شده اشتباه است"


def main():
    print("=" * 40)
    print("   سیستم ارزیابی نمرات آموزشی")
    print("=" * 40)

    while True:
        grade_input = input("\nنمره خود را وارد کنید (یا 'خروج' برای پایان): ").strip()

        if grade_input.lower() in ("exit", "quit", "خروج"):
            print("خروج از برنامه. موفق باشید!")
            break

        result = evaluate_grade(grade_input)
        print(f"نتیجه: {result}")


if __name__ == "__main__":
    main()
