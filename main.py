import random

def display_rules():
    print("Welcome to Number Guessing Game!\n")
    print("I have selected a number between 1 and 100.")
    print("You have 7 attempts to guess it.\n")
    
def again():
    play_again=input("Do you want to play again?(Yes/No)").strip().lower()
    if play_again == "yes":
        return game()
    else:
        return " Thanks for playing!."

def game():
   
    #generate random number
    original_num = random.randint(1,100)
    chance=0
    game_won=False
    while chance<7:
        
        try:
            guess=int(input("please enter your guess number between 1 to 100:\n"))
            
        except ValueError:
            print("please enter a valid number.\n")
            continue
        if guess <=100 and guess >=1:
            chance+=1
            if guess == original_num:
                print("great! you guessed correct.")
                game_won=True
                break
                
                
            elif guess >original_num:
                print("Too high. Try lower number.")
                print(f"{7-chance} chances left \n")
                
            else:
                print("Too low. Try higher number")
                print(f"{7-chance} chances left \n")

                
        else:
            print("you guessing out of range, please enter number between 1 to 100\n")      
    if not game_won:
        print(f"your 7 chances done. the original number is {original_num}\n") 
    return again()
display_rules()
play=game()
print(play)