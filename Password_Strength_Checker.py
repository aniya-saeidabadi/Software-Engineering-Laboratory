import secrets
import string

# بررسی می‌کند رمز عبور همه شرط‌های خواسته‌شده را دارد یا نه
def check_password(password):
    missing = []

    if len(password) < 8:
        missing.append("حداقل ۸ کاراکتر")

    if not any(char.islower() for char in password):
        missing.append("حداقل یک حرف کوچک انگلیسی")

    if not any(char.isupper() for char in password):
        missing.append("حداقل یک حرف بزرگ انگلیسی")

    if not any(char.isdigit() for char in password):
        missing.append("حداقل یک عدد")

    if not any(not char.isalnum() for char in password):
        missing.append("حداقل یک کاراکتر خاص")

    return missing


# ساخت یک رمز پیشنهادی که تمام شرط‌ها را داشته باشد
def make_password():
    letters = string.ascii_letters
    digits = string.digits
    special = "!@#$%&*?"

    # ابتدا از هر گروه یک کاراکتر انتخاب می‌کنیم
    password_chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(digits),
        secrets.choice(special)
    ]

    all_chars = letters + digits + special

    # بقیه کاراکترها به صورت تصادفی انتخاب می‌شوند
    for i in range(8):
        password_chars.append(secrets.choice(all_chars))

    # ترتیب کاراکترها را به شکل تصادفی تغییر می‌دهیم
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)


password = input("رمز عبور خود را وارد کنید: ")
problems = check_password(password)

if len(problems) == 0:
    print("رمز عبور شما تمام شرط‌های لازم را دارد.")
else:
    print("رمز عبور شما این شرط‌ها را ندارد:")
    for problem in problems:
        print("-", problem)

    print("\nیک رمز پیشنهادی:")
    print(make_password())
