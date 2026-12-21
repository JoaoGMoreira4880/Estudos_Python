<<<<<<< HEAD
# ficha do mercado
produto1 = 'Arroz'
preco1 = 15.90
quantidade1 = float(input('Quantos quilos de arroz comprou ? \n'))
total1 = quantidade1 * preco1

produto2 = 'Feijao'
preco2 = 18.90
quantidade2 = float(input('Quantos quilos de feijão comprou ? \n'))
total2 = quantidade2 * preco2

produto3 = 'Abobora'
preco3 = 8.99
quantidade3 = float(input('Quantos quilos de abobora comprou ? \n'))
total3 = quantidade3 * preco3

total = total1 + total2 + total3
desconto = total * 0.1
if total > 100:
    print('Ganhou desconto !')
else:
    print('Não houve desconto !')
    desconto = 0.0

print(f'{produto1}: {quantidade1} x {preco1:.2f} = {total1:.2f}')
print(f'{produto2}: {quantidade2} x {preco2:.2f} = {total2:.2f}')
print(f'{produto3}: {quantidade3} x {preco3:.2f} = {total3:.2f}\n')
print(f'TOTAL: R${total:.2f}')
print(f'Desconto a ser aplicado: R${desconto:.2f}')
print(f'TOTAL com desconto: R${total - desconto}')
print(f'Desconto aplicado: {desconto}%')
=======
# ficha do mercado
produto1 = 'Arroz'
preco1 = 15.90
quantidade1 = float(input('Quantos quilos de arroz comprou ? \n'))
total1 = quantidade1 * preco1

produto2 = 'Feijao'
preco2 = 18.90
quantidade2 = float(input('Quantos quilos de feijão comprou ? \n'))
total2 = quantidade2 * preco2

produto3 = 'Abobora'
preco3 = 8.99
quantidade3 = float(input('Quantos quilos de abobora comprou ? \n'))
total3 = quantidade3 * preco3

total = total1 + total2 + total3

if total > 100:
    print('Ganhou desconto !')
    desconto = total * 0.1
else:
    print('Não houve desconto !')
    desconto = 0.0

print(f'{produto1}: {quantidade1} x {preco1:.2f} = {total1:.2f}')
print(f'{produto2}: {quantidade2} x {preco2:.2f} = {total2:.2f}')
print(f'{produto3}: {quantidade3} x {preco3:.2f} = {total3:.2f}\n')
print(f'TOTAL: R${total:.2f}')
print(f'Desconto a ser aplicado: R${desconto:.2f}')
print(f'TOTAL com desconto: R${total - desconto:.2f}')
print(f'Desconto aplicado: R${desconto}')
>>>>>>> f2da1c1 (Criação da função de ler_dados e inicio da função do gradiente)
