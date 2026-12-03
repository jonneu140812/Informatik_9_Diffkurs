
x: int = int(input("Eine Zahl bitte! "))
i: int = 0
for i in range(1000):
    if i % x == 0:
        print(i)
