#Implement a Python program to check whether two strings are anagrams
s1=input("enter a string-1 : ")
s2=input("enter a string-2 : ")
if sorted(s1)==sorted(s2):
    print(f" {s1} - {s2} : anagrams!")
else:
    print(f" {s1} - {s2} : not anagrams!")
