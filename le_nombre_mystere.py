import random
secret_number = random.randint(1,100)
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


