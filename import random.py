import random
import time


play = input("What would you like to play? P/R/S:  ")
items = ["Rock", 'Paper', 'Scissors']
l = random.choice(items)
if l == "Rock":
    if play == "S":
        print("The AI has won!, You chose Scissors, and the AI chose rock..")
    elif play == "P":
        print("You have won!, You chose paper, The AI chose Rock")
    else:
        print("You have tied it!, You chose rock and the Ai chose it as well!")
elif l == "Paper":
    if play == "R":
        print('The Ai has won!, you chose rock, The Ai chose paper')
    elif play == "P":
        print("It was a tie! You chose paper, the Ai chose Paper as well!")
    else:
        print("You won! The AI chose paper, and you chose Scissors")
elif l == "Scissors":
    if play == "P":
        print("The Ai has won, you chose Paper, and The Ai chose Scisors...")
    elif play == "R":
        print("You have won!, you chose rock, while the Ai chose Scissors, Rock always beats Scissors!")
    else:
        print("It was a tie! You chose Scissors while the AI also chose Scissors!")
else:
    print("Error, something has gone wrong..")

time.sleep(3)

print("The Ai chose.. " + l)
print("You chose.. " + play)


