import random
r = random.randint(1,20)
# Guess the number game
while True:
    inp = int(input() )
    if (inp > r):
        print("wrong guess too high")
    elif (inp < r ):
        print ( "wrong guess too low")
    else:
        print( " correct guess " )
        break