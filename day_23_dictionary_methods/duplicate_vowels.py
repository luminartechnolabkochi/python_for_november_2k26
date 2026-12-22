
word="pythonprogrammingaa"
# duplicate vowels

vowels="aeiou"

char_count={}

for ch in word:

    if ch in vowels:

        char_count[ch]=word.count(ch)


for k,v in char_count.items():

    if v>1:

        print(k)