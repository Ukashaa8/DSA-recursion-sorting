def print_numbers(n):
    if n == 0:
        return
    print_numbers(n - 1)
    print(n)

print("Numbers from 1 to n:")
print_numbers(5)


def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)

total_sum = sum_numbers(5)
print("\nSum of numbers from 1 to n:", total_sum)


arr = [5, 3, 4, 1]

for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key

print("\nSorted list:", arr)
