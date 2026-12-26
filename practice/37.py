def pointers():
    numbers = [5, 10, 15, 20, 25]

    left = 0
    right = len(numbers) - 1

    while left < right:
        numbers[left], numbers[right] = numbers[right], numbers[left]
        left += 1
        right -= 1

    print(numbers)


pointers()