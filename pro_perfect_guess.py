import random
n = random.randint(1,100)
a = -1
guess = 0
while(a != n):
    guess += 1
    a = int(input("guess the no. : "))
    if(a > n):
        print("lower the number please!!")
    else:
        print("higher the number please!!")
print(f"you have guessed the correct number {n} in {guess} attempts")