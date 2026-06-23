import random

def main():
    answer = random.randint (1 , 100)
    attempts = 0
    winning = False 
    print(
        "Welcome to the Number Guessing Game!\n"
        "I'm thinking of a number between 1 and 100.\n"
        "You have 5 chances to guess the correct number.\n"
        "Please select the difficulty level:\n"
        "1. Easy (10 chances)\n"
        "2. Medium (5 chances)\n"
        "3. Hard (3 chances)"
    )
    while True:
        try:
            level = int(input("Enter your choice (1, 2, or 3): "))
        
        # Check if the number is within your valid range
            if level in (1,2,3):
                break  # Successfully got a valid number, exit the loop
            else:
                print("Error: Number must be 1, 2, or 3.")
            
        except ValueError:
            print("That is not a valid value.")
            print("You should enter a number between 1, 2, and 3.\n")

    chances = [10,5,3][level-1]
    print (f"Great! You have selected the {['Easy','Medium', 'Hard'][level-1]} difficulty level.")
    print("Let's start the game!")
    
    while (chances > 0):
        print (f"you have {chances} chances")
        
        try :
            guessing = int (input("Enter your guess: "))
            attempts +=1 
            if guessing== answer:
                print(f'Congratulations! You guessed the correct number in {attempts} attempts.')
                winning = True 
                playAgain()
                break
            elif guessing > answer:
                print(f'Incorrect! The number is less than {guessing}.')
                chances -=1 
                
            else :
                print(f'Incorrect! The number is greater than {guessing}.')
                chances -=1         

        except ValueError:
            print("That is not a valid value.")
            continue
    if not winning :
        print ('Sorry You lost the game')
        playAgain()





    



    
    










def playAgain ():
        play_again = input ('To play again press Y or y ' )
        if play_again in ['y' , 'Y']:
            main()


if __name__ == "__main__":
    main();