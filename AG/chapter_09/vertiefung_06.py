
import random

#0 0  0  0
#0 1 |2 |3
#  - |- |-
#0 4 |5 |6
#  - |- |-
#0 7 |8 |9
#0

freeSpaces = [1, 2, 3, 4, 5, 6, 7, 8, 9]
player = 0
bot = 0
scoreVOne = 0
scoreVTwo = 0
scoreVThree = 0
scoreHOne = 0
scoreHTwo = 0
scoreHThree = 0 
scoreDOne = 0
scoreDTwo = 0
p1 = '1'
p2 = '2'
p3 = '3'
p4 = '4'
p5 = '5'
p6 = '6'
p7 = '7'
p8 = '8'
p9 = '9'


for _ in range(9):
	player = int(input('>>> '))
	freeSpaces.remove(player)
	
	match player:
		case 1:
			p1 = 'x'
			scoreVOne += 1
			scoreHOne += 1
			scoreDOne += 1
		case 2:
			p2 = 'x'
			scoreVTwo += 1
			scoreHOne += 1
		case 3:
			p3 = 'x'
			scoreVThree += 1
			scoreHOne += 1
			scoreDTwo += 1
		case 4:
			p4 = 'x'
			scoreVOne += 1
			scoreHTwo += 1
		case 5:
			p5 = 'x'
			scoreVTwo += 1
			scoreHTwo += 1
			scoreDOne += 1
			scoreDTwo += 1
		case 6:
			p6 = 'x'
			scoreVThree += 1
			scoreHTwo += 1
		case 7:
			p7 = 'x'
			scoreVOne += 1
			scoreHThree += 1
			scoreDTwo += 1
		case 8:
			p8 = 'x'
			scoreVTwo += 1
			scoreHThree += 1
		case 9:
			p9 = 'x'
			scoreVThree += 1
			scoreHThree += 1
			scoreDOne += 1
	
	bot = random.randint(1, len(freeSpaces)) - 1
	print(freeSpaces[bot])

	match freeSpaces[bot]:
		case 1:
			p1 = 'o'
			scoreVOne -= 1
			scoreHOne -= 1
			scoreDOne -= 1
		case 2:
			p2 = 'o'
			scoreVTwo -= 1
			scoreHOne -= 1
		case 3:
			p3 = 'o'
			scoreVThree -= 1
			scoreHOne -= 1
			scoreDTwo -= 1
		case 4:
			p4 = 'o'
			scoreVOne -= 1
			scoreHTwo -= 1
		case 5:
			p5 = 'o'
			scoreVTwo -= 1
			scoreHTwo -= 1
			scoreDOne -= 1
			scoreDTwo -= 1
		case 6:
			p6 = 'o'
			scoreVThree -= 1
			scoreHTwo -= 1
		case 7:
			p7 = 'o'
			scoreVOne -= 1
			scoreHThree -= 1
			scoreDTwo -= 1
		case 8:
			p8 = 'o'
			scoreVTwo -= 1
			scoreHThree -= 1
		case 9:
			p9 = 'o'
			scoreVThree -= 1
			scoreHThree -= 1
			scoreDOne -= 1
		
	freeSpaces.pop(bot)

	print(f"{p1}|{p2}|{p3}")
	print("-|-|-")
	print(f"{p4}|{p5}|{p6}")
	print("-|-|-")
	print(f"{p7}|{p8}|{p9}")

	if scoreVOne == 3 or scoreVTwo == 3 or scoreVThree == 3 or scoreHOne == 3 or scoreHTwo == 3 or scoreHThree == 3 or scoreDOne == 3 or scoreDTwo == 3:
		print('you win')
		break
	
	if freeSpaces == []:
		print('tie')
		break
		
	if scoreVOne == -3 or scoreVTwo == -3 or scoreVThree == -3 or scoreHOne == -3 or scoreHTwo == -3 or scoreHThree == -3 or scoreDOne == -3 or scoreDTwo == -3:
		print('you lose')
		break
