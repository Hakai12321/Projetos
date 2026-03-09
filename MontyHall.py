import random
media = 0
portas=["a","b","c"]
for cont in range(0,50,1):
    estavaNaOutra = 0
    estavaNaMesma = 0 
    for i in range(0,100,1):
        contInicio = 0
        portaCerta = random.choice(portas)
        escolha = random.choice(portas)

        #remove o "a"
        if "a" != portaCerta and "a" != escolha:
            escolha2 = random.choice(portas if porta!= "a")
        #remove o "b"
        elif "b" !=  portaCerta and "b" != escolha:
            escolha2 = random.choice(["a","c"])
        #remove o "c"
        else:
            escolha2 = random.choice(["b","a"])

        #se       trocou       e           errou
        if((escolha2 != escolha) == (escolha2 != portaCerta)):
            estavaNaMesma +=1
        # se trocou a escolha e estava certa ou trocou e estava errada
        else:
            estavaNaOutra +=1

    print(f"Teste {cont}")
    print(estavaNaOutra)
    print(estavaNaMesma)
    print(f"\nChances de ganhar o prêmio ao trocar de porta no teste Nº {cont}: {estavaNaOutra}%")
    media+= estavaNaOutra
media/=50
print(f"\nDe acordo com os 50 teste feitos, as chances de ganhar o prêmio ao trocar de porta são de: {media}%\n\n")





