#AG final

populacao = int(input("informe o tamanho da populacao inicial: "))
tamanho_individuo = int(input("infome o tamanho do individuo: "))
min = int(input("informe o valor minimo de populacao: "))
max = int(input("informe o valor maximo da populacao: "))
print("tipo de selecao dos individuos(1/2): ")
print("1-modo Aleatorio")
print("2-modo Torneio")
modo = int(input())
print("tipo de crossover: ")
print("(1): 1 ponto de corte")
print("(2): 2 pontos de corte")
tipo_crossover = int(input())
confirmacao = input("A taxa de mutacao atual e de 1%, deseja altera-la (s/n)")


if (confirmacao == 's'):
    porcentagem = int(input("Diga em porcentagem a nova taxa de mutacao: "))
    porcentagem = porcentagem/100
else:
    porcentagem = 0.01




def AG(modo,tipo_crossover,lista,porcentagem):
    
    selecionados = selecionar(lista,modo)
    nova_geracao =[] 
    while(len(nova_geracao)<len(selecionados)):
        individuo1 =random.choice(selecionados)
        individuo2 =random.choice(selecionados)
        while individuo1 == individuo2:
            individuo1 = random.choice(selecionados)
        nova_geracao.append(crossover(individuo1,individuo2,tipo_crossover))
        for i in nova_geracao :
            i = mutacao_inteiro(i,porcentagem)
           
            
    print("a nova geracao e: ",nova_geracao)

    return nova_geracao
import random

def Criar_populacao(quantidade,min,max,tamanho_individuo):
    populacao = []
    contador = 0
    while contador < quantidade:
        populacao.append(criar_individuo(min,max,tamanho_individuo))
        contador+=1

    print("primeira populacao e: ",populacao)

    return populacao

def criar_individuo(min,max,tamanho_individuo):
    lista = []
    contador2 = 0
    while(contador2<tamanho_individuo):
        lista.append(random.randint(min,max))
        contador2 +=1
    return lista


def selecionar(populacao, modo):
    avaliados = [] #individuos com fitness junto

    for individuo in populacao:
        nota = fitness()
        avaliados.append((individuo, nota)) #guarda individuo + fitness

    
    if modo == 1:
        selecionados = random.choices(populacao,k=len(populacao))
        return selecionados

def fitness():
    random.randint(0,100)


 

def crossover(individuo1, individuo2,Tipo):
    if(Tipo == 1):
        ponto_corte = random.randint(1,len(individuo1)-1)
        print('o ponto de corte foi:', ponto_corte)
        cromosso_pai = corte_pai(ponto_corte,individuo1)
        cromosso_mae = corte_mae(ponto_corte,individuo2)
        novo_individuo = cromosso_mae + cromosso_pai
        print(novo_individuo)
        return novo_individuo
    elif(Tipo == 2):
        ponto_corte1 = random.randint(1,len(individuo1)-2)
        ponto_corte2 = random.randint(ponto_corte1+1,len(individuo1)-1)
        novo_individuo = individuo1[:ponto_corte1]+individuo2[ponto_corte1:ponto_corte2] +individuo1[ponto_corte2:]
        print(novo_individuo)
        return novo_individuo

def corte_pai(ponto_corte,individuo):
    return individuo[:ponto_corte]
    

def corte_mae(ponto_corte,individuo):
    return individuo[ponto_corte:]
   








def mutacao_inteiro(lista,porcentagem):

    if random.random()< porcentagem:
        print("mutacao ocorreu")
        cromossomo_selecionado =random.randrange(0,len(lista))
        print("o cromossomo selecionado foi: ",cromossomo_selecionado+1)
        numero_aleatorio = round(random.uniform(1,-1))
        while numero_aleatorio == 0:
            round(random.uniform(1,-1))
        
        lista[cromossomo_selecionado] += numero_aleatorio
        print(lista)
    return lista

# def mutacao_float(lista,porcentagem):
#     if random.random()< porcentagem:
#         print("mutacao ocorreu")
#         individuo_selecionado =random.randrange(0,len(lista))
#         lista[individuo_selecionado] += round(random.uniform(1,-1),2)
#         print(lista)
# lista = [0,2,3,4] 
# mutacao_float(lista,1.00)


lista = Criar_populacao(populacao,min,max,tamanho_individuo)

geracao_1 = AG(modo,tipo_crossover,lista,porcentagem)
