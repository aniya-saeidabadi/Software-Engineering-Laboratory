import random

# ساخت آرایه‌ای شامل ۱۰۰ عدد صحیح تصادفی
numbers = []

for i in range(100):
    numbers.append(random.randint(1, 100))

# محاسبه میانگین هر سه خانه متوالی
averages = []

for i in range(len(numbers) - 2):
    average = (numbers[i] + numbers[i + 1] + numbers[i + 2]) / 3
    averages.append(average)

# نمایش آرایه اول
print("آرایه اول:")
print(numbers)

# نمایش آرایه دوم
print("\nمیانگین گروه‌های سه‌تایی:")
print(averages)

print("\nتعداد میانگین‌های محاسبه‌شده:", len(averages))
