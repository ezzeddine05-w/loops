import random
secret_number1 = random.randint(1,100)
secret_number = 37
nombre = 0
tentatives = 0

while nombre != secret_number :
    nombre = int(input("donner un nombre :"))
    tentatives += 1
    if nombre > secret_number:
        print("trop grand")
    elif nombre < secret_number :
        print("trop petit")
    else :
        print(f"Bravo, trouvé en {tentatives} essais")







