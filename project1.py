""" snake = 0 
water = 1 
gun = -1 """


import random 
computer = random.choice([0,1,-1])
choices= input("enter your choice")
yourstr= { "w" : 1, "s" : 0 , "g" : -1  }
reverse= { 0 : "snake" , 1 : "water"  , -1 : "gun"   }
you = yourstr[choices]

print ( f" you choise {reverse[you]} , and computer chose {reverse[computer]} ")



if you  == computer : 
    print("Its a draw ")
else : 
    if you  == 1 and computer == -1: 
        print("Water drowns the gun !, you win ")
    if you == 1 and computer == 0: 
        print(" you lose  !")
    if you == -1 and computer == 1: 
        print("you lose  !")
    if you == 0 and computer == -1: 
        print(" you lose  !")
    if you == 0 and computer == 1: 
        print(" you win !")


import random

computer = random.choice([0, 1, -1])

choices = input("Enter your choice (w for water, s for snake, g for gun): ")

yourstr = {"w": 1, "s": 0, "g": -1}
reverse = {1: "Water", 0: "Snake", -1: "Gun"}

you = yourstr[choices]

print("You chose:", reverse[you])
print("Computer chose:", reverse[computer])

if you == computer:
    print("It's a draw!")


