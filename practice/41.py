def array():

    numbers = [1, 12, -5, -6, 50, 3]
    k = 4

    max_window = sum(numbers[:k])
    max_number = max_window

    for i in range(k, len(numbers)):

        max_window = max_window - numbers[i - k] + numbers[i]
        maxi = max(max_window, max_number)
        

    print(maxi / k)

array()