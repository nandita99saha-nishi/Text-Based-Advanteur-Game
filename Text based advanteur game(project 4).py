from ctypes.macholib.dyld import DEFAULT_LIBRARY_FALLBACK

answer = input("do you want to play the game? [yes/no]:")

if answer == "yes":
    print("welcome to the game")
    answer = input("do you want to go jungle or cave? [jungle/cave]:")
if answer == "jungle":
    print("you can see the hungry tiger,Tiger will eat you.")
elif answer == "cave":
    print("you seen the bear in front of cave")
    answer = input("do you want to fight with the bear and run away?")
    if answer == "fight":
        print("bear is so much strong.you loss the game")
    elif answer == "run away":
       print("you go safely")
else:
    print("the game is closed")
