print('Welcome to Treasure island')
print('your mission is to find the treasure')
first_choice=input('Where do you want to go? Left or Right!').lower()
if (first_choice == 'left'):
    second_choice = input('What do you want to do ? Swim or Wait!').lower()
    if(second_choice == 'wait'):
        third_choice = input('Which colour you want to choose? Red, Yellow or Blue').lower()
        if (third_choice == 'yellow'):
            print('You are the winner')
        elif(third_choice == 'blue'):
            print('You have forfeited the game')
        else:
            print('You have lost the game')
    else:
        print('You have been eaten by a crocodile !! you have lost the game')
else:
    print('You have made the wrong choice! You should have chosen Left')
