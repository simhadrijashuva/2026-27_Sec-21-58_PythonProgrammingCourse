#Sum_and_Average_of_N_Numbers_For_Loop
n=int(input("ENTER A NUMBER: "))
total=0
for i in range(1,n+1):
    total+=i
    avg=total//i
    i+=1
print(f"The sum of the Number {n} : {total}")
print(f"The average of the Number {n} : {avg}")