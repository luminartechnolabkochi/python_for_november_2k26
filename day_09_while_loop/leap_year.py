# w.a.p display leap years from 1800 to 2026


for year in range(1800,1901):

    if (year%100==0 and year%400==0) or (year%100!=0 and year%4==0):

        print(year)

    