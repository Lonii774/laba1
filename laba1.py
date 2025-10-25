import random

n = int(input())

arr = [random.randint(0, 99) for _ in range(n)]
print("Исходный массив:", arr)

for i in range(n):
    for j in range(n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Отсортированный массив:", arr)


#ЛАБА 2(списки)
n = int(input("\nВведите количество элементов: "))

b = [random.randint(0, 99) for _ in range(n)]
print("Исходный список:", b)

for i in range(n - 1):
    for j in range(n - i - 1):
        if b[j] > b[j + 1]:
            b[j], b[j + 1] = b[j + 1], b[j]

print("Отсортированный список:", b)


