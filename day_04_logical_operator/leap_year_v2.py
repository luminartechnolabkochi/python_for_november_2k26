# (year / by 100 and year / by 400) or (year not / by 100 and year / 4)



year = int(input("enter year"))

is_leap_year = (year%100==0 and year%400==0) or (year%100!=0 and year%4==0)

print(is_leap_year)


