from datetime import datetime
import math

# زمان ورود هر خودرو با پلاک آن نگهداری می‌شود
cars = {}

DATE_FORMAT = "%Y-%m-%d %H:%M"


def read_time(message):
    """گرفتن تاریخ و ساعت با قالب مشخص"""
    while True:
        value = input(message)
        try:
            return datetime.strptime(value, DATE_FORMAT)
        except ValueError:
            print("قالب زمان درست نیست. نمونه: 2026-12-19 14:30")


while True:
    print("\nسامانه پارکینگ")
    print("1. ثبت ورود خودرو")
    print("2. ثبت خروج خودرو و محاسبه هزینه")
    print("3. نمایش خودروهای داخل پارکینگ")
    print("4. خروج از برنامه")

    choice = input("انتخاب شما: ")

    if choice == "1":
        plate = input("شماره پلاک را وارد کنید: ").strip()

        if plate == "":
            print("پلاک نمی‌تواند خالی باشد.")
        elif plate in cars:
            print("این خودرو قبلاً ثبت شده است.")
        else:
            entry_time = read_time("زمان ورود (سال-ماه-روز ساعت:دقیقه): ")
            cars[plate] = entry_time
            print("ورود خودرو ثبت شد.")

    elif choice == "2":
        plate = input("شماره پلاک را وارد کنید: ").strip()

        if plate not in cars:
            print("خودرویی با این پلاک در پارکینگ ثبت نشده است.")
        else:
            exit_time = read_time("زمان خروج (سال-ماه-روز ساعت:دقیقه): ")
            entry_time = cars[plate]

            if exit_time < entry_time:
                print("زمان خروج نمی‌تواند قبل از زمان ورود باشد.")
                continue

            # مدت توقف بر حسب ساعت محاسبه می‌شود
            duration = exit_time - entry_time
            total_hours = duration.total_seconds() / 3600

            # هر ساعت یا بخشی از آن یک ساعت حساب می‌شود
            billable_hours = math.ceil(total_hours)

            # هزینه ورودی ۲۰ و هزینه هر ساعت ۱۰ واحد است
            cost = 20 + (billable_hours * 10)

            # در صورت توقف بیشتر از ۸ ساعت، ۲۰ درصد تخفیف اعمال می‌شود
            if total_hours > 8:
                cost = cost * 0.8
                print("تخفیف ۲۰ درصدی اعمال شد.")

            print("مدت توقف:", round(total_hours, 2), "ساعت")
            print("هزینه نهایی:", cost)

            del cars[plate]

    elif choice == "3":
        if len(cars) == 0:
            print("خودرویی در پارکینگ نیست.")
        else:
            print("خودروهای ثبت‌شده:")
            for plate, entry_time in cars.items():
                print(plate, "-", entry_time.strftime(DATE_FORMAT))

    elif choice == "4":
        print("برنامه بسته شد.")
        break

    else:
        print("لطفاً یکی از گزینه‌های منو را انتخاب کنید.")
