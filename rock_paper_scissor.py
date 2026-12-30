import random
rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

scissors="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
my_list=[rock,paper,scissors]
user_choice=int(input("Enter the user choice 0 for rock,1 for paper,2 for scissors: "))
if user_choice<0 and user_choice>2:
    print("Invalid choice")
else:
       
    if user_choice==0:
        print(my_list[0])
    elif user_choice==1:
        print(my_list[1])
    else:
        print(my_list[2])
 

print("computer choice:")
computer_choice=random.randint(0,2)
print(my_list[computer_choice])
if user_choice==computer_choice:
    print("both are same")
elif user_choice==0 and computer_choice==1:
    print("computer win")
elif user_choice==0 and computer_choice==2:
    print("User win")
elif user_choice==1 and computer_choice==0:
    print("User win")
elif user_choice==1 and computer_choice==2:
    print("computer win")
elif user_choice==2 and computer_choice==0:
    print("computer win")
elif user_choice==2 and computer_choice==1:
    print("user win")
else:
    print("It is a invalid choice")

"""
answer=(user_choice-computer_choice)%3
if answer==1:
    print("User win")
else:
    print("computer win")
"""

