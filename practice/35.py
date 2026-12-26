def reverse():

    key = input("Enter a string: ")

    reversed_string = ""

    for k in range(len(key) - 1, -1, -1):
        reversed_string += key[k]

    return reversed_string


print(reverse())