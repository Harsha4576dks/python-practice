def anagram():

    s = "listen"
    t = "silent"

    if sorted(s) == sorted(t):
        print("true")
    else:
        print("false")

anagram()