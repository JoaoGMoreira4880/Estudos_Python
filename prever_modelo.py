

def prever (xs, peso ,b):
    resultado = []
    for x in xs:
        y_previsto = peso * x + b
        resultado.append(y_previsto)
    return resultado

def carregar_modelo (caminho):
    with open(caminho, 'r') as arquivo:
        peso_carregado = arquivo.readline()
        b_carregado = arquivo.readline()
        peso_carregado = peso_carregado.rstrip("\r\n")
        b_carregado = b_carregado.rstrip("\r\n")

    return float(peso_carregado), float(b_carregado)

peso, b = carregar_modelo("modelo.txt")
n = int(input("Quantas previsões/pontos quer usar ? \n"))
x = []
for i in range(n):
    x.append(float(input("Digite o valor de X aqui: \n")))
previsões = []
previsões = prever(x, peso, b)
for i in range(n):
    print(f'X = {x[i]:.3f}, Y = {previsões[i]:.3f}')

