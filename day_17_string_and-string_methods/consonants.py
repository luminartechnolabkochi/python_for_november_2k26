
"""
text ="pythonprogramming"

vowels="aeiou"

c_count = 0 

for ch in text:

    if vowels.count(ch)==0 and ch.isalpha():

        c_count= c_count+1

print(c_count)

"""

def consonant_count(text):

    vowels="aeiou"

    c_count = 0

    for ch in text:

        if vowels.count(ch)==0 and ch.isalpha():

            c_count = c_count+1

    print(c_count)

consonant_count("the quick brown fox jumps over lazy dog")
