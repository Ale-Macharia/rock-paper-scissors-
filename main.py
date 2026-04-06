import random

print('This is Rock Paper Scessors Game')


def game():
    print()
    print()

    
    choices = ['rock', 'paper', 'scissors']
    player_choice = input('Rock , Paper, Scissors \nYour Choice is >> ')
    computer_choice = random.choice(choices)

    line = '><'* 15

    choice_feedback = f'''
You chose {player_choice}
And The Computer chose {computer_choice}
'''

    if player_choice == computer_choice:
        print(choice_feedback)
        print('Its a Draw \n ')
        print(line)
    
    elif computer_choice == 'rock' and player_choice == 'paper':
        print(choice_feedback)
        print('You win !! \nPaper covers the Rock \n ')
        print(line)

    elif computer_choice == 'scissors' and player_choice == 'paper':
        print(choice_feedback)
        print('You Lose. \nscissors cut the Paper \n ')
        print(line)

    elif computer_choice == 'scissors' and player_choice == 'rock':
        print(choice_feedback)
        print('You Lose !!. \nRock crushes Scissors \n ')   
        print(line)

    elif computer_choice == 'paper' and player_choice == 'rock':
        print(choice_feedback)
        print('You Lose. \nPaper covers the Rock \n ')
        print(line)

    elif computer_choice == 'paper' and player_choice == 'scissors':
        print(choice_feedback)
        print('You Win !!. \nscissors cut the Paper \n ')
        print(line)

    elif computer_choice == 'rock' and player_choice == 'scissors':
        print(choice_feedback)
        print('You Lose !!. \nRock crushes Scissors \n ')
        print(line)

    else: 
        print('Invalid choice')
        print(line )

while True:
    game()
