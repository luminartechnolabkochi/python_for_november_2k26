# chk number is / by both 100 and 400

year = int(input("enter year "))

is_century_leap_year = year%100==0 and year%400==0

print(is_century_leap_year)
