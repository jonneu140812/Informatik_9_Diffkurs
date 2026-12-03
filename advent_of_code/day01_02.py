with open("input.txt", "r") as datei:
    zeilen_liste = [zeile.strip() for zeile in datei]

input: list[int] = zeilen_liste
countNum: list[int] = []
countCount: list[int] = []
input.sort()
input.reverse()
last = input[-1]
recentSeen = 1

print(input)

for i in range(len(input)):
    if input[i - 1] != last:
        if len(countNum) > 2:
            for x in range(3):
                if countCount[x] > recentSeen:
                    countNum.pop(x)
                    countNum.append(input[i - 2])
                    countCount.pop(x)
                    countCount.append(recentSeen)
                    break
        else:
            countNum.append(input[i - 2])
            countCount.append(recentSeen)
        recentSeen = 1
    else:
        recentSeen += 1
    last = input[i - 1]

print(countNum)
print(countCount)
