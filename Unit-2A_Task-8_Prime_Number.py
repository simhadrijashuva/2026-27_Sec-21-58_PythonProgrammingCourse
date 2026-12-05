n=int(input("EnTER A NUMBER : "))
if n >= 0 and n <= 100 :
    if n == 2 or n == 3 or n == 5 or n== 7 :
        print(f"THE NUMBER -{n} IS PRIME.")
    elif n == 0 or n== 1:
         print(f"THE NUMBER -{n} IS NOT PRIME.")
    elif n % 2 ==0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0  :
        print(f"THE NUMBER -{n} IS NOT PRIME.")
    else:
        print(f"THE NUMBER : {n} IS PRIME.")
else: 
    print(f"INVALID INPUT!")