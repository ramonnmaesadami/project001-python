preco = float(input('Preço do produto? R$ '))
desconto = preco*5/100
novoPreco = preco-desconto
print('-'*12)
print('O preço do produto é R$ {:.2f}, aplicando o desconto de 5% o novo preço é R$ {:.2f}.'.format(preco, novoPreco))
print('-'*12)
