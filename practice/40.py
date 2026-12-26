def maxi():

    numbers = [4, 2, 10, 3, 8, 5]
    k = 2
    window_sum = sum(numbers[:k])
    max_sum = window_sum

    for i in range(k, len(numbers)):

        window_sum = window_sum - numbers[i - k] + numbers[i]
        
        max_sum  = max(max_sum, window_sum)

    print(max_sum)

maxi()