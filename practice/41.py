def array():
    numbers = [1, 12, -5, -6, 50, 3]
    k = 4

    window_sum = sum(numbers[:k])
    max_sum = window_sum

    for i in range(k, len(numbers)):
        window_sum = window_sum - numbers[i - k] + numbers[i]
        max_sum = max(max_sum, window_sum)

    print(max_sum / k)


array()