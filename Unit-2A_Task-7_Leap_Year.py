# leap year
year=int(input("Enter a year : "))
if year > 0 :
    if year % 400==0 :
        print(f"THE YEAR - {year} IS LEAP YEAR.")
    elif year % 100==0 :
        print(f"THE YEAR - {year} IS NOT LEAP YEAR.")
    elif year % 4==0 :
        print(f"THE YEAR - {year} IS LEAP YEAR.")
    else: 
        print(f"THE YEAR - {year} IS NOT LEAP YEAR.")
else:
    if year==0:
        print("INVALID INPUT MAN!")
    else:
        print("NOOB! TIME IS ALWALY GO FORWARD.(YEAR MUST BE POSITIVE)")