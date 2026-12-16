## upper() return upper case version pf string object

```
text = "hai"

upper_text = text.upper()

print(upper_text) # HAI
```

## lower() return lower case version of string object

```
text = "HAI"

upper_text = text.lower()

print(upper_text) # hai
```

## isalpha() return true if string object is an alphabet return false otherwise

```
text="2pen"

print(text.isalpha()) #false

text="pen"
print(text.isalpha())#true
```

## isdigit() return true if string object is digit return false otherwise

```
vehicle_number = "1991"

print(vehicle_number.isdigit()) #true

vehicle_number = "kl-08-bn-1991"

print(vehicle_number.isdigit())#false

```


## isalnum() return true if string object is alphanumeric return false otherwise

```
text = "2pen"

print(text.isalnum()) #true


text="2 pen"

print(text.isalnum()) #false


```

## index(value) return index of first occurance specified value in string object 

```
text="hello"


print(text.index("e"))#1
print(text.index("l"))#1

```

## find(value) return index of first occurance specified value in string object 

```
text="hello"


print(text.find("e"))#1
print(text.find("l"))#1
print(text.find("z"))#-1

```


## rfind(value) return index of last occurance specified value in string object 

```
text="hello"

print(text.rfind("l"))#3


```

## count(value) return frequency of  value in string object 

```
text="hello"

print(text.count("l")) # 2
print(text.count("e")) # 1


```

## strip(value)  remove value from start and end

```

text = "$hello$"

print(text.strip("$")) # hello

text = "$hel$lo$"

print(text.strip("$")) # hel$lo
```

## split(value)  

```

text="python,is,simple"

words = text.split(",")

print(words)


```


