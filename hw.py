import random

move = (input("Do you play rock, paper, or scissors?\n")).lower()
move = str(move)

rps = ('rock', 'paper', 'scissors')
comp = random.choice(rps)
print (f"The computer chose: {comp}")

if move == 'rock' and comp == 'scissors':
    print("Player wins!")
elif move == 'paper' and comp == 'rock':
    print("Player wins!")
elif move == 'scissors' and comp == 'paper':
    print("Player wins!")

elif move == 'rock' and comp == 'paper':
    print("Computer wins!")
elif move == 'paper' and comp == 'scissors':
    print("Computer wins!")
elif move == 'scissors' and comp == 'rock':
    print("Computer wins!")

elif move == comp:
    print("Tie!")

else:
    print("Please enter either rock, paper, or scissors.")