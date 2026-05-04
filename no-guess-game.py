import random
def playgame():
  print("Hello! Welcome to the Number Guessing Game!")
  print("Choose difficulty level")
  print("1.Easy with 1-50 number, 10 attempts")
  print("2.Moderate with 1-100 number, 8 attempts")
  print("3.Hard with 1-200 number, 6 attempts")
  choice=input("Enter your choice 1/2/3")
  if choice=="1":
    number=random.randint(1,50)
    max_attempts=10
  elif choice=="2":
    number=random.randint(1,100)
    max_attempts=8
  else:
    number=random.randint(1,200)
    max_attempts=6
  attempts=0
  print(f"You have {max_attempts} attempts. Good Luck!!")
  while attempts<max_attempts:
    guess=int(input("Enter your guess"))
    attempts+=1
    if guess<number:
      print("Too Low")
    elif guess>number:
      print("Too High")
    else:
      print(f"Correct! You guessed it in {attempts} attempts")
      return
  print(f"Game Over! The correct number was {number}")
playgame()
    

