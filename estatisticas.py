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

def prever (xs, peso ,b):
    resultado = []
    for x in xs:
        y_previsto = peso * x + b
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
    return x_novo, y_novo

def dividir(x,y):
    n = len(x)
    n_treino = int(n*0.8)
    x_treino = x[:n_treino]
    y_treino = y[:n_treino]

    x_teste = x[n_treino:]
    y_teste = y[n_treino:]

    return x_treino, y_treino, x_teste, y_teste

def normalizar (x, media_treino, desvio):
    x_normalizado = []
    for i in x:
        x_normalizado.append((i - media_treino) / desvio)
        
    return x_normalizado

def passo_gradiente(x, y, peso, b, taxa):
    chutes = prever(x, peso, b)
    soma_produtos = 0.0
    soma_erro_b = 0.0
    n = len(x)
    for i in range(n):
        erro = y[i] - chutes[i]
        soma_produtos += (x[i] * erro)
        soma_erro_b += erro
    gradiente_peso = (-2 * soma_produtos) / n
    gradiente_b = (-2 * soma_erro_b) / n
    peso_novo = peso - (taxa * gradiente_peso)
    b_novo = b - (taxa * gradiente_b)

    return peso_novo, b_novo

def calcular_R2 (x, y, peso, b):
    variancia_y = variancia(y)
    return 1 - erro_quadratico_medio(y, prever(x, peso, b)) / variancia_y

def converter_escala (peso, b, media, desvio):
    peso_original = peso / desvio
    b_original = b - peso * media / desvio
    return b_original, peso_original

def salvar_modelo (peso, b, caminho):
    with open(caminho, 'w') as arquivo:
        arquivo.write(f"{peso}\n")
        arquivo.write(f"{b}\n")

def carregar_modelo (caminho):
    with open(caminho, 'r') as arquivo:
        peso_carregado = arquivo.readline()
        b_carregado = arquivo.readline()
        peso_carregado = peso_carregado.rstrip("\r\n")
        b_carregado = b_carregado.rstrip("\r\n")

    return float(peso_carregado), float(b_carregado)


epoca = 50
x,y =  ler_dados('dados.csv')
x_novo, y_novo = embaralhar(x, y)
x_treino, y_treino, x_teste, y_teste = dividir(x_novo, y_novo)
x_treino_norm = normalizar(x_treino, media(x_treino), desvio_padrao(x_treino))
x_teste_norm = normalizar(x_teste, media(x_treino), desvio_padrao(x_treino))
print(f'{media(x_treino_norm)}\n {media(normalizar(x_teste, media(x_treino), desvio_padrao(x_treino)))}\n')
peso = 0
b = 0
for i in range(epoca):
    mse = erro_quadratico_medio(y_treino, prever(x_treino_norm, peso, b))
    peso_novo, b_novo = passo_gradiente(x_treino_norm, y_treino, peso, b, 0.1)
    print(f'Epoca: {i} | MSE: {mse:.3f} | peso: {peso:.3f} | b: {b:.3f}\n')
    peso = peso_novo
    b = b_novo 
print(f'MSE do treino: {erro_quadratico_medio(y_treino, prever(x_treino_norm, peso, b)):.3f}')
print(f'MSE do teste: {erro_quadratico_medio(y_teste, prever(x_teste_norm, peso, b)):.3f}')
print(f'R2 do treino: {calcular_R2(x_treino_norm, y_treino, peso, b):.3f}')
print(f'R2 do teste: {calcular_R2(x_teste_norm, y_teste, peso, b):.3f}')
b_original, peso_original = converter_escala(peso, b, media(x_treino), desvio_padrao(x_treino))
print(f'A reta original é: y = {peso_original:.3f} * x + {b_original:.3f}')
#previsao_a = x_treino[0] * peso_original + b_original
#previsao_b = x_treino_norm[0] * peso + b
#print(f'X do treino: {previsao_a:.3f} \nX do treino normalizado: {previsao_b:.3f}')
salvar_modelo(peso_original, b_original, "modelo.txt")