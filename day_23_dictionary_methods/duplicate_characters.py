text="abcdefghabc"


char_count={}

for ch in text:

    char_count[ch]=text.count(ch)


for k,v in char_count.items():

    if v>1:

        print(k)

