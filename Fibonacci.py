N = int(input("Введите количество чисел Фибоначчи: "))

a, b = 1, 1

for i in range(N):
    print(a)
    a, b = b, a + b