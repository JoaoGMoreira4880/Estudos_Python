<<<<<<< HEAD
produtos = ['Feijão', 'Arroz', 'Abobora', 'Tomate']
preco = [15.90, 18.99, 7.50, 22.50]
total = 0

def calcular_desconto (total):
    if total > 100:
        return 0.10
    else:
        return 0

def formatar_real (valor):
    return f'R${valor:.2f}'


for i in range(len(produtos)):
    quantidade = float(input(f'Quantos quilos de {produtos[i]} comprou ? ')) 
    valor = quantidade * preco[i]
    print(f'{produtos[i]}: {quantidade} x {preco[i]:.2f} = {valor:.2f}')
    total += valor

print(f'DESCONTO: {calcular_desconto(total) * 100}%')
total_descontado = total - (total * calcular_desconto(total))
print(f'TOTAL S/ DESCONTO: {formatar_real(total)}')
=======
produtos = ['Feijão', 'Arroz', 'Abobora', 'Tomate']
preco = [15.90, 18.99, 7.50, 22.50]
total = 0

def calcular_desconto (total):
    if total > 100:
        return 0.10
    else:
        return 0

def formatar_real (valor):
    return f'R${valor:.2f}'


for i in range(len(produtos)):
    quantidade = float(input(f'Quantos quilos de {produtos[i]} comprou ? ')) 
    valor = quantidade * preco[i]
    print(f'{produtos[i]}: {quantidade} x {preco[i]:.2f} = {valor:.2f}')
    total += valor

print(f'DESCONTO: {calcular_desconto(total) * 100:.0f}%')
total_descontado = total - (total * calcular_desconto(total))
print(f'TOTAL S/ DESCONTO: {formatar_real(total)}')
>>>>>>> f2da1c1 (Criação da função de ler_dados e inicio da função do gradiente)
print(f'TOTAL C/ DESCONTO: {formatar_real(total_descontado)}')