def secondLargestNumber():

    numbers = [10,25,5,80,45]
    second_largest = sorted(set(numbers))[-2]

    print(second_largest)


secondLargestNumber()
