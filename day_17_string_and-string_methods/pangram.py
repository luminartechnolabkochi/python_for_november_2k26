

text="the quick brown fox jumps over lazy dog"

alphabets="abcdefghijklmnopqrstuvwxyz".lower()



for al in alphabets:

    if al not in text:

        print("not a pangram")

        break

else:

    print("pangram")