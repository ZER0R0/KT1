import random
user_vvod = ""
poka = 0
while poka < 3:
  user_vvod = input("Введите ваше сообщение: ")
  if user_vvod == "ПОКА" and poka < 3:
    poka+=1
    if poka < 3:
      print("Чего чего ?")
    else:
      print("Пока")
  elif user_vvod == user_vvod.upper():
    print(f"Да с {random.randint(1930, 1950)}")
  else:
    print("ГОВОРИ ГРОМЧЕ")