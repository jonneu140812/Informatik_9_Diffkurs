
import random

print('Rock 1, Paper 2, Sissors 3')

options = [1,2,3]
player = ''
bot = 1
round = 0
score = 0

while True:
	round += 1 
	player = int(input('you: '))
	bot = random.randint(1,3)
	print(f"bot: {bot}")

	if player == bot:
		print('tie')
	elif options[player - 2] == bot:
		print('win')
		score += 1
	else:
		print('lose')
		score -= 1
	

	print(f"score: {score}")
	print(f"round: {round}")
