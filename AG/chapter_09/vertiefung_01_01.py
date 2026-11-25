
start: int = int(input("> "))
ende: int = int(input("> "))
ergebniss: int = 0

for i in range(start, ende):
    if i % 2 == 0:
        ergebniss += i 

print(ergebniss)

