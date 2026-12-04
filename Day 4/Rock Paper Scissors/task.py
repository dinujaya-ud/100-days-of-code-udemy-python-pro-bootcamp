import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

userchoice = input("0 = Rock, 1 = Paper 2 = Scissors ")

computer_choice = random.randint(0, 2)

print(f"Computer choose: {computer_choice}")