def secondLargestNumber():

    numbers = [10,25,5,80,45]
    largest_number = numbers[0]
    second_number = numbers[1]

    if second_number > largest_number:
        largest_number, second_number = second_number, largest_number

    for num in numbers:
        if num > largest_number:
            second_number = largest_number
            largest_number = num
        elif num > second_number:
            second_number = num

    print(second_number)


secondLargestNumber()
