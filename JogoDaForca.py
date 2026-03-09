# Jogo da forca
import random

#vetor de categorias

jogos = ['minecraft', 'hollow knight', 'league of legends', 'fortnite', 'sekiro', 'red dead redemption', 'god of war', 'dark souls', 'fifa', 'terraria','valorant','persona','bad ice cream', 'super smash bros', 'roblox',"the legend of zelda",'undertale','cuphead','doom ethernal','final fantasy','elden ring','super mario bros', 'angry birds','assassins creed','the last of us', ]
paises = ["Brasil", "Estados Unidos", "Argentina",  "Alemanha", "Espanha", "Reino Unido", "Portugal", "China",  "Egito", "Coreia do Sul","Zimbabue"]
animais = ["cachorro", "gato", "elefante", "leao", "tigre", "girafa", "urso", "zebra", "lobo", "rinoceronte", "hipopotamo", "macaco", "canguru", "panda", "tartaruga", "aguia", "pinguim", "jacare", "cavalo", "raposa"]
comidas = ['lasanha', 'sushi', 'salada', 'churrasco', 'feijoada', 'milho verde', 'hamburguer', 'pizza', 'pipoca', 'brigadeiro', 'nuggets', 'temaki', 'torresmo', 'pururuca', 'amendoim', 'pudim', 'sorvete', 'spaghetti', 'kibe', 'esfiha']
linhas = []
letras_usadas = []
dnv = 'a'
cont_v = 0
cont_d = 0

#repetição do jogo

while(dnv not in ['não' , 'nao' , 'n']):
    letras_usadas = []
    letras_erradas = []

    #escolha categoria

    categoria = int(input("\n\nCategorias:\n1 - Jogos\n2 - Países\n3 - Animais\n4 - Comidas\n"))
    if(categoria == 1):
        cat = 'jogos'
    if(categoria == 2):
        cat = 'países'
    if(categoria == 3):
        cat = 'animais'
    if(categoria == 4):
        cat = 'comidas'
    des_forca = [f'''
    +---+
    | |         Categoria: {cat}
    |           
    |           Se você adivinhar errado, você perde!
    |
    |
    =========''', f'''
    +---+
    | |         Categoria: {cat}
    | O
    |           Se você adivinhar errado, você perde!
    |
    |
    =========''', f'''
    +---+
    | |         Categoria: {cat}
    | O
    | |         Se você adivinhar errado, você perde!
    |
    |
    =========''', f'''
    +---+
    | |         Categoria: {cat}
    | O
    |/|         Se você adivinhar errado, você perde!
    |
    |
    =========''', f'''
    +---+
    | |         Categoria: {cat}
    | O
    |/|\\       Se você adivinhar errado, você perde!
    |
    |
    =========''', f'''
    +---+
    | |         Categoria: {cat}
    | O
    |/|\\       Se você adivinhar errado, você perde!
    |/
    |
    =========''', f'''
    +---+
    | |         Categoria: {cat}
    | O
    |/|\        Se você adivinhar errado, você perde!
    |/ \ 
    |
    =========''']

    if(categoria in [1,2,3,4]):
        match categoria:
            case 1: 
                resp = random.choice(jogos)
            case 2: 
                resp = random.choice(paises)
            case 3: 
                resp = random.choice(animais)
            case 4: 
                resp = random.choice(comidas)
        #faz as linhas
        resp = resp.lower()
        resp_vet = list(resp)
        for i in range(len(resp_vet)):
            if(resp_vet[i]== " "):
                linhas.append(' ')
            else:
                linhas.append('_') 
        for i in range(len(resp)):
            print(f"{linhas[i]}",end=" ")

        # começa o jogo
        erro = 0
        ganhar = 1
        while(erro != 6 and ganhar!=0):
            print(des_forca[erro])
            letra_resp = input("//Escolha uma letra// \n//Caso queira tentar advinhar a resposta, digite 1//\n").lower()
            if(letra_resp in letras_usadas):
                print("Letra já usada")  

            else:
                letras_usadas.append(letra_resp)
                cont = 0
                if(letra_resp == '1'):
                    letra_resp = input("Digite seu palpite\n").lower()
                    if(letra_resp == resp):
                        ganhar = 0
                    else:
                        erro = 6
                else:

                    #acertou

                    if(letra_resp in resp_vet):
                        for i in range(len(resp_vet)):
                            if(resp_vet[i]== " "):
                                linhas.insert(i,' ')
                            elif(resp_vet[i] in letras_usadas):
                                linhas.insert(i,resp_vet[i])
                            else:
                                linhas.insert(i,'_') 
                        for i in range(len(resp)):
                            print(f"{linhas[i]}",end=" ")
                    else:

                    #errou

                        erro+=1
                        for i in range(len(resp_vet)):
                            if(resp_vet[i]== " "):
                                linhas.insert(i,' ')
                            elif(resp_vet[i] in letras_usadas):
                                linhas.insert(i,resp_vet[i])
                            else:
                                linhas.insert(i,'_') 
                        for i in range(len(resp)):
                            print(f"{linhas[i]}",end=" ")
                        letras_erradas.append(letra_resp)
                    print("\n Letras erradas:")
                    for i in range(len(letras_erradas)):
                        print(f"{letras_erradas[i]} //",end=" ")          
                    ganhar = linhas.count("_")
                    linhas = []
                
        if(ganhar == 0):
            print(f"\n\n\nVocê Venceu <(^_^)>\nA resposta é: {resp}")
            cont_v += 1

        if(erro == 6):
            print(des_forca[erro])
            print(f"\n\n\nVocê Perdeu (╥﹏╥)\nA resposta era: {resp}")
            cont_d += 1
        dnv = input(f'Vitórias:{cont_v}\nDerrotas:{cont_d}\nJogar de novo?').lower()
        linhas = []
    else:
        print("\n Categoria inexistente! \nTente novamente!")

