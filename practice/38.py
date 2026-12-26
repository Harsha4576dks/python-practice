def check_palindrome():
    key = input("Enter a string: ")
    left = 0
    right = len(key) - 1
    is_palindrome = True

    while left < right:
        if key[left] != key[right]:
            is_palindrome = False
            break
        left += 1
        right -= 1

    if is_palindrome:
        print("true")
    else:
        print("false")


check_palindrome()