import random

computer = random.choice((-1,0,1))
Youstr = input("Enter your choice (s for Snake, w for Water, g for Gun): ")
Youdict = {'s': 1,'w' :0, 'g': -1}
reversedict= {1: 'Snake', 0: 'Water', -1: 'Gun'}

you = Youdict[Youstr]
print(f"You choose {reversedict[you]}\nComputer choose {reversedict[computer]}") 

if(computer==you):
    print("It's draw")
else:
    if(computer==-1 and you==1):
        print("You lose")
    elif(computer==-1 and you==0):
        print("You lose")
    elif(computer==0 and you==-1):
        print("You lose")
    elif(computer==0 and you==1):
        print("Youe win")
    elif(computer==1 and you==0):
        print("You lose")
    elif(computer==1 and you==-1):
        print("You win")
    else:
        print("Something went wrong")