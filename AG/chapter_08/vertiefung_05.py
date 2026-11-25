x: int = int(input("Eine Zahl <= 1000: "))
y: int = 1
liste: list[int] = []

if x <= 1000:
  while 2 * y <= x:
    if x % y == 0:
      liste.append(y)
    y = y + 1
  liste.append(x)
  print(liste)

# bei zahlen unter 1000, wird der wert y wird mit 1 zusammen gerechnet bei und mit dem eingegenen wert x vergleich der vor gang geht weiter solange wie das doppelte von y kleiner gleich x ist.
# ist der modulo von den werten berechnen ist das ergebnis 0 wird dieser weerd in eine liste geschriben, ist der prozess zu wird noch der eingegene wert zur liste hinzu gefuegt.
