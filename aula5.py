import random
numero = random.randint(0,10)
tentativa = 1 
while(tentativa <= 3):
    print("Adivinhe o número que estou pensando, de 0 a 10")
    chute = int(input("Digite o seu chute:"))
    if (numero == chute):
        print("Acertou!")
        break
    else:
        print("Errou :c")

        if (numero > chute ):
            print ("O número é maior que a tentativa")
        else:
            print("o número é menor que a tentativa")


    tentativa = tentativa + 1
print (numero)
   