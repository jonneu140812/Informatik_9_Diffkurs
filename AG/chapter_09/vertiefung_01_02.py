
start: int = int(input("> "))
ende: int = int(input("> "))
ergebniss: int = 0

for i in range(start, ende):
    ergebniss += i 

print(ergebniss)
print(ergebniss / (i + 1))
