
import random

allowedSigns: list[str] = ['1','2','3','4','5','6','7','8','9','0','a','b','c','d','e','f','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','#','!','$','%','&','?','_']

code = ''

for _ in range(3):
    code += allowedSigns[random.randint(0,len(allowedSigns) - 3)]

print(code)

for i in allowedSigns:
    for x in allowedSigns:
        for n in allowedSigns:
            guess = i + x + n
            if guess == code:
                print(guess)
                quit()
            elif guess[0] == code[0]:
                print('first charactor correct')
