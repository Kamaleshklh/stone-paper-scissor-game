import random
score=0
options=["stone","paper","scissors"]
print("welcome to stone paper scissor game")
while True:
    computer=random.choice(options)
    print("stone-paper-scissors : choose any one")
    user=input("your choice:").lower()
    if user not in options:
        print("invalid option")
    elif(user=="stone" and computer=="scissors" or user=="paper" and computer=="stone" or user=="paper" and computer=="stone"):
        print("you:",user)
        print("computer:",computer)
        print("you win")
        score=score+1
    elif(user=="paper" and computer=="paper" or user=="stone" and computer=="stone" or user=="scissors" and computer=="scissors"):
        print("you:",user)
        print("computer:",computer)
        print("match is tie")
    else:
        print("you:",user)
        print("computer:",computer)
        print("you lose")
        break
    
