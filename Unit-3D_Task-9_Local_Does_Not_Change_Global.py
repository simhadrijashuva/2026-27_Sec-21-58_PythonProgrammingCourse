# Unit 3D Task 9: Local does not change global

x = 10


def demo():
    x = 20
    print("Inside function, x =", x)


demo()
print("Outside function, x =", x)
