def palindrome():

    key = input("enter a key: ")


    for k in key:
        if key[::-1] == key:
            print("it is a palindrome")
            exit()
        else:
            print("it is not palindrome")
            exit()

palindrome()
