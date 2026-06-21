import random 

emojis = {'r': '🎲', 'p': '📄', 's':'✂️'} 
choices =['r', 'p', 's']
def get_user_choice():
  while True:
   user_choice = input("Enter your choice (r, p, s): ").lower()
   if user_choice not in choices:
    print("Invalid choice. please choose r, p, or s: ")
    continue 
   else:
      return user_choice  
def player_vs_computer_choice():
   print(f"Computer chose: {emojis[computer_choice]}")
   print(f"you chose: {emojis[user_choice]}")

def compare_choices():
   if user_choice == computer_choice:
    print("it's a tie!")
    
   elif (user_choice == 'r' and computer_choice == 's') or\
     (user_choice =='p' and computer_choice == 'r') or\
         (user_choice == 's' and computer_choice == 'p'):
             print("You win!")
              
   else: 
    print("Computer wins!")
   
def play_again():

    play_again = input("Do you want to play again? (yes or no): ").lower()
    if play_again != 'yes':
      print("thanks for playing!")
                     

while True:
   user_choice = get_user_choice()
   
   computer_choice = random.choice(choices)
   player_vs_computer_choice()
   
   compare_choices()
   
   play_again()
   
   break 
   
    
   