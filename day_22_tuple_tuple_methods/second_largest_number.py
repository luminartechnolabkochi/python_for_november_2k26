

# maximum occuring vowel in a string


text="hellowrold"

vowels = "vowels"

vowel_count = {}

for char in text:

    if char in vowels:

        if char in vowel_count:

            vowel_count[char]+=1
        else:
            vowel_count[char]=1

print(max(vowel_count,key=lambda k:vowel_count[k]))

