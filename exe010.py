valor = float(input('Quanto dinheiro você tem na carteira? R$ '))
dolar = 3.27
conversao = valor / dolar
print('-'*12)
print('Com R${:.2f} você pode comprar US${:.2f} dólares!'.format(valor, conversao))
print('-'*12)
