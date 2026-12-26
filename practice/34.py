def find_largest(numbers):

    num = numbers[0]
    num1 = numbers[1]

    for number in numbers:
        if num1 < num:
            num = num1
            num1 = number

    return num1


print(find_largest([10, 25, 5, 80, 45]))

