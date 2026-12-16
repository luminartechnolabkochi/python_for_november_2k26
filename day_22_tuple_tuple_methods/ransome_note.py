
# ransomeNote

magazine="parot"

note ="rrrat"


for ch in note:

    if ch not in magazine or note.count(ch)>magazine.count(ch):

        print(False)
        break
else:

    print(True)

