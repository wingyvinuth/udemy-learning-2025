#import random module into this program
import random

#Banker roulette
print("this is a program to demonstrate the utilization of random numbers in a bill payment game")

#list of friends
print('Create a list of friends')

friend_list=['ab','cd','ef','gh','kl']

#pick a random friend among the list to determine who pays the bill
print(random.choice(friend_list))

#we will obtain a randon integer based on the length of the list
random_number=random.randint(0,4)
print(friend_list[random_number])

list_length=len(friend_list)
print(list_length-1)
random_number=random.randint(0,list_length)
print(friend_list[random_number])