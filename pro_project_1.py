import random

computer = random.choice([1,-1,0])
youstr = input("it is now your turn : ")
youdict = {"s":1,"w":-1,"g":0}
reversedict = {1:"snake",-1:"water",0:"gun"}
you = youdict[youstr]
print(f"you choose {reversedict[you]} \n computer has choosen {reversedict[computer]}")

# if(computer==you):
#     print("it's a draw!!")
# elif(computer == -1 and you == 1 ):        #-2
#     print("you Win!!")
# elif(computer == 1 and you == -1):         #2
#     print("you Lose!!")
# elif(computer == 1 and you == 0):          #1
#     print("you Win!!")
# elif(computer == 0 and you == 1):           #-1
#     print("you Lose!!")
# elif(computer == -1 and you == 0):          #-1
#     print("you lose!!")
# elif(computer == 0 and you == -1):           #1
#     print("you have won!!")


# or 


if(computer == you):
    print("its draw!!")
elif((computer - you)== -1 or (computer - you)== 2):
    print("you lose!!")
else:
    print("you have won!!")