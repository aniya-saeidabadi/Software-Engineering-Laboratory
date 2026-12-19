import random

while True:
    print("\nبازی حدس عدد")
    print("1. آسان")
    print("2. متوسط")
    print("3. سخت")

    level = input("سطح بازی را انتخاب کنید: ")

    if level == "1":
        maximum = 20
        attempts = 7
    elif level == "2":
        maximum = 50
        attempts = 6
    elif level == "3":
        maximum = 100
        attempts = 5
    else:
        print("گزینه واردشده معتبر نیست.")
        continue

    # انتخاب یک عدد تصادفی با توجه به سطح بازی
    secret_number = random.randint(1, maximum)
    remaining = attempts
    won = False

    print("یک عدد بین ۱ تا", maximum, "حدس بزنید.")

    while remaining > 0:
        try:
            guess = int(input("حدس شما: "))
        except ValueError:
            print("لطفاً فقط عدد وارد کنید.")
            continue

        if guess < 1 or guess > maximum:
            print("عدد باید در محدوده بازی باشد.")
            continue

        remaining -= 1

        if guess == secret_number:
            print("آفرین! عدد را درست حدس زدید.")
            won = True
            break
        elif guess < secret_number:
            print("عدد اصلی بزرگ‌تر است.")
        else:
            print("عدد اصلی کوچک‌تر است.")

        print("تعداد فرصت باقی‌مانده:", remaining)

    if not won:
        print("فرصت‌ها تمام شد. عدد درست", secret_number, "بود.")

    again = input("\nبازی دوباره؟ (y/n): ").lower()
    if again != "y":
        print("بازی تمام شد.")
        break
