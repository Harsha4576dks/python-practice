def mini():

    numbers = [2, 3, 1, 2, 4, 3]
    target = 7

    left = 0
    window_sum = 0
    min_length = float('inf')

    for right in range(len(numbers)):

        window_sum += numbers[right]

        while window_sum >= target:

            min_length = min(min_length, right - left + 1)

            window_sum -= numbers[left]

            left += 1

    return min_length if min_length != float('inf') else 0


print(mini())
