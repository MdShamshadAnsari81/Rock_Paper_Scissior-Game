import random
while (True):
  
    print("-"*100)
    computer=["rock","paper","scissor"]
    comp=random.choice(computer)
    user=input("Enter Your Move:\nrock✊\npaper🖐️\nscissor✌️\n").lower()
    # if user not in "rock" or "paper" or "scisor":
    if user not in computer:
        print(f"You Chose {user}")
        print("Wrong Input🤬 \nPlease chose Correct Move😘 :")
        continue
    if user==comp:
        print(f"You Chose {user} And Computer Chose {comp}\nMatch Draw🤦")
        continue
    elif user=="rock" and comp=="paper":
        print(f"You Chose {user} And Computer chose {comp}\nOops! You Lost")
        continue
    elif user=="paper" and comp=="scissor":
        print(f"You chose {user} And Computer Chose {comp}\nOops! You Lost")
        continue
    elif user=="scissor" and comp=="rock":
        print(f"You Chose {user} And Computer Chose {comp}\nOops! You Lost")
        continue
    else:
        print(f"You Chose {user} And Computer Chose {comp}\nCongratulation You Win🍾🥳")
        print("*"*100)
    ask=input("Do You Want To Play More (yes/no)")
    if ask.lower()=="yes":
        continue
    else:
        print("Game Over : Thank You")
        break
