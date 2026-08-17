import random

targate=random.randint(1,100)

while True:
      
      user_choice= int(input("Gauss the targete or quit the game: "))
      if(user_choice==targate):
            print(" you are prediction is correct : ")
            break
      
      elif(user_choice==quit):
            print("Now you are the out of the game: ")
            break
      elif(user_choice<targate):
            print(" you are prediction is smaller of the targate : Now again gauss the targate : ")

      else:
             print(" you are prediction is grater of the targate : Now again gauss the targate : ")

      

print("__________GAME IS OVER_____________")