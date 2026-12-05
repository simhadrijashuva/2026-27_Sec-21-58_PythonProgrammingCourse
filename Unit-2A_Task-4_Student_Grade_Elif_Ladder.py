#student grades
marks=int(input("Enter the marks out of 100: "))
if marks>=90: 
    print(f"YOU GOT GRADE -A (MARKS={marks})")
elif marks>=80 or marks<90:
    print(f"YOU GOT GRADE -B (MARKS={marks})")
elif marks>=70 or marks<80:
    print(f"YOU GOT GRADE -C (MARKS={marks})")
else:
    print(f"YOU GOT GRADE -D (MARKS={marks})")