import random
print("\n\n-------Welcome To Snake Water Gun Game-------\n\n".center(100))


print("THE RULES: ")
print('''
      1. You need to select one move from Snake, Water and Gun
      2. The computer will select its own move
      3. Snake kills Water, Water kills Gun and Gun kills Snake
      4. If you win your score will be +1 and if you lose, your score will be -1
      5. Enter S for Snake, W for Water and G for gun
      ''')


game = ["S", "W", "G"]
score = 0
count = 0


print("\n----LET\'S BEGIN----\n".center(100))


while True:
    move = input("\nEnter your move in the required format or Enter E for exit: ").upper()
    if move in game:
        comp_move = random.choice(game)
        print("Computer's Move: ", comp_move)
        if move == comp_move:
         print("Draw")
         print("Your current score:", score)
         count += 1 
        elif (move == "S" and comp_move == "W") or (move == "G" and comp_move == "S") or (move == "W" and comp_move == "G"):
          print("You won")
          score += 1
          print("Your current score:", score)
          count += 1 
        elif (move == "W" and comp_move == "S") or (move == "S" and comp_move == "G") or (move == "G" and comp_move == "W"):
          print("You lost")
          score -= 1
          print("Your current score:", score)
          count += 1 
    elif move == "E":
          break
    else:
        print("Kindly enter a valid entry")
        

        
print("\nYou have played total", count, "rounds")
print("Your Final Score:", score)
print("Thank you for playing")