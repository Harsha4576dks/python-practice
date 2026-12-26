def prac():

    numbers = [2, 7, 11, 15]
    target = 9

    left = 0
    right = len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]

        if total == target:
            print(numbers[left], numbers[right])

        if total < target:
            left += 1
            
        else:
            right -= 1

    

prac()