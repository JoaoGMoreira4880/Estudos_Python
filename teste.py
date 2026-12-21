def ler_dados (dados):
    x_lista = []
    y_lista = []
    with open(dados, 'r') as file:
       for linha in file:
           linha_temp = linha.split(",")
           y_lista.append(float(linha_temp[1]))
           x_lista.append(float(linha_temp[0]))
    return x_lista, y_lista

x, y = ler_dados('dados.csv')

print(f'{y[0]:.2f} = {x[0]:.2f} x peso + b')
print(f'{y[1]:.2f} = {x[1]:.2f} x peso + b')
print(f'{y[2]:.2f} = {x[2]:.2f} x peso + b')
print(f'{y[3]:.2f} = {x[3]:.2f} x peso + b')