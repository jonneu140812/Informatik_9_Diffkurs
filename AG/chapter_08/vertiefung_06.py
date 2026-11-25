
Alphabet: list[str] = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

word: str = input('> ')
movBy: int = int(input('> '))
caesarCyper: str = ''

for i in range(len(word)):
    if word[i] in Alphabet: 
        caesarCyper = caesarCyper + Alphabet[(Alphabet.index(word[i]) + movBy) % 26]
    else:
        caesarCyper = caesarCyper + word[i]
print(caesarCyper)
