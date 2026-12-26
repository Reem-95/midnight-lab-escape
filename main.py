print(r'''
         o    .
       .    O
          o
       _____
       |   |
       |   |
      /  o  \
     /  .  o \
    /~~~~~~~~~\
   /  o   .  o \
  /  .  O   .   \
  \_____________/

                     MIDNIGHT LAB ESCAPE
''')

print("        Welcome to Laboratory game🧪!")
print(" You're locked in a lab at midnight and have to escape🧟.")
pick1= input("The lights go out. Do you go left or right?\n").lower()
# pick2=input("Yuo hear footsteps. do you Hide or run?\n").lower()
# pick3=input("there are three potion on the table. "
#             "Which one do you drink: red 🔴 ,blue 🔵 ,or green 🟢?\n").lower()




if pick1 == "right":
    print("You walked into a cloud of toxic gas. GAME OVER🫢! ")
else:
    pick2=input("You hear footsteps. do you Hide or run?\n").lower()
    if pick2 == "run":
        print("the robot guard caught you. GAME OVER🤖!")
    else:
     pick3=input ("there are three potion on the table."
                  " Which one do you drink: red 🔴 ,blue 🔵 ,or green 🟢?\n").lower()
     if pick3 == "red":
                 print("You turned into a frog. GAME OVER🐸!")
     elif pick3 == "blue":
                print("You fell asleep forever. GAME OVER🛌!")
     elif pick3 == "green":
                print ("You became invisible and escaped. You Win🥇!")
     else:
                print("The potion does not exist. GAME OVER❌!")
