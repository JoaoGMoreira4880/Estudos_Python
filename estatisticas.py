import random

def media(lista):
    soma = 0
    for numero in lista:
        soma += numero
    return soma / len(lista)

def maior(lista):
    maior_atual = lista[0]
    for numero in lista:
        if numero > maior_atual:
            maior_atual = numero
    return maior_atual

def variancia(lista):
    soma = 0
    m = media(lista)
    for numeros in lista:
        soma += (numeros - m)**2
    return soma / len(lista)

def desvio_padrao (lista):
    desvio = variancia(lista)**0.5
    return desvio

def erro_quadratico_medio (reais, previstos):
    soma = 0
    for i in range(len(reais)):
        soma += (reais[i] - previstos[i])**2
    return soma / len(reais)

def prever (xs, a ,b):
    resultado = []
    for x in xs:
        y_previsto = a * x + b
        resultado.append(y_previsto)
    return resultado

def melhor_a (xs, ys, candidatos):
    melhor = candidatos[0]
    menor_erro = erro_quadratico_medio(ys, prever(xs, melhor, 0))
    for a in candidatos:
        erro = erro_quadratico_medio(ys, prever(xs, a, 0))
        if erro < menor_erro:
            melhor = a
            menor_erro = erro
    return melhor

def melhor_ab (xs, ys, candidatos_a, candidatos_b):
    melhor_a = candidatos_a[0]
    melhor_b = candidatos_b[0]
    menor_erro = erro_quadratico_medio(ys, prever(xs, melhor_a, melhor_b))
    for a in candidatos_a:
        for b in candidatos_b:
            erro = erro_quadratico_medio(ys, prever(xs, a, b)) 
            if erro < menor_erro:
                menor_erro = erro
                melhor_a = a
                melhor_b = b
    return melhor_a, melhor_b

def ler_dados (dados):
    x_lista = []
    y_lista = []
    with open(dados, 'r') as file:
       for linha in file:
           linha_temp = linha.split(",")
           y_lista.append(float(linha_temp[1]))
           x_lista.append(float(linha_temp[0]))
    return x_lista, y_lista

def embaralhar(x,y):
    n = len(x)
    lista = list(range(n))
    random.shuffle(lista)
    x_novo = []
    y_novo = []
    for i in lista:
       x_novo.append(x[i])
       y_novo.append(y[i])
    print(x_novo, y_novo)
    return x_novo, y_novo

def dividir(x,y):
    n = len(x)
    n_treino = int(n*0.8)
    x_treino = x[:n_treino]
    y_treino = y[:n_treino]

    x_teste = x[n_treino:]
    y_teste = y[n_treino:]

    return x_treino, y_treino, x_teste, y_teste

def normalizar (x, media, desvio):
    for i in x:
        x[i].append((x[i] - media) / desvio)


def passo_gradiente(peso, b):
    soma_produtos = 0.0
    soma_erro_b = 0.0

xs = [1, 2, 3, 4]
ys = [2, 4, 6, 8]
lista = [2, 4, 4, 4, 5, 5, 7, 9]
candidatos = [0, 1, 1.5, 1.9, 2.1, 3, 4]
previstos = prever(xs, 1, 0)
media_teste = media(lista)
maior_teste = maior(lista)
variancia_teste = variancia(lista)
mse = erro_quadratico_medio(ys, previstos)
x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

for a in [0, 1, 2, 3, 4]:
    previstos = prever(xs, a, 0)
    print(a, erro_quadratico_medio(ys, previstos))
print(f'MELHOR A: {melhor_a(xs, ys, candidatos)}')
print(melhor_a(xs, ys, [0, 1, 1.5, 1.9, 2.1, 3, 4]))
a, b = melhor_ab(xs, ys, [0, 1, 2, 3, 4], [0, 1, 2, 3])
print(f'y = {a}x + {b}')
#embaralhar(x,y)
#dividir(x,y)