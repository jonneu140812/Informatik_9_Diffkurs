
namen: list[str] = ["Anna", "Ben", "Clara", "David", "Emma"]
count = 0

for i in namen:
    if len(i) == 4:
        count += 1
        print(i)
print(count)
