
fruits = ["mango","orange","apple","grapes","strawberry"]


fruits_starts_with= [f for f in fruits if f[0] in "aeiou"]

print(fruits_starts_with)


length_filter = {f for f in fruits if len(f)>5}

print(length_filter)