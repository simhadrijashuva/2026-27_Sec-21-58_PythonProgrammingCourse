#	Implement a Python program to demonstrate tuple operations (concatenation, slicing, unpacking)
a=(5,4,3,2,1)
b=(1,2,3)
print("Concatinaton : {}".format(a+b))
print("slicing : {}".format(a[:3]))
c,d,e=b
print("Unpacking : {}-{}-{} !".format(c,d,e))