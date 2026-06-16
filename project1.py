import random

def gameWin(comp , you):
    if comp== you:
        return None
    if comp=='s':
        if you=='g':
            return True
        elif you=='w':
            return False
        
    elif comp=='w':
        if you=='s':
            return True
        elif you=='g':
            return False
        
    elif comp=='g':
        if you=='w':
            return True
        elif you=='s':
            return False
print("Computer's Turn : Snake(s) , Water(w) or Gun(g)?")
randNo=random.randint(1,3)
if randNo==1:
    comp='s'
elif randNo==2:
    comp='w'
elif randNo==3:
    comp='g'

you=input("Your Turn : Snake(s) , Water(w) or Gun(g)?")

win=gameWin(comp , you)

print(f"Computer chose {comp}")
print(f"You chose {you}")

if win==None:
    print("It's Tie!")
elif win==True:
    print("You Win")
elif win==False:
    print("You Lose")
