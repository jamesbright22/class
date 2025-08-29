
pass_word = "09011Abcd"

user_input1 = input("Enter your password: ")

if user_input1 == pass_word:
   print("Your password is correct: ")
   exit()

else:
    print("Your password is incorrect: ")

user_input2 = input("Enter another password (you have 2 attempts left): ")

if user_input2 == pass_word:
    print("Your password is correct: ")

else:
    print("Your password is incorrect   (you have 1 attempt left): ")

user_input3 = input("Enter another password (this is your final attempt): ")
if user_input3 == pass_word:
    print("Your password is correct: ")

else:
    print("Your password is incorrect(you're out of attempt): )")


