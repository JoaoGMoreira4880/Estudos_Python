<<<<<<< HEAD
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

xs = [1, 2, 3, 4]
ys = [2, 4, 6, 8]
lista = [2, 4, 4, 4, 5, 5, 7, 9]
candidatos = [0, 1, 1.5, 1.9, 2.1, 3, 4]
previstos = prever(xs, 1, 0)
media_teste = media(lista)
maior_teste = maior(lista)
variancia_teste = variancia(lista)
mse = erro_quadratico_medio(ys, previstos)

for a in [0, 1, 2, 3, 4]:
    previstos = prever(xs, a, 0)
    print(a, erro_quadratico_medio(ys, previstos))

a, b = melhor_ab(xs, ys, [0, 1, 2, 3, 4], [0, 1, 2, 3])
=======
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

xs = [1, 2, 3, 4]
ys = [2, 4, 6, 8]
lista = [2, 4, 4, 4, 5, 5, 7, 9]
candidatos = [0, 1, 1.5, 1.9, 2.1, 3, 4]
previstos = prever(xs, 1, 0)
media_teste = media(lista)
maior_teste = maior(lista)
variancia_teste = variancia(lista)
mse = erro_quadratico_medio(ys, previstos)

for a in [0, 1, 2, 3, 4]:
    previstos = prever(xs, a, 0)
    print(a, erro_quadratico_medio(ys, previstos))
print(f'MELHOR A: {melhor_a(xs, ys, candidatos)}')
print(melhor_a(xs, ys, [0, 1, 1.5, 1.9, 2.1, 3, 4]))
a, b = melhor_ab(xs, ys, [0, 1, 2, 3, 4], [0, 1, 2, 3])
>>>>>>> f2da1c1 (Criação da função de ler_dados e inicio da função do gradiente)
print(f'y = {a}x + {b}')