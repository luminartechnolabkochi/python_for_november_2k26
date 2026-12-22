

rto_code =["trivandrum-1","kollam-2","pathanamthitta-3","alapuzha-4"]


dictionary = {}

for text in rto_code:

    district,code=text.split("-")

    dictionary[district]=code

print(dictionary)


state_code =["kerala-kl","tamilnadu-tn","gujarath-gj","pondycherry-py"]




