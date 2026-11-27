import random
print("Угадайте число!")
N = int(random.randint(1, 100))
count = 0
while True:
    try:
        User = int(input("Введите число:"))
        count += 1
    except ValueError:
        print("Можно ввести только числа!")
        continue
    if N > User:
        print("Маленькое значение")
    elif N < User:
        print("Большое значение")
    elif N == User:
        print("Угадал!")
        print("Потрачено попыток:",count)
        print("Хочешь сыграть еще?")
        User = input("Ответ:")
        if User == 'Yes' or User == 'Y' or User == 'YES' or User == 'yes' or User == 'y':
            print("Угадайте число!")
            N = int(random.randint(1, 100))
            count = 0
            continue
        elif User == 'No' or User == 'N' or User == 'NO' or User == 'no' or User == 'n':
            break
