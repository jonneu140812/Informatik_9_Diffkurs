
start: int = int(input("> "))
ende: int = int(input("> "))
step: int = int(input("> "))
ergebniss: int = 0

for i in range(start, ende, step):
    ergebniss += i 

print(ergebniss)
