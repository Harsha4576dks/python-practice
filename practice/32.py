def duplicate():

    numbers = [1, 2, 3, 1]

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]:
                print("false")

duplicate()